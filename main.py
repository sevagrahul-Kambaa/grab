from fastapi import FastAPI, HTTPException
from pydantic import BaseModel
from typing import Optional, List

app = FastAPI()

# -----------------------------
# MOCK DATABASES
# -----------------------------

stores_db = {
    "620001": [
        {
            "name": "Trichy Central Store",
            "address": "Main Road, Trichy",
            "phone": "9876543210",
            "hours": "9 AM - 9 PM"
        }
    ],
    "600001": [
        {
            "name": "Chennai Hub",
            "address": "Parrys Corner, Chennai",
            "phone": "9123456780",
            "hours": "8 AM - 10 PM"
        }
    ]
}

# -----------------------------
# REQUEST MODELS
# -----------------------------

class PincodeRequest(BaseModel):
    pincode: str

class RejoinRequest(BaseModel):
    full_name: str
    employee_id: Optional[str]
    reason: str

class ComplaintRequest(BaseModel):
    employee_id: str
    issue_type: str
    description: str

class SalaryIssueRequest(BaseModel):
    employee_id: str
    month: str
    expected_amount: float
    received_amount: float

class IncentiveRequest(BaseModel):
    employee_id: str
    period: str
    issue: str

class BankUpdateRequest(BaseModel):
    employee_id: str
    reason: str


# -----------------------------
# APIs
# -----------------------------

@app.get("/")
def home():
    return {"message": "Grievance API Running 🚀"}


# 1️⃣ STORE LOOKUP
@app.get("/store-by-pincode")
def get_store(pincode: str):
    if len(pincode) != 6 or not pincode.isdigit():
        raise HTTPException(status_code=400, detail="Invalid pincode")

    stores = stores_db.get(pincode)

    if not stores:
        return {"message": "No stores found for this pincode"}

    return {"stores": stores}


# 2️⃣ REJOIN REQUEST
@app.post("/rejoin")
def rejoin_user(data: RejoinRequest):
    return {
        "message": "Rejoin request submitted successfully",
        "data": data
    }


# 3️⃣ SUBMIT COMPLAINT
@app.post("/complaint")
def submit_complaint(data: ComplaintRequest):
    return {
        "message": "Complaint submitted. HR will review within 3 days",
        "data": data
    }


# 🚨 HARASSMENT ESCALATION
@app.post("/harassment")
def harassment_escalation(data: ComplaintRequest):
    return {
        "message": "🚨 Escalated to senior HR. Expect response within 2 hours",
        "priority": "HIGH",
        "data": data
    }


# 4️⃣ SALARY ISSUE
@app.post("/salary-issue")
def salary_issue(data: SalaryIssueRequest):
    return {
        "message": "Salary issue logged. Resolution within 3 working days",
        "data": data
    }


# 5️⃣ INCENTIVE ISSUE
@app.post("/incentive")
def incentive_issue(data: IncentiveRequest):
    return {
        "message": "Incentive issue logged. Resolution within 7 working days",
        "data": data
    }


# 6️⃣ BANK UPDATE REQUEST
@app.post("/bank-update")
def bank_update(data: BankUpdateRequest):
    return {
        "message": "Bank update request submitted. Processed within 4 hours",
        "data": data
    }


# 7️⃣ GENERIC UPLOAD (SIMULATION)
@app.post("/upload-proof")
def upload_proof(employee_id: str, description: str):
    return {
        "message": "Proof received successfully",
        "employee_id": employee_id,
        "description": description
    }