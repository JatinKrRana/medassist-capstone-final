
# 🧠 MedAssist GenAI — Task 02: Agent with External Tools
---

## 🩺 Overview

This task demonstrates a **LangChain agent** powered by **Google Gemini 2.5 Flash**, which can dynamically call external tools to handle clinical or administrative queries.

The agent is capable of performing:
1. **Medication dosage calculation**
2. **BMI computation**
3. **Insurance eligibility checking**
4. **External API call to fetch insurance data (mock server)**

---

Explaination Video:- https://drive.google.com/file/d/1_OmmqD6zUpzhkID-PpIqPsXYFwdDPUks/view?usp=sharing

## ⚙️ Folder Structure

```bash
task-02-agent-tools/
├── tools_config.py          # contains the tools (dosage, bmi, insurance client)
├── agent_runner.py            # builds & runs the agent (LangChain + tools)
├── list_models.py
├── mock_insurance_api.py   # small FastAPI app that emulates insurance eligibility
├── agent_with_tools.ipynb
├── requirements.txt
├── README.md
└── .env                     # store local API keys for dev (ignored in git)
```
---

## 🚀 Features

### 🧩 1. Dynamic Agent Reasoning
Uses LangChain’s `AgentExecutor` with a Gemini model (`gemini-2.5-flash`) for reasoning and tool invocation.

### ⚕️ 2. Medical Utility Tools
- **Dosage Calculator** — computes a simulated single-dose value based on weight and age.  
- **BMI Calculator** — determines body mass index and category.  
- **Insurance Eligibility Checker** — applies simple local rules for eligibility simulation.  
- **External API Tool** — fetches insurance details from a mock REST API (port 8000).

### 🧱 3. Modular Design
Each tool is implemented as an independent Python function wrapped using `StructuredTool.from_function()` — ensuring strong input validation and predictable outputs.

---

## 🧰 Setup Instructions

### 1️⃣ Create and Activate Virtual Environment

```bash
cd "Y:\MedAssist GenAI Project\task-02-agent-tools"
python -m venv .venv
.venv\Scripts\activate
````

### 2️⃣ Install Dependencies

```bash
pip install -r requirements.txt
```

### 3️⃣ Configure Environment Variables

Create a `.env` file in the same directory:

```
GOOGLE_API_KEY=your_api_key_here
```

### 4️⃣ Run the Agent

```bash
python agent_runner.py
```

---

## 🧠 Agent Workflow

When executed, the agent performs reasoning based on the input query and decides which tool(s) to call.

Example flow for dosage calculation:

```
User Input: "What is a single paracetamol dose for a 12-year-old weighing 40 kg?"

↓
Gemini reasoning...
↓
Tool Invoked: dosage_calculator
↓
Tool Input: {"drug": "paracetamol", "weight_kg": 40.0, "age_years": 12.0}
↓
Output: {"dose_mg": 600, "range": "400–600 mg"}
↓
Final Answer: "A single paracetamol dose for a 12-year-old weighing 40 kg is 600 mg."
```

---

## 🧪 Example Outputs

### **1️⃣ Dosage Calculation**

```
A single paracetamol dose for a 12-year-old weighing 40 kg is 600 mg.
```

### **2️⃣ BMI Calculation**

```
The BMI for an individual weighing 70 kg and 1.75 m tall is 22.86 (Normal range).
```

### **3️⃣ Insurance Eligibility**

```
The patient is eligible for the premium insurance plan.
```

### **4️⃣ External API (Mock Server)**

If the mock API is **not running**, you’ll see:

```
Error: No connection could be made because the target machine actively refused it.
```

Once the mock server is active, the output will return a JSON response:

```
{
  "patient_id": "123A",
  "plan": "premium",
  "eligible": true,
  "valid_till": "2026-01-01"
}
```

---

## 🌐 Running the Mock API (Optional)

To fully test the **external API tool**, you can spin up a **FastAPI mock server** locally.

### FastAPI Server Example (`mock_api.py`)

```python
from fastapi import FastAPI

app = FastAPI()

@app.get("/insurance/{patient_id}")
def get_insurance(patient_id: str):
    return {
        "patient_id": patient_id,
        "plan": "premium",
        "eligible": True,
        "valid_till": "2026-01-01"
    }
```

Run this in a new terminal:

```bash
uvicorn mock_api:app --host 0.0.0.0 --port 8000
```

### ✅ Expected result:

The agent should now connect successfully and return the mock insurance details.

---

## 🖼️ Screenshots

### 1️⃣ Agent Execution Console

⬜️ <img width="2055" height="688" alt="Screenshot 2025-10-12 221950" src="https://github.com/user-attachments/assets/c7488e9f-50ca-460e-896b-0cd97ca56d0e" />

⬜️ <img width="2044" height="713" alt="Screenshot 2025-10-12 222006" src="https://github.com/user-attachments/assets/b642abe5-eed9-4ccb-b92e-c18682cb9add" />

---

### 2️⃣ Mock API Server Running on Port 8000

⬜️ <img width="2108" height="1021" alt="Screenshot 2025-10-12 222152" src="https://github.com/user-attachments/assets/579351c5-c42e-47b1-a629-b97ef49837c5" />

⬜️ <img width="1695" height="333" alt="Screenshot 2025-10-12 222230" src="https://github.com/user-attachments/assets/c0e018a1-9a7f-4633-b7de-d854ca79a2a8" />

---

## 📦 Dependencies

* `langchain >= 0.3.0`
* `langchain-google-genai >= 2.0.10`
* `google-generativeai >= 0.8.5`
* `python-dotenv`
* `requests`
* `fastapi` *(for mock API)*
* `uvicorn` *(for running the API)*

---

## 🧩 Sample Tool Configurations

| Tool                            | Function                             | Input Parameters                 | Output                       |
| ------------------------------- | ------------------------------------ | -------------------------------- | ---------------------------- |
| `dosage_calculator`             | Computes simulated medication dosage | `drug`, `weight_kg`, `age_years` | Dict with mg values          |
| `bmi_calculator`                | Calculates BMI & category            | `weight_kg`, `height_m`          | Dict with BMI value & status |
| `insurance_eligibility_checker` | Checks local rule-based eligibility  | `age`, `plan`, `preexisting`     | Eligibility status           |
| `call_external_insurance_api`   | Calls external mock REST API         | `patient_id`                     | JSON response from API       |

---

## 🧾 Notes

* The **Gemini model** is used only for reasoning and tool orchestration — not for real-world medical computation.
* All dosage and eligibility logic is **fictional and simplified**.
* This setup lays the foundation for **Task-03**, where memory, retrieval, or advanced reasoning will be added.

---

## 🏁 Conclusion

✅ **Task 02 successfully demonstrates**:

* A functional Gemini + LangChain agent
* Integration of structured Python tools
* Basic external API connectivity
* Modular, reproducible project setup
