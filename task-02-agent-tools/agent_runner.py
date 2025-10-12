# agent_runner.py
"""
Task-02 — Agent with External Tools (LangChain v0.3.27 + Gemini 2.5)
✅ Final working version — supports structured tool calling with Gemini 2.5
"""

import os
from dotenv import load_dotenv

from langchain_google_genai import ChatGoogleGenerativeAI
from langchain.agents import AgentExecutor, create_tool_calling_agent
from langchain_core.prompts import ChatPromptTemplate
from langchain_core.tools import StructuredTool

# Import your tools + input schemas
from tools_config import (
    dosage_calculator, bmi_calculator,
    insurance_eligibility_checker, call_external_insurance_api,
    DosageInput, BMIInput, InsuranceCheckInput, APIInput
)

# -------------------------------------------------------------
# 1️⃣ Load environment variables
# -------------------------------------------------------------
load_dotenv()

# -------------------------------------------------------------
# 2️⃣ Configure Gemini LLM
# -------------------------------------------------------------
llm = ChatGoogleGenerativeAI(
    model="gemini-2.5-flash",
    api_key=os.environ["GOOGLE_API_KEY"],
    temperature=0.2,
)

# -------------------------------------------------------------
# 3️⃣ Define Structured Tools
# -------------------------------------------------------------
tools = [
    StructuredTool.from_function(
        dosage_calculator,
        name="dosage_calculator",
        description="Calculate medication dosage for a given drug, weight (kg), and age (years).",
        args_schema=DosageInput,
    ),
    StructuredTool.from_function(
        bmi_calculator,
        name="bmi_calculator",
        description="Compute BMI from weight (kg) and height (m).",
        args_schema=BMIInput,
    ),
    StructuredTool.from_function(
        insurance_eligibility_checker,
        name="insurance_eligibility_checker",
        description="Check simulated insurance eligibility given age, plan, and preexisting condition.",
        args_schema=InsuranceCheckInput,
    ),
    StructuredTool.from_function(
        call_external_insurance_api,
        name="call_external_insurance_api",
        description="Fetch insurance info from a mock API using a patient ID.",
        args_schema=APIInput,
    ),
]

# -------------------------------------------------------------
# 4️⃣ Define Gemini-compatible Prompt (includes agent_scratchpad)
# -------------------------------------------------------------
prompt = ChatPromptTemplate.from_messages([
    (
        "system",
        "You are MedAssist Agent, a helpful AI assistant with access to "
        "medical calculation and insurance tools. Always call the correct tool "
        "when needed, explain briefly, and ensure accurate structured outputs."
    ),
    ("human", "{input}"),
    (
        "placeholder",
        "{agent_scratchpad}"  # ✅ REQUIRED by LangChain agent to track intermediate steps
    ),
])

# -------------------------------------------------------------
# 5️⃣ Create tool-calling agent (function-calling compatible)
# -------------------------------------------------------------
agent = create_tool_calling_agent(
    llm=llm,
    tools=tools,
    prompt=prompt
)

agent_executor = AgentExecutor(agent=agent, tools=tools, verbose=True)

# -------------------------------------------------------------
# 6️⃣ Example test runs
# -------------------------------------------------------------
if __name__ == "__main__":
    print("=== Example 1: Dosage Calculation ===")
    res1 = agent_executor.invoke({
        "input": "What is a single paracetamol dose for a 12-year-old weighing 40 kg?"
    })
    print(res1["output"])

    print("\n=== Example 2: BMI Calculation ===")
    res2 = agent_executor.invoke({
        "input": "Calculate BMI for someone 70 kg and 1.75 m tall."
    })
    print(res2["output"])

    print("\n=== Example 3: Insurance Eligibility ===")
    res3 = agent_executor.invoke({
        "input": "Check insurance eligibility for a 68-year-old with no preexisting conditions on a premium plan."
    })
    print(res3["output"])

    print("\n=== Example 4: External API ===")
    res4 = agent_executor.invoke({
        "input": "Fetch insurance info for patient ID 123A using the API."
    })
    print(res4["output"])
