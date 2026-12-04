# Research – FixTrack

## 1. Problem Description (5 Lines)

Sarita Engineering Works is a Mumbai-based B2B HVAC maintenance and industrial repair contractor competing against 7–8 empanelled contractors for corporate contracts.
Because they run only 1–3 sites at a time with trusted technicians, they do not need job-status tracking, but all historical billing lives across handwritten, typewritten, and printed paper/PDF invoices compiled for ITR filing.
Auditing 28 real FY 2025–26 bills revealed ₹1,350 in direct underbilling on a single multi-line invoice, subtotal and GST calculation mismatches, missing quantity units, and supplier purchase bills mixed with client sales invoices.
Meanwhile, preparing competitive quotations requires manually combining six cost buckets (raw materials, machine charges, labour, supervision, travel, and outstation lodging) with a 20–30% margin and checking past client rates from paper archives.
FixTrack solves this by auditing CSV-digitized invoices without deleting errors, separating sales/purchases/cancellations, surfacing historical unit rates, and standardizing their 6-bucket bidding calculator.

---

## 2. Existing Solutions Evaluated

### Solution 1: Zoho FSM (Field Service Management)

- **What it does:** Full-scale field-service platform covering work-order dispatch, technician GPS scheduling, mobile job-status updates, customer portals, and invoicing.
- **Why it does not suit Sarita Engineering Works:**
  - **Built for the wrong bottleneck:** Zoho FSM centers on dispatching and tracking large mobile technician teams, whereas Sarita Engineering Works manages 1–3 sites verbally with long-time staff and explicitly stated they have no need for job tracking.
  - **Workflow & cost overhead:** Adopting a SaaS dispatch suite requires recurring per-user subscriptions and replacing how corporate clients receive traditional Tax Invoices, rather than auditing existing billing data and speeding up 6-bucket competitive bids.

### Solution 2: Jobber (Field Service Management Software)

- **What it does:** Commercial service-business suite designed for HVAC, plumbing, and electrical contractors to manage CRM leads, recurring visits, online booking, and client follow-ups.
- **Why it does not suit Sarita Engineering Works:**
  - **Mismatch with B2B tender model:** Jobber optimizes for high-volume residential lead conversion and automated customer reminders, whereas Sarita Engineering Works works exclusively with repeat institutional clients (hospitals, factories, hotels) through competitive quotation bidding.
  - **No post-hoc paper invoice audit:** It assumes all billing originates inside Jobber and cannot audit historical handwritten/typewritten ITR bill batches for line-item math or Indian 9% CGST + 9% SGST discrepancies.

---

## 3. Sources Read (With 3-Line Notes Each)

### Source 1: Zoho FSM – Field Service Management Features & Invoicing

- **URL:** https://www.zoho.com/fsm/features.html
- **Notes:**
  1. Zoho FSM organizes operations around service requests, automated technician dispatch, and time-tracked work orders for field teams.
  2. Its invoicing module generates bills directly from completed work orders and tracks payment statuses inside a cloud CRM.
  3. Reviewing this feature set confirmed that full FSM tools add heavy dispatch complexity that small B2B contractors running 1–3 sites do not use.

### Source 2: Jobber – Field Service Management Software Overview

- **URL:** https://www.getjobber.com/features/field-service-management-software/
- **Notes:**
  1. Jobber targets residential and light-commercial trades (HVAC, electrical, plumbing) with online booking, quoting, routing, and client messaging.
  2. Its pricing and workflow assume the business wants to digitize end-to-end customer acquisition and technician scheduling from day one.
  3. Comparing Jobber against Sarita Engineering Works' tender-based corporate workflow highlighted the gap for a lightweight, zero-subscription CSV audit and bidding tool.

---

## 4. Comparison Summary

| Capability                       | Manual Paper/PDF Bills | Zoho FSM / Jobber | FixTrack (Built MVP) |
| -------------------------------- | ---------------------- | ----------------- | -------------------- |
| Audits existing ITR bill math    | Manual / error-prone   | No                | Yes (automated)      |
| Indian 9% CGST + 9% SGST check   | Manual                 | Configurable      | Built-in             |
| Separates sales vs. purchases    | Mixed in ITR folder    | Separate modules  | Automated            |
| Historical unit-rate lookup      | Flip through paper     | Inside CRM        | Instant rate card    |
| 6-bucket + 20–30% bid calculator | Mental / rough sheet   | Generic templates | Custom-built         |
| Setup & subscription cost        | Zero                   | Monthly SaaS      | Zero (local Python)  |

---

## 5. Final Implemented Architecture

### Technology Stack

- **Python 3.13.7** — Core business logic and arithmetic validation.
- **Pandas 3.1.2** — CSV loading, mixed Indian date parsing, and bill-level aggregation.
- **Streamlit 1.68.0** — Dark-mode SaaS dashboard with interactive filters, CSV upload/export, and sparkline KPIs.
- **Plotly 7.2.0** — Stacked client revenue chart, financial bridge waterfall, and bid cost-share donut chart.
- **CSV (`data.csv`)** — Portable, transparent storage for 28 real bills (65 line items).

### 6. Repository Structure

```text
FixTrack/
├── .streamlit/config.toml   # Dark SaaS theme configuration
├── app.py                   # 4-page Streamlit dashboard
├── data.csv                 # 28 real bills / 65 anonymized line items
├── requirements.txt
├── README.md
├── research.md
├── fieldwork.md
├── reflection.md            # Personal reflection (written without AI)
├── src/
│   ├── __init__.py
│   ├── data_loader.py       # Schema check & mixed Indian date parser
│   ├── validation.py        # Line math, subtotal, GST & missing-unit auditor
│   ├── analytics.py         # Sales/purchase/cancelled KPIs & rate card
│   └── quotation.py         # 6-bucket + margin + 18% GST bidding calculator
├── photos/                  # Timestamped fieldwork photos
├── screenshots/             # Dashboard screenshots
└── ai-chats/                # AI conversation exports
```

### 7. Data Processing Workflow

```text
  Paper / PDF Tax Invoices & Supplier Bills (28 Bills)
                         |
                         v
              Anonymized CSV (data.csv)
                         |
                         v
         src/data_loader.py (Schema & Date Parser)
                         |
                         v
       src/validation.py (Row & Bill Math Auditor)
                 |                      |
                 v                      v
        All 65 Rows Preserved    7 Audit Flags Surfaced
                 |                      |
        +--------+--------+             v
        v                 v      Data Audit Tab
  src/analytics.py  src/quotation.py
  (KPIs, Bridge,    (6-Bucket + Margin
   Rate Card)        + 18% GST Bid)
        |                 |
        +--------+--------+
                 v
       Streamlit Dark Dashboard (app.py)
```
