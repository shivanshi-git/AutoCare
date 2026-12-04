# 🚗 AutoCare Web Portal: Complete Frontend Component & Page Interaction Manual

Welcome to the **Complete Frontend Component & Page Interaction Manual** for **AutoCare**. 

This comprehensive manual provides an exhaustive, non-technical breakdown of every screen, layout section, sidebar, tab, form, button, dropdown, status badge, modal window, and visual indicator across the AutoCare web interface. 

It explains **what every button does**, **what happens when a user clicks it**, and **how all pages and components connect to one another** in real-world workflows.

---

## 🗺️ SECTION 1: SYSTEM ARCHITECTURE & INTER-PAGE CONNECTIVITY

AutoCare consists of two primary web page interfaces:
1. **Customer Chatbot Assistant (`index.html`)**: The public-facing / staff search interface for asking natural-language questions and retrieving verified answers.
2. **Admin & Governance Control Center (`admin.html`)**: The staff portal for monitoring analytics, approving documents, managing FAQs, resolving support tickets, and managing users.

### 🔄 Inter-Page & Inter-Component Connection Map

```mermaid
graph TD
    subgraph Page1["💬 PAGE 1: Customer Assistant (index.html)"]
        ChatInput["💬 Chat Input Bar & Send Button"]
        Chips["🏷️ Quick Topic Chips"]
        ModelFilter["🚗 Model Filter Dropdown"]
        FeedbackBtns["👍 / 👎 Feedback Buttons"]
        EscalationBtn["📞 Raise Escalation Ticket Button"]
        AuthBtn["🔐 Staff Login Button"]
        CitationLink["📄 View Document Preview Button"]
    end

    subgraph Page2["⚙️ PAGE 2: Admin Control Center (admin.html)"]
        Dashboard["📊 Tab 1: Executive Dashboard"]
        FAQTab["❓ Tab 2: FAQ Manager"]
        DocTab["📄 Tab 3: PDF Document Library"]
        GapTab["📉 Tab 4: Knowledge Gap Analytics"]
        TicketTab["🎫 Tab 5: Support Escalation Tickets"]
        UserTab["👥 Tab 6: User Roles & Audit Logs"]
    end

    AuthBtn -->|Opens Auth Modal & Redirects| Page2
    EscalationBtn -->|Creates Ticket| TicketTab
    FeedbackBtns -->|Logs Negative Feedback| GapTab
    ChatInput -->|Unanswered Query Logged| GapTab
    CitationLink -->|Opens Preview Modal| DocTab
    GapTab -->|1-Click Convert to FAQ| FAQTab
    DocTab -->|Approved PDF content indexed| ChatInput
    FAQTab -->|New FAQ added| ChatInput
    TicketTab -->|Updates Open Ticket Count| Dashboard
    DocTab -->|Updates Pending Approvals Count| Dashboard
```

---

## 💬 SECTION 2: PAGE 1 — CUSTOMER & STAFF CHATBOT INTERFACE (`index.html`)

The Customer Assistant interface is designed for effortless navigation and fast information retrieval.

```
+-----------------------------------------------------------------------------------+
| 🚗 AutoCare Logo | AutoCare Knowledge Assistant                 [ 🌓 Theme ] [ 🔐 Staff Login ] |
+-------------------------------+---------------------------------------------------+
| SIDEBAR                       | MAIN CHAT AREA                                    |
| [ + New Conversation ]        | +-----------------------------------------------+ |
|                               | | 🤖 Welcome to AutoCare Knowledge Assistant!    | |
| VEHICLE MODEL FILTER          | | How can I assist you today with Maruti Suzuki  | |
| [ All Models            v ]   | | preventive quality procedures?                | |
|                               | +-----------------------------------------------+ |
| DEPARTMENT FILTERS            | | 👤 User: What is the DRBFM process?            | |
| [ All Departments         ]   | +-----------------------------------------------+ |
| [ Service & Maintenance   ]   | | 🤖 Bot Answer + [📄 View Source PDF]          | |
| [ Insurance & Claims      ]   | | Confidence: 88%  [ 👍 Helpful ] [ 👎 Unhelpful]| |
| [ Engineering & Design    ]   | +-----------------------------------------------+ |
| [ Quality Assurance       ]   |                                                   |
|                               | [💬 Type a question...                    ] [Send]|
| QUICK SUGGESTED TOPICS        | [ Chip: DRBFM ] [ Chip: Model 1 Specs ] [ Chip: FAQs ]|
| [ 💡 DRBFM Guidelines     ]   |                                                   |
| [ 💡 Part Inspection      ]   | [ ⚠️ Unsure? Click here to Raise Support Ticket ] |
+-------------------------------+---------------------------------------------------+
```

---

### 2.1 Header Control Bar

Located at the very top of `index.html`, the Header Control Bar stays visible at all times.

* **1. Brand Logo & Title**: Displays the AutoCare badge and platform name. Clicking it refreshes the conversation.
* **2. 🌓 Theme Switcher Button (`#themeToggle`)**:
  * **Visual**: Icon showing a sun/moon symbol.
  * **What it does**: Toggles the screen theme between **Light Mode** (white/blue contrast) and **Dark Mode** (sleek dark blue/grey).
  * **User Benefit**: Prevents eye strain during night shifts in manufacturing plants.
* **3. 🔐 Staff Login Button (`#loginBtn`)**:
  * **Visual**: Lock icon with text "Staff / Admin Login".
  * **What happens when clicked**: Opens the **Portal Authentication Modal Popup**, allowing QA Admins, Engineers, and Staff to enter credentials and switch to `admin.html`.

---

### 2.2 Left Sidebar (Navigation & Filters)

The left sidebar gives users fine-grained control over search context.

* **1. ➕ New Conversation Button (`#newChatBtn`)**:
  * **Visual**: Blue rounded button with a plus icon.
  * **What it does**: Clears the active chat window, resets conversation history, and restores the initial welcome message.
* **2. 🚗 Vehicle Model Filter Dropdown (`#modelSelect`)**:
  * **Options**: `All Models`, `Model 1`, `Model 2`, `Model 3`, `Model 4`.
  * **What it does**: Restricts chatbot search exclusively to technical documents and FAQs matching the selected vehicle model.
  * **Connection**: Filters the citation results returned by the backend.
* **3. 🏷️ Department Quick Filter Chips**:
  * **Buttons**: `Service & Maintenance`, `Insurance`, `Spare Parts`, `Roadside Assistance`, `Engineering`, `QA`.
  * **What happens when clicked**: Highlights the selected department chip and filters query answers to that domain.
* **4. 💡 Quick Topic Chips**:
  * **Buttons**: Pre-set buttons like *"DRBFM Guidelines"*, *"Part Inspection Rules"*, *"Model 1 Specifications"*.
  * **What happens when clicked**: Automatically copies the topic text into the chat input bar and submits it as a query instantly.

---

### 2.3 Main Chat Conversation Panel

The central region where the conversation takes place.

* **1. Welcome Banner**: Displayed when a user first lands on the page. Explains what AutoCare can answer.
* **2. User Message Bubbles**:
  * **Appearance**: Aligned to the right side with a solid blue background and white text. Shows what the user asked.
* **3. Bot Answer Bubbles**:
  * **Appearance**: Aligned to the left with a clean light background and dark text. Displays the AI-generated or FAQ-matched response.
* **4. 📊 Confidence Score Badge**:
  * **Appearance**: Small pill badge next to the answer showing percentage (e.g. `Confidence: 85%`).
  * **Colors**:
    * 🟢 **Green ($\ge 75\%$)**: High confidence match.
    * 🟡 **Yellow ($45\% - 74\%$)**: Moderate confidence match.
    * 🔴 **Red ($< 45\%$)**: Low confidence fallback.
* **5. 📄 Source Citation & Document Preview Cards**:
  * **Appearance**: White container box attached below the bot answer.
  * **Information Shown**: Document Name (e.g. `Engineering_details.pdf`), Model Badge (`Model 1`), Team Tag (`Engineering Team 1`), Page Number (`Page 3`), and a 2-line text excerpt.
  * **👁️ "View Document Preview" Button**: Clicking this button opens an **Inline PDF Preview Modal**, displaying the exact source page of the PDF manual without leaving the page!
* **6. Rate Answer Buttons**:
  * **👍 Thumbs Up Button**: Clicking registers positive feedback. Shows a green "Thank you!" badge.
  * **👎 Thumbs Down Button**: Clicking opens a feedback note popup, registers negative feedback, and **automatically logs an entry in Tab 4 (Knowledge Gap Analytics) on `admin.html`** for QA managers to fix!

---

### 2.4 Chat Input Bar & Action Triggers

Located at the bottom of the main chat area.

* **1. Query Input Textbox (`#chatInput`)**:
  * **What it does**: Multi-line or single-line text input field where users type questions. Supports pressing `Enter` to send.
* **2. 🚀 Send Button (`#sendBtn`)**:
  * **Visual**: Solid blue rounded button with a paper plane icon.
  * **What it does**: Submits the query, disables input while loading, displays typing dots, and renders the bot answer.
* **3. 📞 "Raise Escalation Ticket" Alert Banner**:
  * **Trigger**: Automatically pops up if confidence is below 45% or if a user clicks 👎 Thumbs Down.
  * **Visual**: Amber warning banner with a prominent button: **"Raise Escalation Ticket"**.
  * **What happens when clicked**: Opens the **Escalation Support Ticket Modal Popup**.

---

### 2.5 Modals & Popups on `index.html`

#### A. 📞 Escalation Support Ticket Modal (`#escalationModal`)
Opened when a user needs human support.

* **Form Fields**:
  1. **Full Name Field**: User's name.
  2. **Email Address Field**: Contact email.
  3. **Phone Number Field**: Mobile number.
  4. **Department Dropdown**: Select target department (`QA`, `Engineering`, `Production`, `Parts Quality`).
  5. **Query Textbox**: Pre-filled with the question that wasn't answered.
  6. **Reason for Escalation Dropdown**: Options (*Unclear answer, Missing document, Urgent production issue*).
* **Action Buttons**:
  * **Submit Ticket Button**: Validates input, submits ticket to backend, displays a green success confirmation screen with a unique Ticket ID (e.g. `tkt_17234567`), and **sends the ticket directly to Tab 5 (Support Escalation Tickets) on `admin.html`**!
  * **Cancel / Close Button**: Closes the modal.

#### B. 🔐 Portal Authentication Modal (`#loginModal`)
Opened when clicking "Staff / Admin Login".

* **Form Fields**:
  1. **Username Input**: Enter staff username (e.g. `qa_admin`, `engineering_user`).
  2. **Password Input**: Enter password.
* **Action Buttons**:
  * **Login Button**: Authenticates user credentials, receives session token, sets user role permissions, and **redirects the browser to `admin.html`**.
  * **Cancel Button**: Closes login modal.

---

## ⚙️ SECTION 3: PAGE 2 — ADMIN & GOVERNANCE CONTROL CENTER (`admin.html`)

The Admin Control Center is the central management portal for QA Leads, Engineers, and Administrators.

```
+-----------------------------------------------------------------------------------+
| 🚗 AutoCare Admin | [👤 QA Administrator (QA Admin)] [ 🌓 Theme ] [ 🚪 Logout ]     |
+-----------------------------------------------------------------------------------+
| NAVIGATION TABS                                                                   |
| [📊 Dashboard] [❓ FAQ Manager] [📄 PDF Library] [📉 Gap Analytics] [🎫 Tickets] [👥 Users]|
+-----------------------------------------------------------------------------------+
| TAB CONTENT AREA                                                                  |
| (Displays active tab content based on selected button)                            |
|                                                                                   |
+-----------------------------------------------------------------------------------+
```

---

### 3.1 Top Header & User Identity Bar

* **1. App Logo & Portal Title**: Identifies admin workspace.
* **2. 👤 Active User Identity Pill**:
  * **Information Shown**: User's Name (`QA Administrator`), Role Badge (`QA Admin` in red/gold), and Department (`QA`).
* **3. 🕒 Live System Clock**: Displays current date and time.
* **4. 🌓 Dark/Light Mode Switcher**: Toggles theme across admin dashboard.
* **5. 🚪 Logout Button (`#logoutBtn`)**:
  * **What it does**: Destroys active session token, logs out user, and redirects back to `index.html`.

---

### 3.2 Main Tab Navigation Bar

Located below the top header, this navigation bar controls which tab section is active.

* **Tab 1: 📊 Executive Overview Dashboard**
* **Tab 2: ❓ FAQ Knowledge Base Manager**
* **Tab 3: 📄 Technical PDF Document Library & Quality Review**
* **Tab 4: 📉 Knowledge Gap Analytics**
* **Tab 5: 🎫 Support Escalation Tickets**
* **Tab 6: 👥 User Roles, Settings & Audit Logs** *(Visible only to QA Admin role)*

---

## 📊 SECTION 4: TAB 1 — EXECUTIVE OVERVIEW DASHBOARD

Designed for managers to get an instant snapshot of system health, query volume, SLA alerts, and model launch readiness.

```
+-----------------------------------------------------------------------------------+
| 📊 EXECUTIVE OVERVIEW DASHBOARD                                                    |
+------------------+------------------+------------------+--------------------------+
| 💬 QUERIES TODAY | 📄 PDF GROUNDED  | 🎫 OPEN TICKETS  | ⏳ PENDING APPROVALS     |
| 142              | 89%              | 3 (1 Overdue!)   | 4 Documents              |
| (+12% vs yest)   | High Reliability | [View Tickets ➔] | [Review Documents ➔]     |
+------------------+------------------+------------------+--------------------------+
| 📈 7-DAY TRAFFIC TREND (CANVAS CHART)                                             |
| [ Graphic line chart showing query spikes from Mon to Sun ]                       |
+-----------------------------------------------------------------------------------+
| 🚗 MIZEN BOUSHI MODEL LAUNCH PIPELINE                                             |
| +-------------------------+ +-------------------------+ +-----------------------+ |
| | Model 1: 100% Complete  | | Model 2: 75% In-Process | | Model 4: Planned Q4 | |
| | 12/12 Docs Approved     | | 9/12 Docs Approved      | | Awaiting Uploads    | |
| +-------------------------+ +-------------------------+ +-----------------------+ |
+-----------------------------------------------------------------------------------+
| ⚠️ OVERDUE ACTION ITEMS (SLA > 48 HOURS WARNING TABLE)                            |
| Ticket ID | Customer Query             | Dept  | Age   | Action                   |
| tkt_8821  | Defect in Model 2 chassis  | QA    | 52 hrs| [ 🛠️ Resolve Ticket ➔ ]  |
+-----------------------------------------------------------------------------------+
```

---

### 4.1 Today's Operational Metric Cards

Four top summary cards displaying live metrics.

1. **💬 Queries Today Card**:
   * **Shows**: Total search queries executed today + percentage change compared to yesterday.
2. **📄 Document Grounded Ratio Card**:
   * **Shows**: Percentage of answers generated directly from official PDF technical manuals.
3. **🎫 Open Tickets Card**:
   * **Shows**: Count of unresolved escalation tickets.
   * **Action Link**: Clicking **"View Tickets ➔"** instantly switches navigation to **Tab 5 (Support Escalation Tickets)**!
4. **⏳ Pending Approvals Card**:
   * **Shows**: Count of uploaded PDF documents awaiting QA Admin review.
   * **Action Link**: Clicking **"Review Documents ➔"** switches navigation to **Tab 3 (PDF Library)**!
5. **🚨 Overdue Actions Warning Pill**:
   * **Shows**: Red flashing indicator if any ticket has been open for $\ge 48$ hours without resolution.

---

### 4.2 Traffic & Grounding Trend Chart

A visual line/bar chart displaying daily query volume over the last 7 days, highlighting how many queries were document-grounded.

---

### 4.3 Mizen Boushi Model Launch Pipeline Cards

Visual progress cards for every vehicle model in development:
* **Completed Models Card** (e.g. *Model 1*): Shows green progress bar ($100\%$), list of approved documents, and status tag `Complete`.
* **In-Process Models Card** (e.g. *Model 2*): Shows amber progress bar ($75\%$), document counts, and status tag `In QA Review`.
* **Upcoming Models Card** (e.g. *Model 4*): Shows planned launch date (*Q4 2026*) and status tag `Awaiting Uploads`.

---

### 4.4 Overdue Action Items Table

Lists tickets that have exceeded the 48-hour SLA resolution window.
* **Columns**: Ticket ID, Query text snippet, Department, Age in Hours (e.g. `52 hrs`), and Action Button (**"Resolve Ticket"**).
* **Clicking "Resolve Ticket"**: Jumps directly to that ticket inside Tab 5 for immediate action.

---

## ❓ SECTION 5: TAB 2 — FAQ KNOWLEDGE BASE MANAGER

Allows QA Admins and staff to add, edit, import, and delete FAQ Q&A pairs.

```
+-----------------------------------------------------------------------------------+
| ❓ FAQ KNOWLEDGE BASE MANAGER                                                      |
+-----------------------------------------------------------------------------------+
| ➕ CREATE NEW FAQ PAIR                                                             |
| Question:   [ Type question here...                                             ] |
| Answer:     [ Type detailed answer here...                                      ] |
| Department: [ Auto-Classify Department v ]                                        |
|             [ 💾 Save & Index FAQ Pair ]                                          |
+-----------------------------------------------------------------------------------+
| 📁 BULK PDF Q&A IMPORT DROPZONE                                                    |
| +-------------------------------------------------------------------------------+ |
| | 📄 Drag & Drop Q&A PDF Document here, or click to browse files                | |
| | [ 🚀 Auto-Extract & Import FAQs from PDF ]                                    | |
| +-------------------------------------------------------------------------------+ |
+-----------------------------------------------------------------------------------+
| 🔍 STORED FAQ DATABASE (55 PAIRS)                     [ Search FAQs...        ]   |
| Question                            | Department  | Created Date | Actions        |
| What is the DRBFM review process?   | Engineering | 2026-08-01   | [ 🗑️ Delete ]  |
| How to claim vehicle warranty?      | Insurance   | 2026-08-02   | [ 🗑️ Delete ]  |
+-----------------------------------------------------------------------------------+
```

---

### 5.1 Manual Q&A Creator Form

* **1. Question Input Field (`#faqQuestion`)**: Text box for entering the question text.
* **2. Answer Textarea (`#faqAnswer`)**: Multi-line editor for entering the detailed answer text.
* **3. Department Selector Dropdown (`#faqDept`)**: Select department (*Service, Insurance, Engineering, QA, Parts Quality*) or choose `Auto-Classify`.
* **4. 💾 "Save & Index FAQ Pair" Button (`#saveFaqBtn`)**:
  * **What it does**: Validates fields, saves new Q&A pair, **re-computes vector embeddings instantly**, displays a success alert, and updates the FAQ table.
  * **Connection**: The new FAQ is immediately searchable on `index.html` without restarting the server!

---

### 5.2 Bulk PDF Import Dropzone

* **Drag-and-Drop Box**: Drop a PDF containing structured Q&A pairs.
* **🚀 "Auto-Extract & Import FAQs" Button**:
  * **What it does**: Parses PDF pages, extracts question-answer pairs using intelligent heuristic matching, auto-classifies departments, saves pairs, re-indexes vectors, and reports how many FAQs were added.

---

### 5.3 Stored FAQ Table & Search Filter

* **Search Filter Input Bar**: Type any keyword to filter the table instantly.
* **FAQ Table Columns**: Question text, Answer preview, Department badge, Created date, and Action column.
* **🗑️ Delete FAQ Button**:
  * **What it does**: Prompts a confirmation dialog (*"Are you sure you want to delete this FAQ?"*). Upon confirmation, deletes the pair, updates index, and refreshes table.

---

## 📄 SECTION 6: TAB 3 — TECHNICAL PDF DOCUMENT LIBRARY & QUALITY REVIEW

Used by engineers to upload technical manuals and QA Admins to review, score, approve, or reject documents.

```
+-----------------------------------------------------------------------------------+
| 📄 TECHNICAL PDF DOCUMENT LIBRARY                                                 |
+-----------------------------------------------------------------------------------+
| 📤 UPLOAD ENGINEERING TECHNICAL PDF                                               |
| Model: [ Model 1 v ]  Team: [ Eng Team 1 v ]  Category: [ Design Review v ]      |
| File:  [ 📄 Select PDF File (Max 15MB) ]                                          |
|        [ 📤 Upload & Score PDF Document ]                                         |
+-----------------------------------------------------------------------------------+
| 📊 DOCUMENT COMPLIANCE QUALITY SCORE GAUGE                                        |
| Overall Score: [==========        ] 80 / 100 (Pass Gate >= 60)                     |
| ✅ Found Pointers:  [Introduction] [Methodology] [Results] [Safety Warning]        |
| ❌ Missing Pointers: [Conclusion]                                                 |
+-----------------------------------------------------------------------------------+
| 📚 DOCUMENT REPOSITORY                [ Filter: All | Draft | Pending | Approved ] |
| Name              | Model   | Team       | Score | Status     | Actions          |
| Engine_Spec.pdf   | Model 1 | Eng Team 1 | 80    | Draft      | [📤 Submit QA]   |
| Chassis_Check.pdf | Model 2 | QA Team    | 100   | Pending QA | [✅ Review PDF]  |
| Safety_Rules.pdf  | Model 1 | QA Team    | 100   | Approved   | [👁️ Preview]     |
+-----------------------------------------------------------------------------------+
```

---

### 6.1 PDF Document Upload Form

* **1. Vehicle Model Dropdown (`#docModelSelect`)**: Select model (*Model 1, Model 2, Model 3, Model 4*).
* **2. Engineering Team Dropdown (`#docTeamSelect`)**: Select team (*Engineering Team 1, 2, 3, 4*).
* **3. Category Dropdown (`#docCatSelect`)**: Select category (*New Parts Details, Design Review of New Parts, Approval of Part Details*).
* **4. PDF File Input Picker (`#docFileInput`)**: Choose PDF file up to 15MB.
* **5. 📤 "Upload & Score PDF Document" Button**:
  * **What it does**: Uploads file, extracts pages, runs structural quality pointer checks, calculates score out of 100, saves document with status `Draft`, and updates the table.

---

### 6.2 Automatic Document Compliance Score Gauge

Displays instantaneous quality feedback after PDF upload:
* **Score Meter Bar**: Progress bar showing overall score ($0 - 100$).
* **✅ Found Pointers Badges**: Green tags for detected sections (*Introduction, Methodology, Results, Conclusion, Safety Warning*).
* **❌ Missing Pointers Badges**: Red tags highlighting missing required sections.
* **Quality Gate Rule**:
  * Score $< 60$: Cannot be submitted for approval (Submit button disabled).
  * Score $\ge 60$: Eligible for submission.

---

### 6.3 Document Management Table & Status Pipeline

* **Status Filter Buttons**: `All`, `Draft`, `Pending QA Approval`, `Approved`, `Rejected`.
* **Document Table Columns**: Document Name, Model, Team, Category, Compliance Score, Status Badge, and Action buttons.
* **Status Badges & Action Buttons**:
  1. 📝 **`Draft` Status**:
     * **Action**: **"📤 Submit for QA Approval" Button**.
     * **What happens when clicked**: Checks if score $\ge 60$. If valid, transitions status to `Pending QA Approval`, notifies QA Admins, and **increments the "Pending Approvals" stat card on Tab 1 Dashboard**!
  2. ⏳ **`Pending QA Approval` Status**:
     * **Action**: **"✅ Review & Decide" Button** (Visible to QA Admin role).
     * **What happens when clicked**: Opens the **Document Approval Review Modal**.
  3. ✅ **`Approved` Status**:
     * **Action**: **"👁️ Preview PDF" Button**.
     * **What happens when clicked**: Opens the **Inline PDF Previewer Modal**.
     * **Connection**: Approved documents are indexed and become immediately searchable on `index.html`!
  4. ❌ **`Rejected` Status**:
     * Shows QA Admin review comments. Allows engineer to upload a revised PDF replacement.

---

### 6.4 PDF Approval & Preview Modals

#### A. ✅ Document Approval Review Modal (`#approvalModal`)
* **Review Comments Textarea**: Enter feedback for the engineer.
* **Action Buttons**:
  * **Green "Approve & Publish" Button**: Changes status to `Approved`, indexes document content for chatbot retrieval, and records audit trail log.
  * **Red "Reject / Request Changes" Button**: Changes status to `Rejected`, logs comments, and sends notification to engineer.

#### B. 👁️ Inline PDF Viewer Modal (`#pdfPreviewModal`)
* Embedded browser PDF reader window allowing full document scroll, page zoom, and text search without downloading the file.

---

## 📉 SECTION 7: TAB 4 — KNOWLEDGE GAP ANALYTICS

Tracks questions that the chatbot couldn't answer or questions that received negative user feedback.

```
+-----------------------------------------------------------------------------------+
| 📉 KNOWLEDGE GAP & FEEDBACK ANALYTICS                                             |
+-----------------------------------------------------------------------------------+
| ❓ UNANSWERED QUERIES LOG (BOT CONFIDENCE < 45%)                                  |
| Timestamp           | User Query                  | Closest Match  | Confidence | Actions |
| 2026-08-05 00:45:10 | How to replace EV battery?  | Battery Specs  | 32%        | [➕ FAQ] [🗑️] |
+-----------------------------------------------------------------------------------+
| 👎 NEGATIVE FEEDBACK LOG (USER THUMBS DOWN)                                        |
| Timestamp           | User Query                  | Matched Answer | User Note  | Actions |
| 2026-08-04 22:15:00 | Torque specs for Model 1    | General Torque | Incorrect! | [➕ FAQ] [🗑️] |
+-----------------------------------------------------------------------------------+
```

---

### 7.1 Unanswered Queries Table

* **Data Shown**: Queries where AI confidence was below $45\%$.
* **Columns**: Timestamp, User Query text, Closest FAQ match, AI Confidence score, Actions.
* **Action Buttons**:
  * **➕ "Convert to FAQ" Button**:
    * **What it does**: Switches navigation to **Tab 2 (FAQ Manager)** and **pre-fills the Question input box with the exact unanswered query text**! The QA Admin only needs to type the answer and save!
  * **🗑️ "Dismiss Gap" Button**: Clears entry from log file.

---

### 7.2 Negative Feedback Table

* **Data Shown**: Queries where users clicked 👎 Thumbs Down on `index.html`.
* **Columns**: Timestamp, User Query text, Matched Answer text, User Feedback Note, Action button (**"Convert to FAQ"**).

---

## 🎫 SECTION 8: TAB 5 — SUPPORT ESCALATION TICKETS

Manages help desk tickets submitted by users from `index.html`.

```
+-----------------------------------------------------------------------------------+
| 🎫 SUPPORT ESCALATION TICKETS                                                      |
| Filter Status: [ All Tickets v ]                          [ Search Tickets...   ] |
+-----------------------------------------------------------------------------------+
| Ticket ID | Customer Info           | Query Snippet        | Dept | Age / SLA | Status    |
| tkt_9912  | Rajesh (rajesh@...)     | Defect in Model 2    | QA   | 🟢 12 hrs | [ New v ] |
| tkt_8821  | Amit (amit@...)         | Brake failure specs  | QA   | 🔴 52 hrs | [ In P.v] |
|           |                         |                      |      | OVERDUE!  |           |
+-----------------------------------------------------------------------------------+
```

---

### 8.1 Ticket Grid & Data Table

* **Filter Bar**: Dropdown to filter by status (`All`, `New`, `In Progress`, `Resolved`).
* **Table Columns**: Ticket ID, Customer Name & Contact, Query Text, Escalation Reason, Department Badge, Ticket Age & SLA Indicator, Status Dropdown Selector, Action button.
* **SLA Indicators**:
  * 🟢 **Green Pill ($< 24\text{ hours}$)**: Fresh ticket.
  * 🟡 **Yellow Pill ($24 - 48\text{ hours}$)**: Approaching SLA limit.
  * 🔴 **Red Flashing Badge ($\ge 48\text{ hours}$)**: **OVERDUE SLA BREACH!**
* **Status Dropdown (`New` ➡️ `In Progress` ➡️ `Resolved`)**:
  * **What it does**: Changes ticket status in real-time. Setting status to `Resolved` removes the ticket from overdue warnings and **decrements the "Open Tickets" card on Tab 1 Dashboard**!
* **🗑️ Delete Ticket Button**: Permanently deletes ticket record.

---

## 👥 SECTION 9: TAB 6 — USER ROLES, SETTINGS & AUDIT LOGS

*(Accessible exclusively to users logged in with the **QA Admin** role)*

```
+-----------------------------------------------------------------------------------+
| 👥 USER ROLES, SETTINGS & AUDIT LOGS                                              |
+-----------------------------------------------------------------------------------+
| 👥 USER ACCOUNT MANAGEMENT                           [ ➕ Create New User Account ]|
| Name             | Username     | Role       | Department  | Status   | Actions   |
| QA Administrator | qa_admin     | QA Admin   | QA          | Active   | [ Edit ]  |
| Rahul Sharma     | eng_rahul    | Engineering| Engineering | Active   | [ Edit ]  |
+-----------------------------------------------------------------------------------+
| ⚙️ PLATFORM CONFIGURATION SETTINGS                                                |
| Active Vehicle Models:  [x] Model 1  [x] Model 2  [x] Model 3  [ ] Model 4        |
| Require QA Approval for Engineering Uploads: [ YES (Toggle On) ]                 |
| Document Retention Period: [ 730 Days ]              [ 💾 Save Configuration ]   |
+-----------------------------------------------------------------------------------+
| 📜 SECURITY AUDIT TRAIL LOG (LAST 1000 ACTIONS)                                   |
| Log ID     | Timestamp           | Actor      | Action           | Target Details|
| audit_9012 | 2026-08-05 01:00:12 | qa_admin   | document.approve | Engine_Spec.pdf|
+-----------------------------------------------------------------------------------+
```

---

### 9.1 User Account Management & Creator Modal

* **➕ "Create New User Account" Button**: Opens the **User Creation Modal Window**.
* **User Modal Form Fields**:
  1. **Full Name Input**: Name of employee.
  2. **Username Input**: Unique login username.
  3. **Role Dropdown**: Select role (`QA Admin`, `QA`, `Engineering`, `Production`, `Parts Quality`).
  4. **Department Dropdown**: Select department.
  5. **Password Input**: Set initial password.
* **Users Data Table**: Lists all active users, their roles, departments, status toggle (`Active` / `Inactive`), and Edit buttons.

#### Summary of Role Permissions in Plain English:
* 👑 **QA Admin**: Full unrestricted control (Approve PDFs, manage users, edit settings, delete FAQs).
* 🧪 **QA**: Upload PDFs, submit for approval, view QA dashboards.
* 🛠️ **Engineering**: Upload technical engineering specifications and manuals.
* 🏭 **Production**: Search chatbot and view approved manuals.
* 🔍 **Parts Quality**: Search inspection guidelines and view part quality documents.

---

### 9.2 Platform Configuration Settings Panel

* **Active Vehicle Models Selection**: Checkboxes to enable or disable car models platform-wide.
* **Approval Workflow Toggles**: Enable/disable mandatory QA approval for engineering uploads.
* **💾 "Save Configuration" Button**: Saves settings and updates system behavior globally.

---

### 9.3 Security Audit Trail Log Table

* **What it shows**: Chronological table of every sensitive action performed in AutoCare.
* **Columns**: Audit ID, Timestamp, Actor Name, Role, Action Type (e.g. `document.uploaded`, `faq.deleted`, `user.created`), Target ID, and Details JSON.

---

## 🔄 SECTION 10: END-TO-END WORKFLOW SCENARIOS

Here is how pages and components work together during common user activities:

### Scenario A: Customer Query Escalation to Support Resolution
1. A customer opens `index.html` and asks *"How do I replace the Model 4 battery?"*.
2. Since Model 4 manuals are not yet approved, chatbot confidence is $30\%$ (Low). The bot gives a polite fallback answer and displays the amber **"Raise Escalation Ticket"** banner.
3. Customer clicks **"Raise Escalation Ticket"**. The Escalation Modal pops up. Customer enters phone/email and submits.
4. **Behind the scenes**:
   - The ticket is logged to `escalations.json`.
   - The unanswered query is logged to `unanswered_queries.log`.
   - **Tab 1 Dashboard** on `admin.html` increments the **"Open Tickets"** stat card to 4.
   - **Tab 5 (Tickets)** renders a new ticket card with a green 🟢 SLA badge.
5. A support engineer opens `admin.html`, goes to **Tab 5**, calls the customer, resolves the issue, and changes status to **`Resolved`**.
6. The ticket badge updates, and the Dashboard counter decrements back to 3.

---

### Scenario B: Engineer Uploads PDF ➔ QA Admin Approves ➔ Chatbot Uses It
1. An engineer logs into `admin.html` with role `Engineering`, goes to **Tab 3 (PDF Library)**, selects `Model 1` and `Design Review`, and uploads `New_Engine_Spec.pdf`.
2. AutoCare checks the PDF structure and assigns a score of **80/100** (Pass Gate $\ge 60$). The document is saved as `Draft`.
3. Engineer clicks **"📤 Submit for QA Approval"**. Status changes to `Pending QA Approval`.
4. **Tab 1 Dashboard** updates the **"Pending Approvals"** stat card to 5.
5. A QA Admin logs in, clicks **"Review Documents ➔"** on Tab 1, and jumps to Tab 3.
6. QA Admin clicks **"✅ Review & Decide"**, previews the PDF in the inline viewer modal, types *"Approved for production use"*, and clicks **"Approve & Publish"**.
7. Status changes to `Approved`.
8. **Instant Update**: The PDF content is indexed into vector memory. Now, any customer asking about engine specs on `index.html` gets an instant answer citing `New_Engine_Spec.pdf` with exact page numbers!

---

### Scenario C: Unanswered Query Converted to Published FAQ in 1 Click
1. Multiple users ask *"What is the warranty period for alloy wheels?"* on `index.html`.
2. Because no FAQ or PDF mentions wheel warranty, confidence is low.
3. The query is logged in **Tab 4 (Knowledge Gap Analytics)** on `admin.html`.
4. A QA Admin opens Tab 4, sees *"What is the warranty period for alloy wheels?"* at the top of the Unanswered Queries list.
5. Admin clicks **"➕ Convert to FAQ"**.
6. AutoCare instantly jumps to **Tab 2 (FAQ Manager)** and pre-fills the Question field with *"What is the warranty period for alloy wheels?"*.
7. Admin types the answer: *"Alloy wheels come with a 3-year or 50,000 km manufacturer warranty."* and clicks **"💾 Save & Index FAQ Pair"**.
8. **Result**: Future users asking about wheel warranty on `index.html` receive an instant 100% accurate answer!

---
*AutoCare Complete Frontend Component & Interaction Manual — Maintained by Maruti Suzuki Quality Assurance Team.*
