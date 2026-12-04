from __future__ import annotations

"""
Storage abstraction for AutoCare.
Uses local/containerized MongoDB via PyMongo when MONGO_URI is configured,
with seamless fallback to local JSON/log files when MONGO_URI is unset.
"""

import json
import logging
import os
import re
import time
from datetime import datetime
from pathlib import Path
from typing import Callable, Optional

try:
    from pymongo import ASCENDING, DESCENDING, MongoClient
    from pymongo.errors import PyMongoError
except ImportError:  # pragma: no cover - optional when running JSON-only
    ASCENDING = 1
    DESCENDING = -1
    MongoClient = None
    PyMongoError = Exception

logger = logging.getLogger("MSKA.db")

_UNANSWERED_RE = re.compile(
    r"Unanswered Query: '(.*?)' \| Closest Match: '(.*?)' \| Confidence: ([\d\.]+)"
)
_FEEDBACK_RE = re.compile(
    r"Negative Feedback \| Query: '(.*?)' \| Matched Q: '(.*?)' \| Answer: '(.*?)'"
)


def parse_unanswered_log_line(line: str) -> Optional[dict]:
    """Parse a single line from unanswered_queries.log into a structured dict."""
    stripped = line.strip()
    if not stripped or " - " not in stripped:
        return None
    timestamp, msg = stripped.split(" - ", 1)
    if msg.startswith("Unanswered Query:"):
        match = _UNANSWERED_RE.search(msg)
        if match:
            return {
                "type": "unanswered",
                "timestamp": timestamp.strip(),
                "query": match.group(1),
                "closest_match": match.group(2),
                "confidence": float(match.group(3)),
            }
    elif msg.startswith("Negative Feedback"):
        match = _FEEDBACK_RE.search(msg)
        if match:
            return {
                "type": "negative_feedback",
                "timestamp": timestamp.strip(),
                "query": match.group(1),
                "matched_question": match.group(2),
                "answer": match.group(3),
            }
    return None


def _read_json(path: Path, default):
    if not path.exists():
        return default
    try:
        with open(path, "r", encoding="utf-8") as f:
            return json.load(f)
    except (OSError, json.JSONDecodeError):
        return default


def _write_json(path: Path, data) -> None:
    path.parent.mkdir(parents=True, exist_ok=True)
    with open(path, "w", encoding="utf-8") as f:
        json.dump(data, f, indent=2, ensure_ascii=False)


class StorageBackend:
    """Unified persistence layer backed by MongoDB or local JSON files."""

    def __init__(self, data_dir: Path):
        self.data_dir = data_dir
        self.paths = {
            "users": data_dir / "users.json",
            "admin_settings": data_dir / "admin_settings.json",
            "audit_log": data_dir / "audit_log.json",
            "faqs": data_dir / "faqs.json",
            "documents": data_dir / "documents.json",
            "process_knowledge": data_dir / "autocare_process.json",
            "escalations": data_dir / "escalations.json",
            "dashboard_activity": data_dir / "dashboard_activity.json",
            "unanswered_log": data_dir / "unanswered_queries.log",
        }

        self.mongo_uri = os.getenv("MONGO_URI", "").strip()
        self.mongo_db_name = os.getenv("MONGO_DB_NAME", "autocare").strip() or "autocare"
        self.require_mongo = os.getenv("REQUIRE_MONGO", "").strip().lower() in {"1", "true", "yes"}
        self.client = None
        self.db = None

        if self.mongo_uri:
            self._init_mongo()

    def _init_mongo(self) -> None:
        if MongoClient is None:
            msg = "MONGO_URI is set but pymongo is not installed."
            if self.require_mongo:
                raise RuntimeError(msg)
            logger.warning("%s Falling back to JSON file storage.", msg)
            return

        retries = int(os.getenv("MONGO_CONNECT_RETRIES", "10"))
        delay = float(os.getenv("MONGO_CONNECT_DELAY", "1.5"))
        last_err = None

        for attempt in range(1, retries + 1):
            try:
                client = MongoClient(self.mongo_uri, serverSelectionTimeoutMS=4000)
                client.admin.command("ping")
                self.client = client
                self.db = client[self.mongo_db_name]
                logger.info("Connected to MongoDB database '%s'.", self.mongo_db_name)
                self._ensure_indexes()
                self._seed_from_files()
                return
            except Exception as exc:  # pragma: no cover - network/retry path
                last_err = exc
                logger.warning(
                    "MongoDB connection attempt %s/%s failed: %s",
                    attempt,
                    retries,
                    exc,
                )
                if attempt < retries:
                    time.sleep(delay)

        if self.require_mongo:
            raise RuntimeError(f"Unable to connect to MongoDB: {last_err}")
        logger.warning("MongoDB unavailable (%s). Falling back to JSON file storage.", last_err)
        self.client = None
        self.db = None

    @property
    def is_mongo(self) -> bool:
        return self.db is not None

    @property
    def backend_name(self) -> str:
        return "mongodb" if self.is_mongo else "json"

    def ping(self) -> bool:
        if not self.is_mongo:
            return False
        try:
            self.client.admin.command("ping")
            return True
        except PyMongoError:
            return False

    def _ensure_indexes(self) -> None:
        if not self.is_mongo:
            return
        try:
            self.db["users"].create_index([("id", ASCENDING)], unique=True)
            self.db["users"].create_index([("username", ASCENDING)], unique=True)
            self.db["documents"].create_index([("id", ASCENDING)], unique=True)
            self.db["escalations"].create_index([("id", ASCENDING)], unique=True)
            self.db["audit_log"].create_index([("timestamp", DESCENDING)])
            self.db["dashboard_activity"].create_index([("timestamp", DESCENDING)])
            self.db["unanswered_queries"].create_index([("timestamp", DESCENDING)])
        except PyMongoError as exc:
            logger.warning("Failed to create MongoDB indexes: %s", exc)

    def _seed_collection_from_json(self, collection: str, path_key: str) -> None:
        if self.db[collection].count_documents({}, limit=1) > 0:
            return
        data = _read_json(self.paths[path_key], [])
        if isinstance(data, list) and data:
            self.db[collection].insert_many([item.copy() for item in data if isinstance(item, dict)])
            logger.info("Seeded %d records into MongoDB collection '%s'.", len(data), collection)

    def _seed_from_files(self) -> None:
        for collection in (
            "users",
            "faqs",
            "documents",
            "process_knowledge",
            "escalations",
            "audit_log",
            "dashboard_activity",
        ):
            self._seed_collection_from_json(collection, collection)

        if self.db["admin_settings"].find_one({"_id": "default"}) is None:
            settings = _read_json(self.paths["admin_settings"], None)
            if isinstance(settings, dict):
                self.db["admin_settings"].replace_one(
                    {"_id": "default"},
                    {**settings, "_id": "default"},
                    upsert=True,
                )
                logger.info("Seeded admin_settings into MongoDB.")

        if self.db["unanswered_queries"].count_documents({}, limit=1) == 0:
            log_path = self.paths["unanswered_log"]
            if log_path.exists():
                entries = []
                try:
                    with open(log_path, "r", encoding="utf-8") as f:
                        for line in f:
                            parsed = parse_unanswered_log_line(line)
                            if parsed:
                                entries.append(parsed)
                except OSError:
                    entries = []
                if entries:
                    self.db["unanswered_queries"].insert_many(entries)
                    logger.info("Seeded %d gap entries into MongoDB.", len(entries))

    def _load_list(self, collection: str, path_key: str) -> list[dict]:
        if self.is_mongo:
            return list(self.db[collection].find({}, {"_id": 0}))
        data = _read_json(self.paths[path_key], [])
        return data if isinstance(data, list) else []

    def _replace_list(self, collection: str, path_key: str, items: list[dict]) -> None:
        if self.is_mongo:
            col = self.db[collection]
            col.delete_many({})
            if items:
                col.insert_many([item.copy() for item in items])
            return
        _write_json(self.paths[path_key], items)

    # --- Users ---
    def load_users(self, default_factory: Callable[[], list[dict]]) -> list[dict]:
        users = self._load_list("users", "users")
        if users:
            return users
        users = default_factory()
        self.save_users(users)
        return users

    def save_users(self, users: list[dict]) -> None:
        self._replace_list("users", "users", users)

    # --- Admin Settings ---
    def load_admin_settings(self, defaults: dict) -> dict:
        if self.is_mongo:
            doc = self.db["admin_settings"].find_one({"_id": "default"}, {"_id": 0})
            if doc is not None:
                return {**defaults, **doc}
            self.save_admin_settings(defaults)
            return dict(defaults)

        path = self.paths["admin_settings"]
        if not path.exists():
            _write_json(path, defaults)
            return dict(defaults)
        loaded = _read_json(path, None)
        if isinstance(loaded, dict):
            return {**defaults, **loaded}
        return dict(defaults)

    def save_admin_settings(self, settings: dict) -> None:
        if self.is_mongo:
            self.db["admin_settings"].replace_one(
                {"_id": "default"},
                {**settings, "_id": "default"},
                upsert=True,
            )
            return
        _write_json(self.paths["admin_settings"], settings)

    # --- Audit Log ---
    def append_audit(self, record: dict) -> None:
        if self.is_mongo:
            self.db["audit_log"].insert_one(record.copy())
            return
        records = self._load_list("audit_log", "audit_log")
        records.append(record)
        _write_json(self.paths["audit_log"], records[-1000:])

    def get_audit_logs(self, limit: int = 200) -> list[dict]:
        capped = max(1, min(limit, 500))
        if self.is_mongo:
            return list(
                self.db["audit_log"]
                .find({}, {"_id": 0})
                .sort([("_id", DESCENDING)])
                .limit(capped)
            )
        records = self._load_list("audit_log", "audit_log")
        return list(reversed(records[-capped:]))

    # --- FAQs, Documents, Process Knowledge ---
    def load_faqs(self) -> list[dict]:
        return self._load_list("faqs", "faqs")

    def save_faqs(self, faqs: list[dict]) -> None:
        self._replace_list("faqs", "faqs", faqs)

    def load_documents(self) -> list[dict]:
        return self._load_list("documents", "documents")

    def save_documents(self, documents: list[dict]) -> None:
        self._replace_list("documents", "documents", documents)

    def load_process_knowledge(self) -> list[dict]:
        return self._load_list("process_knowledge", "process_knowledge")

    # --- Dashboard Activity ---
    def load_dashboard_activity(self) -> list[dict]:
        return self._load_list("dashboard_activity", "dashboard_activity")

    def record_dashboard_activity(self, item: dict, cutoff_iso: str) -> None:
        if self.is_mongo:
            col = self.db["dashboard_activity"]
            col.insert_one(item.copy())
            col.delete_many({"timestamp": {"$lt": cutoff_iso}})
            return

        activity = self._load_list("dashboard_activity", "dashboard_activity")
        activity.append(item)
        filtered = [
            entry for entry in activity
            if str(entry.get("timestamp", "1970-01-01T00:00:00")) >= cutoff_iso
        ]
        _write_json(self.paths["dashboard_activity"], filtered)

    # --- Escalations ---
    def load_escalations(self) -> list[dict]:
        return self._load_list("escalations", "escalations")

    def add_escalation(self, ticket: dict) -> None:
        if self.is_mongo:
            self.db["escalations"].insert_one(ticket.copy())
            return
        escalations = self.load_escalations()
        escalations.append(ticket)
        _write_json(self.paths["escalations"], escalations)

    def update_escalation_status(self, ticket_id: str, new_status: str) -> bool:
        if self.is_mongo:
            result = self.db["escalations"].update_one(
                {"id": ticket_id},
                {"$set": {"status": new_status}},
            )
            return result.matched_count > 0

        tickets = self.load_escalations()
        for ticket in tickets:
            if ticket.get("id") == ticket_id:
                ticket["status"] = new_status
                _write_json(self.paths["escalations"], tickets)
                return True
        return False

    def delete_escalation(self, ticket_id: str) -> bool:
        if self.is_mongo:
            result = self.db["escalations"].delete_one({"id": ticket_id})
            return result.deleted_count > 0

        tickets = self.load_escalations()
        remaining = [t for t in tickets if t.get("id") != ticket_id]
        if len(remaining) == len(tickets):
            return False
        _write_json(self.paths["escalations"], remaining)
        return True

    # --- Unanswered Queries & Negative Feedback ---
    def append_gap_entry(self, entry: dict) -> None:
        if not self.is_mongo:
            return
        doc = entry.copy()
        doc.setdefault("timestamp", datetime.now().strftime("%Y-%m-%d %H:%M:%S,%f")[:-3])
        self.db["unanswered_queries"].insert_one(doc)

    def list_gap_entries(self, limit: int = 50) -> list[dict]:
        if self.is_mongo:
            return list(
                self.db["unanswered_queries"]
                .find({}, {"_id": 0})
                .sort([("_id", DESCENDING)])
                .limit(limit)
            )

        log_path = self.paths["unanswered_log"]
        if not log_path.exists():
            return []
        queries = []
        with open(log_path, "r", encoding="utf-8") as f:
            lines = f.readlines()
        for line in reversed(lines):
            parsed = parse_unanswered_log_line(line)
            if parsed:
                queries.append(parsed)
                if len(queries) >= limit:
                    break
        return queries

    def remove_gap_entry(self, query: str, timestamp: str) -> bool:
        removed = False
        if self.is_mongo:
            result = self.db["unanswered_queries"].delete_one({
                "query": query,
                "timestamp": timestamp.strip(),
            })
            removed = result.deleted_count > 0

        log_path = self.paths["unanswered_log"]
        if log_path.exists():
            with open(log_path, "r", encoding="utf-8") as f:
                lines = f.readlines()
            new_lines = []
            for line in lines:
                stripped = line.strip()
                if not stripped:
                    continue
                parts = stripped.split(" - ", 1)
                if len(parts) >= 2:
                    ts, msg = parts[0], parts[1]
                    if ts.strip() == timestamp.strip() and f"'{query}'" in msg:
                        removed = True
                        continue
                new_lines.append(line)
            with open(log_path, "w", encoding="utf-8") as f:
                f.writelines(new_lines)
        elif not self.is_mongo:
            raise FileNotFoundError("Log file not found")

        return removed
