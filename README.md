# 🔧 FixTrack — HVAC Billing Audit & Quotation System

## 1. Project Description

FixTrack is a lightweight Python and Streamlit application built for a real B2B HVAC maintenance and industrial repair contractor after physical fieldwork invalidated the initial assumption that they needed a daily job-status tracker.

Instead of forcing an unused dispatch workflow onto a team managing 1–3 active sites at a time, FixTrack solves three verified operational problems discovered in their FY 2025–26 Tax Invoices and supplier bills:
- **Automated Invoice Auditing:** Detects line-item arithmetic errors, subtotal typos, missing quantity units, and 9% CGST/SGST discrepancies without deleting raw records.
- **Financial Separation & Historical Rate Card:** Isolates active client sales from cancelled invoices and supplier purchase bills while surfacing min/average/max historical unit rates to keep future quotes consistent.
- **6-Bucket Contractor Bidding Calculator:** Models the business's exact pre-bid formula (raw materials, machine charges, labour, supervision, travel, and outstation lodging/food) plus a 20–30% profit margin and 18% GST.

## 2. Business & Location

- **Business:** Sarita Engineering Works
- **Proprietor / Contact:** S. C. Parhi (with business representative handling billing & ITR archives)
- **Location:** Shanti Galli-2, Sanjay Nagar, Kandivali (W), Mumbai – 400067, Maharashtra, India
- **Domain:** Commercial & Industrial HVAC Servicing, Maintenance, Installation, and Compressor Overhaul

## 3. Installation

### Prerequisites
- Python 3.10+ (developed and tested on Python 3.13.7)
- Git

### Setup Steps
```bash
git clone <your-public-github-repo-url>
cd FixTrack
python3 -m venv .venv
source .venv/bin/activate
pip install -r requirements.txt