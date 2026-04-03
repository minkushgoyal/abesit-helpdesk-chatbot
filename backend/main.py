from fastapi import FastAPI, HTTPException
from pydantic import BaseModel
from typing import Optional
import smtplib
from email.mime.text import MIMEText
from fastapi.middleware.cors import CORSMiddleware

app = FastAPI(title="ABESIT College Helpdesk Bot")

app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],  # allow frontend
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)
# ------------------ 1. DATA CONFIGURATION ------------------

COLLEGE_INFO = {
    "name": "ABES Institute of Technology (ABESIT)",
    "code": "290 (B.Tech/MCA/BBA/BCA) | 913 (B.Pharm)",
    "address": "Campus-2, 19th KM Stone, NH-09, Ghaziabad, Uttar Pradesh",
    "nearest_metro": "Noida Electronic City Metro Station (Blue Line), approx. 15 minutes via auto",
    "affiliation": "Dr. A.P.J. Abdul Kalam Technical University (AKTU), Lucknow",
    "placement": (
        "ABESIT has 80%+ average placements. "
        "Highest Package: ₹27 LPA | Average Package: ₹5.5 LPA. "
        "Top recruiters include Amazon, TCS, Infosys, Wipro, Cognizant, Genpact, Coforge."
    ),
    "rules": (
        "Minimum 75% attendance is mandatory. "
        "Professional dress code is compulsory. "
        "Zero tolerance policy towards ragging."
    ),
    "contact": (
        "Email: info@abesit.in | "
        "Phone: +91-8448583370, +91-8448583371"
    )
}

PROGRAMS = {
    "B.Tech CSE": "4 Years | Intake: 360 | Tuition Fee: ₹97,000/year",
    "B.Tech CSE (AI)": "4 Years | Intake: 420 | Tuition Fee: ₹97,000/year",
    "B.Tech CSE (Data Science)": "4 Years | Intake: 120 | Tuition Fee: ₹97,000/year",
    "B.Tech IT": "4 Years | Tuition Fee: ₹97,000/year",
    "BCA": "3 Years | Intake: 120 | Tuition Fee: ₹80,000/year",
    "BBA": "3 Years | Intake: 120 | Tuition Fee: ₹80,000/year",
    "MCA": "2 Years | Intake: 60 | Tuition Fee: ₹97,000/year",
    "B.Pharmacy": "4 Years | Intake: 100 | Tuition Fee: ₹97,000/year"
}

HOSTEL_INFO = (
    "Hostel facilities are available for both boys and girls. "
    "Girls Hostel Fees range from ₹1,10,000 to ₹1,55,000 per year. "
    "Boys Hostel Fees range from ₹1,15,000 to ₹1,55,000 per year. "
    "Security Deposit: ₹5,000 (Refundable). "
    "Vegetarian mess with 4 meals daily."
)

DOCUMENTS = (
    "Required Documents:\n"
    "• JEE Rank Card / Admission Letter\n"
    "• 10th & 12th Mark Sheets (2 copies)\n"
    "• Transfer Certificate (Original)\n"
    "• Migration Certificate\n"
    "• Character Certificate\n"
    "• Medical Certificate\n"
    "• 8 Passport Size Photographs\n"
    "• Aadhaar Card"
)

PAYMENT_INFO = (
    "Fee Payment can be made via Online Portal or RTGS/NEFT.\n"
    "Bank: HDFC Bank, Crossing Republik Branch\n"
    "Account No: 50200031526069\n"
    "IFSC Code: HDFC0009228\n"
    "Cash payments are not allowed."
)

# ------------------ 2. MODELS ------------------

class ChatRequest(BaseModel):
    message: str

class InquiryRequest(BaseModel):
    name: str
    email: str
    phone: str
    query: str

# ------------------ 3. UTILITY FUNCTION ------------------

def send_email_alert(data: InquiryRequest):
    """
    Dummy email function (for demo & GitHub).
    Replace SMTP details for production.
    """
    msg = MIMEText(
        f"Name: {data.name}\nPhone: {data.phone}\nEmail: {data.email}\nQuery: {data.query}"
    )
    msg["Subject"] = f"New Admission Inquiry - {data.name}"
    return True

# ------------------ 4. CHAT LOGIC ------------------

@app.post("/chat")
async def chat(request: ChatRequest):
    user_msg = request.message.lower().strip()

    # Greeting
    if any(word in user_msg for word in ["hi", "hello", "hey"]):
        return {
            "reply": f"Hello! Welcome to {COLLEGE_INFO['name']} Helpdesk. How can I assist you?"
        }

    # Admission
    if any(word in user_msg for word in ["admission", "apply", "eligibility", "how to join"]):
        return {
            "reply": (
                "Admissions are open for 2025–26. "
                "85% seats are filled through AKTU (JEE Main Rank) counseling "
                "and 15% through Management Quota based on 12th merit."
            )
        }

    # Courses
    if any(word in user_msg for word in ["course", "courses", "program", "branch"]):
        courses = "\n".join([f"• {k}: {v}" for k, v in PROGRAMS.items()])
        return {"reply": f"Courses Offered at ABESIT:\n{courses}"}

    # Hostel
    if any(word in user_msg for word in ["hostel", "mess", "room", "accommodation", "stay"]):
        return {"reply": HOSTEL_INFO}

    # Placement
    if any(word in user_msg for word in ["placement", "package", "salary", "job", "company"]):
        return {"reply": COLLEGE_INFO["placement"]}

    # Documents
    if any(word in user_msg for word in ["document", "documents", "certificate", "checklist"]):
        return {"reply": DOCUMENTS}

    # Location / Metro
    if any(word in user_msg for word in ["address", "location", "metro", "where"]):
        return {
            "reply": (
                f"Address: {COLLEGE_INFO['address']}\n"
                f"Nearest Metro: {COLLEGE_INFO['nearest_metro']}"
            )
        }

    # Contact
    if any(word in user_msg for word in ["contact", "phone", "email", "call"]):
        return {"reply": COLLEGE_INFO["contact"]}

    # Payment
    if any(word in user_msg for word in ["pay", "payment", "bank", "ifsc", "rtgs", "neft"]):
        return {"reply": PAYMENT_INFO}
    
    # Fees
    if any(word in user_msg for word in ["fee", "fees", "tuition", "cost"]):
        return {
            "reply": (
                "B.Tech/MCA/B.Pharm Fee: ₹97,000 per year\n"
                "BBA/BCA Fee: ₹80,000 per year\n"
                "Additional charges may apply for uniform, ERP & activities."
            )
        }

    # Rules
    if any(word in user_msg for word in ["rule", "rules", "attendance", "uniform"]):
        return {"reply": COLLEGE_INFO["rules"]}

    # Default fallback
    return {
        "reply": (
            "I'm sorry, I don't have the specific answer for that.\n"
            "Would you like me to connect you with an Admission Counselor?"
        )
    }

@app.post("/contact-us")
async def contact_us(request: InquiryRequest):
    if send_email_alert(request):
        return {
            "message": (
                "Your inquiry has been submitted successfully. "
                "An ABESIT Admission Counselor will contact you shortly."
            )
        }
    raise HTTPException(status_code=500, detail="Email service failed")

# ------------------ RUN APP ------------------

if __name__ == "__main__":
    import uvicorn
    uvicorn.run(app, host="0.0.0.0", port=8000)