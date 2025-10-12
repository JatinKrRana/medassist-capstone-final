# 🏥 MedAssist GenAI Capstone – Final Submission

This repository contains the **final deliverables** for the MedAssist GenAI Capstone project.
Our goal was to rapidly prototype GenAI-powered hospital solutions that improve patient care, doctor productivity, and compliance reporting — and to prove MedAssist can compete with HealthNext’s AI upgrade.

---

## 📌 Project Overview

**MedAssist** operates 5 multispecialty hospitals and 20 outpatient clinics.
Competitors have launched AI-powered digital assistants, automated case summaries, and compliance workflows.
Our 7-day sprint focused on building a **working prototype** of MedAssist IQ with:

* 🗨️ **Memory-enabled Patient Chatbot**
* 🤖 **AI Agent with Tool Access**
* 📄 **Document QA (RAG)**
* 🧠 **Multi-step Retrieval with Memory**
* 📊 **SQL-based Data Querying**
* 📝 **Summarization Engine**
* 🔔 **Workflow Automation with n8n**

Each module is implemented as a separate folder with its own code, README, and a short explanation video.

---

## 📂 Repository Structure

```
medassist-capstone-final/
│
├── task-01-chatbot-memory/           # Chatbot with memory (LangChain + Gemini)
├── task-02-agent-tools-langgraph/    # AI Agent with external tool access (LangGraph + Gemini)
├── task-03-04-rag/                   # RAG basic + memory/multi-step retrieval
├── task-05-sql-qa/                   # SQL-based QA over structured data
├── task-06-summarization/            # Summarization of clinical/compliance docs
├── task-08-workflow-automation-n8n/  # Workflow automation with n8n (Slack, Gmail, Sheets)
│
├── requirements.txt                  # Python dependencies for LangChain modules
└── README.md                         # (this file)
```

---

## ⚙️ Setup Instructions

### 1️⃣ Python Environment

```bash
python -m venv venv
source venv/bin/activate   # Windows: venv\Scripts\activate
pip install -r requirements.txt
```

### 2️⃣ Environment Variables

Create a `.env` file in the repo root with:

```bash
GEMINI_API_KEY=your_google_gemini_key
OPENAI_API_KEY=optional_if_using_openai
GOOGLE_APPLICATION_CREDENTIALS=path_to_google_credentials.json
```

### 3️⃣ Running Individual Tasks

Each task folder contains its own README with setup & execution instructions.
For example:

* `task-01-chatbot-memory/README.md` → how to run chatbot with memory
* `task-02-agent-tools-langgraph/README.md` → how to run AI agent with external tool access
* `task-03-04-rag/README.md` → how to run document QA pipelines
* `task-08-workflow-automation-n8n/README.md` → how to run n8n with Docker, import workflows, and test with curl

---

## 🧩 Task-02: AI Agent with External Tool Access

**Objective:**
Build an intelligent **AI agent** that can call external tools such as a **dosage calculator**, **BMI calculator**, and **insurance eligibility checker (dummy API)** to assist hospital staff and patients in real-time.

**Tech Stack:**

* **LLM:** Gemini Pro (Google AI Studio)
* **Frameworks:** LangGraph + LangChain
* **Tools Used:**

  * LangChain built-in calculator
  * Python REPL Tool for inline code execution
  * Requests GET Tool for external API calls

**Implementation Steps:**

1. Install LangGraph:

   ```bash
   pip install langgraph
   ```
2. Define multiple tools using LangChain’s `Tool` schema (e.g., calculator, Python REPL, and HTTP request tools).
3. Implement a **ReAct-style agent** using LangGraph to decide when to invoke each tool.
4. Design structured prompts that guide the agent’s reasoning and tool usage.
5. Example Query:

   > “What’s the dosage of paracetamol for a 12-year-old, 40 kg child?”
   > The agent reasons, calls the dosage calculator, and returns the correct dose.
6. Ensure **multi-step reasoning** and **trajectory visualization** via LangGraph.

**Outcome:**
A fully functional, tool-enabled AI Agent capable of executing calculations, calling APIs, and reasoning across multiple steps — demonstrating how MedAssist IQ can empower doctors, pharmacists, and administrative teams through intelligent automation.

---

## 👥 Team Contributions

| Member               | Contribution                                              |
| -------------------- | --------------------------------------------------------- |
| **Jatin Kumar Rana** | SQL QA, workflow automation, AI Agent (Tool Access)       |
| **Jatin Kanyan**     | Chatbot Memory Chain, RAG Pipelines, Summarization Chains |

---

## ✅ Key Learnings

* **LangChain + Gemini** made it easy to build multi-step conversational pipelines.
* **LangGraph Agents** allowed controlled reasoning and external API calls.
* **FAISS + RAG** enabled fast document QA over hospital protocols.
* **n8n** provided a no-code way to integrate alerts and logging with Slack, Gmail, and Sheets.
* The modular design allows MedAssist to expand quickly — future steps can include **FHIR integration** and **EHR ticketing**.

---

## 🏁 Final Status

✔️ All required tasks implemented
✔️ Repo structured as per submission guidelines
✔️ README, requirements.txt, workflows, and videos included

This prototype proves that **MedAssist** can deploy AI-driven hospital automation rapidly and effectively.

---
