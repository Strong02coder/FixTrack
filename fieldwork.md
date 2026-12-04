# Fieldwork – FixTrack

## 1. Business Information

| Detail           | Information                                                                  |
| ---------------- | ---------------------------------------------------------------------------- |
| Business         | Sarita Engineering Works                                                     |
| Location         | Shanti Galli-2, Sanjay Nagar, Kandivali (W), Mumbai – 400067                 |
| Owner / Lead     | S. C. Parhi (Proprietor)                                                     |
| Business Domain  | Commercial & Industrial HVAC Servicing, Maintenance, Installation & Overhaul |
| Participant      | Business Representative (Proprietor's son, handles billing/ITR PDFs)         |
| Interaction Date | 4 December 2026                                                              |
| Research Method  | Direct discovery interview + inspection of 28 real FY 2025–26 invoices       |

## 2. Purpose of the Fieldwork

The initial hypothesis for FixTrack was that a local repair business struggles to track pending jobs, delayed repairs, and worker progress. The goal of this fieldwork was to validate whether that problem actually exists at Sarita Engineering Works, observe how they manage contracts and records, and collect at least 20 genuine historical records before finalizing the software design.

## 3. Operational Workflow Discovered

1. **Competitive B2B Bidding:** All work comes from long-term corporate clients (such as Bombay Hospital Trust, CEAT Ltd, Satyam Collection, and Deluxe Caterers). When a maintenance or repair need arises, the client invites quotations from 7–8 empanelled contractors and awards the contract to the best bid.
2. **Low Concurrent Site Volume:** The business runs only 1–2 active sites at a time (maximum 3). If 4–5 jobs come in, they finish the first 3 before starting the remaining 2.
3. **Verbal Supervision, Zero Logbooks:** Because the workforce consists of trusted, long-time technicians and site volume is low, the proprietor physically supervises one site and coordinates any second site over phone calls. They do not maintain daily job-status registers or completion-percentage logs.
4. **Experience-Based Estimation & 6-Bucket Costing:** Job duration is estimated mentally from industry experience. Bid pricing is pre-calculated across 6 direct cost buckets—raw materials, machine charges (grinder, drill, welding), per-day labour, supervision/guidance, travel, and outstation food/lodging—plus a **20–30% profit margin** and **18% GST (9% CGST + 9% SGST)**.
5. **Paper/PDF Billing Archive:** Historical records exist strictly as Tax Invoices and supplier purchase bills (handwritten, typewritten, and computer-printed) compiled for annual Income Tax Return (ITR) filing.

## 4. Three Direct Statements from the Interview

1. **On winning contracts through quotations:**

   > _"Saat-aath contractor hain unke paas, jo sab log apna-apna quotation denge wahan pe. Phir jiska bhi sabse better quotation rahega, samne wala company usko choose karega."_  
   > _(Translation: "They have seven or eight contractors who all submit their own quotations. Whichever quotation is best, the client company selects that contractor.")_

2. **On why they do not use job-tracking registers:**

   > _"Book-book pe bhi likhne ki requirement nahi padti bhai... at a time ek ya phir do site mein kaam chalta hai hamara. Maximum teen jagah pe at a time kaam chalega."_  
   > _(Translation: "We don't even need to write things down in a register... we only run work at one or two sites at a time, maximum three.")_

3. **On how quotations and profit margins are calculated:**
   > _"Pehla raw material kya lag raha hai, machine ke charges, labour ka per day kharcha, papa ka guidance, traveling, bahar state mein rehne-khane ka cost... uske upar 20-30% ka margin rakh ke phir hum log kaam uthate hain."_  
   > _(Translation: "First we calculate raw materials, machine charges, daily labour wages, father's supervision, travel, and outstation lodging/food... then we add a 20–30% margin on top before taking up the job.")_

## 5. One Surprising Observation (What Changed My Original Plan)

My original plan was to build a **repair job-status tracker** with `pending`, `in progress`, and `completed` statuses and `completion_hours`. Fieldwork completely invalidated that assumption: the business explicitly does **not** need a job-status tracker because they manage at most 3 sites with trusted staff.

What actually surprised me during invoice inspection was **silent revenue leakage and billing inconsistency hidden inside their manual paper/PDF bills**:

- **₹1,350 Direct Underbilling:** On Bill `24-2025-26` (Deluxe Caterers, ₹2.75L project), Item 14 billed `3 Nos × ₹1,940` as `₹4,470` instead of `₹5,820`.
- **Unadjusted Totals & Subtotal Typos:** Bill `16/2025-26` printed a subtotal of `₹4,950` for line items summing to `₹4,900`, and amended Bill `23/2025/26` updated the subtotal to `₹3,600` after marking off an already-completed item without recalculating the printed Grand Total (`₹6,018` vs `₹4,248`).
- **Mixed Document Types in ITR Folders:** Two supplier purchase bills (`25/19763` and `21438`) and two cancelled invoices (`06/2025-26` and `09/2025-26`) were stored alongside active sales invoices, risking overstated revenue if summed blindly.
- **Inconsistent Manual Formats:** Bills spanned handwritten, typewritten, and printed templates with mixed date formats (`01-05-2025`, `02.07.2025`, `12/11/25`), missing units (Bill `12/2025/26`), and fluctuating session rates (`₹1,500` vs `₹2,750` for the same York A/C plant).

This forced a complete pivot: FixTrack became an **HVAC Billing Audit, Historical Rate Reference, and 6-Bucket Quotation Calculator** built directly on their real invoice structure.

## 6. Data Collection Methodology

- **Source:** 28 unique genuine FY 2025–26 Tax Invoices and supplier purchase bills photographed/exported from the business's ITR archive (covering May 2025 to December 2025).
- **Granularity:** Extracted at line-item level into `data.csv`, yielding **65 authentic rows** across **28 bills** (24 active sales invoices, 2 cancelled invoices, and 2 supplier purchase bills).
- **Data Integrity:** All original dates, bill numbers, printed amounts, and missing units were preserved verbatim so `src/validation.py` audits real discrepancies rather than cleaned-up data. No missing values were fabricated.
- **Privacy & Anonymization:** All GSTINs, phone numbers, email addresses, and bank account details visible on the paper invoices were excluded from `data.csv` before committing to the public repository.

## 7. Fieldwork Evidence

- **Evidence 1 – Fieldwork & Document Review:** `photos/observation-1.jpg` (Timestamped photo of physical billing records/workspace with permission; sensitive contact/GST details redacted).
- **Evidence 2 – Invoice Archive Sample:** `photos/observation-2.jpg` (Timestamped photo of Sarita Engineering Works invoice documentation).
- **Transcript Reference:** Audio interview notes stored in `ai-chats/` and reflected in `data.csv`.

## 8. Outcome of Fieldwork

Fieldwork prevented building an unused job-status tracker and anchored FixTrack to three verified needs of Sarita Engineering Works:

1. Catching manual arithmetic and 9% CGST/SGST errors before invoices are submitted to corporate clients.
2. Separating active sales, cancelled bills, and supplier purchases while providing a searchable historical rate card.
3. Speeding up competitive bidding with a structured 6-bucket + 20–30% margin + 18% GST quotation calculator.
