# tools_config.py
from typing import Dict, Any
from pydantic import BaseModel, Field
import requests


# ==============================================================
# 1️⃣ Pydantic Input Schemas
# ==============================================================

class DosageInput(BaseModel):
    """Input schema for dosage_calculator"""
    drug: str = Field(..., description="Name of the drug (e.g., 'paracetamol', 'ibuprofen').")
    weight_kg: float = Field(..., gt=0, description="Weight of the patient in kilograms.")
    age_years: float = Field(..., gt=0, description="Age of the patient in years.")


class BMIInput(BaseModel):
    """Input schema for bmi_calculator"""
    weight_kg: float = Field(..., gt=0, description="Weight in kilograms.")
    height_m: float = Field(..., gt=0, description="Height in meters.")


class InsuranceCheckInput(BaseModel):
    """Input schema for insurance_eligibility_checker"""
    age: float = Field(..., gt=0, description="Age of the person.")
    plan: str = Field(..., description="Insurance plan type, e.g., 'basic' or 'premium'.")
    preexisting: bool = Field(..., description="Whether the patient has preexisting conditions.")


class APIInput(BaseModel):
    """Input schema for call_external_insurance_api"""
    patient_id: str = Field(..., description="Unique patient ID string.")
    base_url: str = Field(
        default="http://localhost:8000",
        description="Base URL of the mock insurance API endpoint.",
    )


# ==============================================================
# 2️⃣ Tool Implementations
# ==============================================================

def dosage_calculator(drug: str, weight_kg: float, age_years: float) -> Dict[str, Any]:
    """
    Simulated medication dosage calculator.

    Example:
      - Paracetamol: 15 mg/kg (single dose), range 10–15 mg/kg
      - Ibuprofen: 10 mg/kg

    Returns:
      {
        "drug": "paracetamol",
        "weight_kg": 40,
        "age_years": 12,
        "dose_mg": 600,
        "dose_range_mg": "400-600",
        "note": "Simulated demo calculator — not medical guidance."
      }
    """
    drug = drug.lower().strip()
    if weight_kg <= 0:
        return {"error": "Invalid weight"}

    if drug in ("paracetamol", "acetaminophen"):
        dose_mg = round(15 * weight_kg)
        min_mg = round(10 * weight_kg)
        max_mg = round(15 * weight_kg)
        return {
            "drug": "paracetamol",
            "weight_kg": weight_kg,
            "age_years": age_years,
            "dose_mg": dose_mg,
            "dose_range_mg": f"{min_mg}-{max_mg}",
            "note": "Simulated demo calculator — not medical guidance.",
        }

    elif drug == "ibuprofen":
        dose_mg = round(10 * weight_kg)
        return {
            "drug": "ibuprofen",
            "weight_kg": weight_kg,
            "age_years": age_years,
            "dose_mg": dose_mg,
            "note": "Simulated demo calculator — not medical guidance.",
        }

    return {"error": f"Drug '{drug}' not supported in demo."}


def bmi_calculator(weight_kg: float, height_m: float) -> Dict[str, Any]:
    """
    Compute Body Mass Index (BMI).
    BMI = weight_kg / (height_m^2)

    Categories:
      <18.5 → Underweight
      18.5–24.9 → Normal
      25–29.9 → Overweight
      ≥30 → Obese
    """
    if weight_kg <= 0 or height_m <= 0:
        return {"error": "Invalid inputs"}

    bmi = round(weight_kg / (height_m * height_m), 2)
    if bmi < 18.5:
        category = "Underweight"
    elif bmi < 25:
        category = "Normal"
    elif bmi < 30:
        category = "Overweight"
    else:
        category = "Obese"

    return {"bmi": bmi, "category": category}


def insurance_eligibility_checker(age: float, plan: str, preexisting: bool) -> Dict[str, Any]:
    """
    Demo insurance rule checker.

    Rules:
      - If preexisting=True and plan='basic' → not eligible
      - Age > 75 → manual review
      - Else → eligible

    Returns: { "eligible": bool, "reason": str }
    """
    if age < 0:
        return {"error": "Invalid age"}

    if preexisting and plan.lower() == "basic":
        return {"eligible": False, "reason": "Preexisting conditions excluded in basic plan."}
    elif age > 75:
        return {"eligible": False, "reason": "Age > 75 — manual review required."}

    return {"eligible": True, "reason": "Meets demo eligibility"}


def call_external_insurance_api(patient_id: str, base_url: str = "http://localhost:8000") -> Dict[str, Any]:
    """
    Mock external API call.
    Simulates a call to an insurance API endpoint like /insurance/{patient_id}.
    If no server is running, returns an error gracefully.
    """
    url = f"{base_url}/insurance/{patient_id}"
    try:
        r = requests.get(url, timeout=5)
        r.raise_for_status()
        return r.json()
    except Exception as e:
        return {"error": str(e)}
