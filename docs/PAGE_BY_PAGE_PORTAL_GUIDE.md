# 🚗 Mizenboshi & QAND Admin Portals: Page-by-Page UI & Navigation Manual

Welcome to the **Page-by-Page UI & Navigation Manual** for the **Mizenboshi Platform**.

This manual provides an exhaustive, non-technical breakdown of every screen, heading, button, form, input field, card, data table, and indicator across both workspace portals:
1. **Mizenboshi Portal (Participant Workspace)**: Main interface for engineers, production staff, and quality leads to search approved knowledge, track model pipelines, view activity dashboards, and chat with AI.
2. **QAND Admin Portal (Governance & Management Workspace)**: Administrative control center for QA Administrators to manage users, approve/reject technical PDF manuals, track 48h SLA escalation tickets, review knowledge gaps, and audit security logs.

---

## 🗺️ PORTAL CONNECTIVITY & USER FLOW MAP

```mermaid
graph TD
    Start["🌐 Sign in to Mizenboshi<br/>(Page 1: Login Gateway)"] --> WorkspaceChoice{"Choose Workspace Tab"}

    WorkspaceChoice -->|1. Mizenboshi Portal Tab| MainPortal["📊 Page 2: Mizenboshi Main Workspace<br/>(Participant Portal)"]
    WorkspaceChoice -->|2. QAND Admin Tab| AdminPortal["⚙️ Page 3: QAND Admin Portal<br/>(Governance Workspace)"]

    subgraph MainPortal_Features["📊 Mizenboshi Participant Workspace (Page 2)"]
        MainPortal --> NavSidebar["⬅️ Left Navigation Sidebar (11 Tools)"]
        NavSidebar --> DashboardView["📊 Activity Dashboard View"]
        NavSidebar --> AIChatView["💬 AI Chat Workspace"]
        NavSidebar --> DocView["📄 Documents Library"]
        NavSidebar --> UploadView["⬆️ Data Upload Tool"]
        NavSidebar --> FAQView["❓ FAQ Database"]
        
        MainPortal --> LiveCards["📈 Live Activity Stat Cards"]
        MainPortal --> Pipeline["🚗 Mizen Boushi Model Pipeline"]
        MainPortal --> PriorityTable["📋 Model System Priority Overview Table"]
        MainPortal --> WorkQueue["⚡ QA Work Queue"]
        MainPortal --> RecentFiles["📁 Recently Added Files (Preview Document Button)"]
        MainPortal --> FloatingChat["✦ Floating AI Chat Button (Bottom Right)"]
        
        MainPortal --> AdminSwitchBtn["🔐 QAND Admin Portal Button (Top Right)"]
    end

    subgraph AdminPortal_Features["⚙️ QAND Admin Governance Workspace (Page 3)"]
        AdminPortal --> AdminTabs["NAVIGATION TABS"]
        AdminTabs --> Tab1["📊 Executive Dashboard"]
        AdminTabs --> Tab2["❓ FAQ Manager (Add / Delete / PDF Import)"]
        AdminTabs --> Tab3["📄 PDF Library & Quality Score Gate"]
        AdminTabs --> Tab4["📉 Knowledge Gap Analytics (1-Click FAQ Conversion)"]
        AdminTabs --> Tab5["🎫 Support Tickets (48h SLA Warning Badges)"]
        AdminTabs --> Tab6["👥 User Roles, System Settings & Audit Trail"]
        
        AdminPortal --> ReturnBtn["↩️ Return to Mizenboshi Portal Button"]
    end

    AdminSwitchBtn -->|Switches View| AdminPortal
    ReturnBtn -->|Switches View| MainPortal
    FloatingChat -->|Opens Overlay Chat| AIChatView
```

---

## 🔐 PAGE 1: SIGN IN TO MIZENBOSHI (AUTHENTICATION GATEWAY)

The entrance gateway where users select their workspace and enter credentials.

```
+-------------------------------------------------------------------+
|  [ M ] Avatar Badge                                               |
|  Sign in to Mizenboshi                                            |
|  Choose your workspace and continue with your assigned access.    |
|                                                                   |
|  +--------------------------------+----------------------------+  |
|  | [ Mizenboshi Portal (Active) ] | [ QAND Admin (Inactive) ]  |  |
|  +--------------------------------+----------------------------+  |
|  🟢 Knowledge access for Mizenboshi participants                   |
|                                                                   |
|  Username                                                         |
|  [ Enter username...                                            ] |
|                                                                   |
|  Password                                                         |
|  [ Enter password...                                            ] |
|                                                                   |
|  [               Open Mizenboshi Portal (Blue Button)          ]  |
|                                                                   |
|  +-------------------------------------------------------------+  |
|  | Engineering and QA can contribute documents. Production and |  |
|  | Parts Quality can securely review approved knowledge.        |  |
|  +-------------------------------------------------------------+  |
|                                                                   |
|  Terms · Privacy · Acceptable Use · AI Notice · Cookies & Storage |
+-------------------------------------------------------------------+
```

### 1.1 Layout & Visual Header
* **1. `M` Logo Avatar Badge**: Blue circular icon identifying the Mizenboshi brand.
* **2. Main Title ("Sign in to Mizenboshi")**: Heading introducing the login gateway.
* **3. Subtitle ("Choose your workspace and continue with your assigned access.")**: Instructions for selecting a portal.

---

### 1.2 Workspace Selector Tabs (Portal Switcher)
* **1. `Mizenboshi Portal` Tab (Blue Active Tab)**:
  * **What it does**: Selects participant workspace login mode.
  * **Status Indicator**: Displays a green dot with text *"Knowledge access for Mizenboshi participants"*.
* **2. `QAND Admin` Tab (Dark Inactive Tab)**:
  * **What it does**: Switches login mode to the **QAND Admin Governance Portal**.
  * **What happens when clicked**: Updates the login form context for QA Administrators.

---

### 1.3 Credentials Form & Action Buttons
* **1. `Username` Input Box**: Text field for entering account username (e.g. `qa_admin`, `qa_user`, `engineering_user`, `production_user`).
* **2. `Password` Input Box**: Password field.
* **3. `Open Mizenboshi Portal` Button (Primary Blue Button)**:
  * **What happens when clicked**: Authenticates user credentials, loads role permissions, and opens **Page 2: Mizenboshi Activity Dashboard**.
* **4. Role Permission Notice Box**:
  * Banner text: *"Engineering and QA can contribute documents. Production and Parts Quality can securely review approved knowledge."*
* **5. Footer Links**: `Terms`, `Privacy`, `Acceptable Use`, `AI Notice`, `Cookies & Storage` (Clicking opens policy information modals).

---

## 📊 PAGE 2: MIZENBOSHI MAIN WORKSPACE & ACTIVITY DASHBOARD

The central workspace for viewing live metrics, pipeline progress, and approved technical files.

```
+----------------------------------------------------------------------------------------------------+
| [M] Mizenboshi [<] | Mizenboshi Activity Dashboard                     [ 🔐 QAND Admin Portal ]    |
|                    | QA knowledge activity across Engineering, Production...       Reset layout    |
| TOOLS & MANAGEMENT | 🟢 Live data                                                                  |
| [📊 Dashboard    ] +-------------------------------------------------------------------------------+
| [🎯 KPI Docs     ] | LIVE ACTIVITY                                                                 |
| [📜 Legal        ] | +-----------------+ +-----------------+ +-----------------+ +-----------------+ |
| [💬 AI Chat      ] | | QA queries today| | Doc-grounded    | | Open QA tickets | | Approved docs   | |
| [🏢 Departments  ] | | 0               | | 0               | | 0               | | 8               | |
| [📄 Documents    ] | | [Bar chart]     | | [Bar chart]     | | [Bar chart]     | | [Bar chart]     | |
| [⬆️ Data Upload  ] | +-----------------+ +-----------------+ +-----------------+ +-----------------+ |
| [❓ FAQs         ] | MIZENBOSHI PIPELINE                                                           |
| [🔍 Search       ] | +-----------------+ +---------------------------------+ +---------------------+ |
| [⭐ Workspace    ] | | Docs under QA   | | Models in process               | | Upcoming models   | |
| [📁 Projects     ] | | [PDF Eng.pdf]   | | Model 1 [====== ] 5/6 approved| | Model 4 (Q4 2026)  | |
|                    | +-----------------+ +---------------------------------+ +---------------------+ |
| [QA Administrator] | MODEL SYSTEM PRIORITY OVERVIEW TABLE                                          |
| (QA · QA Admin)    | Model   | Status      | New Systems | Priority 1 | Priority 2 | Priority 3 |... |
| [Light Tinted Auto]| Model 1 | QA Review   | 18          | 2          | 4          | 7          |    |
+--------------------+---------------------------------------------------------------+---------------+
                                                                                     | ✦ AI Chat |   |
                                                                                     +-----------+   |
```

---

### 2.1 Left Navigation Sidebar ("TOOLS & MANAGEMENT")

Remains visible on the left side of the screen for instant tool switching.

* **1. Top Brand Logo & Collapse Button (`<`)**:
  * Displays `M` badge and "Mizenboshi Knowledge Assistant".
  * Clicking `<` collapses sidebar into compact icon view to widen dashboard space.
* **2. 📊 `Dashboard` Nav Item (Active)**: Displays the main activity dashboard.
* **3. 🎯 `KPI Documentation` Nav Item**: Opens platform KPI rules, formula charts, and quality metrics documentation.
* **4. 📜 `Legal & Policies` Nav Item**: Displays compliance and corporate data policies.
* **5. 💬 `AI Chat` Nav Item**: Opens full-screen chat interface to ask natural-language questions to the AI assistant.
* **6. 🏢 `Departments` Nav Item**: Filters documentation by department (*Engineering, Production, Parts Quality, QA*).
* **7. 📄 `Documents` Nav Item**: Opens the searchable repository of all approved engineering PDF manuals.
* **8. ⬆️ `Data Upload` Nav Item**: Opens the PDF upload and compliance scoring tool for engineers.
* **9. ❓ `FAQs` Nav Item**: Opens the searchable FAQ question-and-answer database.
* **10. 🔍 `Search` Nav Item**: Opens global semantic search overlay bar.
* **11. ⭐ `My Workspace` Nav Item**: Displays user-specific saved bookmarks and draft document uploads.
* **12. 📁 `Projects` Nav Item**: Displays active vehicle development project folders (*Model 1, Model 2, Model 3, Model 4*).
* **13. User Identity Pill (Bottom Sidebar)**: Shows logged-in user name (`QA Administrator`) and department (`QA · QA Admin`).
* **14. Theme Switcher Bar (`Light`, `Tinted`, `Auto`)**: Toggles visual appearance across the workspace.

---

### 2.2 Top Header Bar

* **1. Main Title ("Mizenboshi Activity Dashboard")**: Page title.
* **2. Subtitle ("QA knowledge activity across Engineering, Production, and Parts Quality.")**: Scope overview.
* **3. 🟢 `Live data` Indicator**: Green dot showing backend connection.
* **4. `Reset layout` Button**: Restores default widget arrangement.
* **5. 🔐 `QAND Admin Portal` Button (Top Right Blue Pill)**:
  * **What happens when clicked**: Switches view to **Page 3: QAND Admin Portal**. If logged in as QA Admin, opens governance tools directly!

---

### 2.3 Section 1: "Live activity" Summary Cards

Four top metric cards with 7-day trend bar charts.

1. **Card 1: `QA queries today`**:
   * Displays total questions asked today (`0` + *"Live from the QA backend"*).
2. **Card 2: `Document-grounded`**:
   * Displays percentage of answers verified by PDF manuals (`0` + *"No queries yet"*).
3. **Card 3: `Open QA tickets`**:
   * Displays count of open support tickets (`0` + *"0 overdue"*).
   * **Clicking this card**: Connects directly to QA Work Queue and Escalation Ticket views.
4. **Card 4: `Approved documents`**:
   * Displays total published PDF manuals (`8` + *"0 approvals pending"*).
   * **Clicking this card**: Opens the **Documents Library**.

---

### 2.4 Section 2: "Mizenboshi pipeline" Section

Tracks document review workflow and vehicle model launch readiness.

* **Sub-Card 1: `Documents under QA` (Badge: 1)**:
  * Lists PDF documents currently undergoing QA review.
  * Item shown: `PDF Engineering details.pdf Model 2 - Engineering Team 3 - R2`.
  * **Clicking the file**: Opens document detail preview popup.
* **Sub-Card 2: `Models in process` (Badge: 3)**:
  * Visual progress bars for active models:
    * `Model 1`: 5/6 documents approved (Blue progress bar at ~83%).
    * `Model 2`: 1/3 documents approved (Blue progress bar at ~33%).
    * `Model 3`: 1/1 documents approved (Blue progress bar at 100%).
* **Sub-Card 3: `Upcoming models` (Badge: 1)**:
  * Displays upcoming vehicle launch: `Model 4` (Planned start: Q4 2026, Status: Preparation).

---

### 2.5 Section 3: "Model system priority overview" Data Table

Monitors sub-system issues and priority classifications across vehicle models.

* **Table Columns**: `MODEL`, `STATUS`, `NEW SYSTEMS`, `PRIORITY 1` (Red), `PRIORITY 2` (Amber), `PRIORITY 3` (Yellow), `PRIORITY 4` (Blue).
* **Row Breakdown**:
  * `Model 1`: Status `QA Review` | 18 New Systems | 2 P1 | 4 P2 | 7 P3 | 5 P4.
  * `Model 2`: Status `In Progress` | 14 New Systems | 1 P1 | 3 P2 | 6 P3 | 4 P4.
  * `Model 3`: Status `Engineering Input` | 11 New Systems | 1 P1 | 2 P2 | 4 P3 | 4 P4.
  * `Model 4`: Status `Planned` | 8 New Systems | 0 P1 | 2 P2 | 3 P3 | 3 P4.

---

### 2.6 Section 4: "QA work queue" Panel

Displays actions requiring attention:
* **`Pending approvals` Box**: Shows waiting FAQ/document reviews (`0` - *"No FAQ approvals are waiting."*).
* **`Overdue actions` Box**: Shows overdue SLA actions (`0` - *"No overdue QA actions."*).

---

### 2.7 Section 5: "Continue working" Panel

Displays quick-access cards for documents recently viewed by the user (*"Documents you preview will appear here for quick access."*).

---

### 2.8 Section 6: "Recently added files" Cards Grid

Displays cards for newly approved QA documents:
* Example Card: `Engineering details.pdf` (2 KB · 2026-07-27).
* **`Preview document` Link**:
  * **What happens when clicked**: Opens the **Inline PDF Viewer Modal Window**, letting the user read the full document on screen without downloading!

---

### 2.9 Floating Action Button: ✦ `AI Chat` (Bottom Right)

* **Visual**: Glowing blue pill button with sparkle icon located in bottom-right corner.
* **What happens when clicked**: Opens an instant **AI Chat Overlay Box** over the dashboard, allowing users to type questions without leaving their current view!

---

## ⚙️ PAGE 3: QAND ADMIN PORTAL (GOVERNANCE & MANAGEMENT)

Accessible when clicking `🔐 QAND Admin Portal` or logging in as **QA Admin**.

```
+-----------------------------------------------------------------------------------+
| 🚗 QAND Admin Governance Portal | [ ↩️ Return to Mizenboshi Portal ]               |
+-----------------------------------------------------------------------------------+
| NAVIGATION TABS                                                                   |
| [📊 Dashboard] [❓ FAQ Manager] [📄 PDF Library] [📉 Gap Analytics] [🎫 Tickets] [👥 Users]|
+-----------------------------------------------------------------------------------+
| TAB CONTENT AREA                                                                  |
| (Displays selected administrative tab view)                                       |
+-----------------------------------------------------------------------------------+
```

---

### 3.1 Governance Header Bar
* **Title ("QAND Admin Governance Portal")**: Identifies administrative mode.
* **↩️ `Return to Mizenboshi Portal` Button**: Switches screen back to **Page 2: Mizenboshi Workspace**.

---

### 3.2 Administrative Tabs Breakdown

#### Tab 1: 📊 Executive Overview Dashboard
* Displays server status, overall query traffic analytics, system memory footprint, and overdue SLA action tables.

#### Tab 2: ❓ FAQ Knowledge Base Manager
* **Form Inputs**: Question text box, Answer textarea, Department selector (`Service`, `Insurance`, `Engineering`, `QA`).
* **💾 Save FAQ Button**: Saves Q&A pair and **re-indexes vector embeddings instantly**.
* **📁 Bulk PDF Import Dropzone**: Drag-and-drop Q&A PDF parser.
* **Table & 🗑️ Delete Button**: Searchable FAQ list with delete confirmation prompt.

#### Tab 3: 📄 Technical PDF Document Library & Quality Review
* **Upload Form**: Select Model, Engineering Team, Category, and PDF file (Max 15MB).
* **Automatic Document Quality Score Gauge (0-100)**: Checks for mandatory pointers (`Introduction`, `Methodology`, `Results`, `Conclusion`, `Safety Warning`).
* **Quality Gate**: Scores $< 60$ cannot be submitted for approval.
* **Status Pipeline**: `Draft` ➡️ `Pending QA Approval` ➡️ `Approved` / `Rejected`.
* **Action Buttons**:
  * **`Submit for QA Approval` Button**: Moves draft to QA review queue.
  * **`Review & Decide` Button (QA Admin)**: Opens modal to approve or reject with comments.
  * **`Preview document` Button**: Opens inline PDF reader modal.

#### Tab 4: 📉 Knowledge Gap Analytics
* **Unanswered Queries Log Table**: Displays user queries with confidence $< 45\%$.
* **Negative Feedback Log Table**: Displays queries where users clicked 👎 Thumbs Down.
* **➕ "Convert to FAQ" Button**: **One-click button that pre-fills the Tab 2 FAQ form with the exact unanswered query text!**

#### Tab 5: 🎫 Support Escalation Tickets
* **Status Filters**: `All`, `New`, `In Progress`, `Resolved`.
* **Table & SLA Warning Badges**:
  * 🟢 **Green Pill ($< 24\text{ hours}$)**.
  * 🟡 **Yellow Pill ($24 - 48\text{ hours}$)**.
  * 🔴 **Red Flashing Badge ($\ge 48\text{ hours}$ - OVERDUE SLA BREACH!)**.
* **Status Selector**: Changing status to `Resolved` decrements open ticket counters on the main dashboard.

#### Tab 6: 👥 User Roles, System Settings & Security Audit Logs
* **Create User Modal**: Create accounts with roles: `QA Admin` (Full control), `QA`, `Engineering`, `Production`, `Parts Quality`.
* **System Settings**: Enable/disable vehicle models and configure retention policies.
* **Security Audit Trail Table**: Chronological log of the last 1,000 sensitive system actions (*who uploaded, who approved, who deleted*).

---
*Mizenboshi & QAND Admin Portals Manual — Maintained by Maruti Suzuki Quality Assurance Team.*
