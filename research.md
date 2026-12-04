# Research – FixTrack

## 1. Project Overview

**Project Name:** FixTrack

**Category:** Repair Job Management & Business Analytics

**Target Business:** Sarita Engineering Works

**Industry:** Engineering, AC/HVAC Repair and Maintenance

**Technology Stack:**

- Python 3
- Streamlit
- Pandas
- Plotly
- CSV-based data storage
- Git and GitHub

### Project Description

FixTrack is a lightweight repair-job management and analytics application designed around the operational requirements identified during a conversation with Sarita Engineering Works.

The business handles engineering and maintenance activities, including AC/HVAC-related work. The initial discussion highlighted the use of offline documentation for quotations, bills and invoices, alongside contractual manpower coordination.

FixTrack aims to make repair-related records easier to organize, validate, explore and analyze through a simple dashboard.

The project will use the business's actual available records rather than fabricated sample data.

---

## 2. Problem Statement

Repair and maintenance businesses need to manage multiple operational records, including service jobs, customer information, quotations, costs and job completion details.

When these records are maintained across offline documents or separate files, retrieving information and understanding overall business activity can become less convenient.

Based on the initial discussion with Sarita Engineering Works, there is an opportunity to introduce a centralized system for organizing available repair and maintenance records.

### Problems and Opportunities Identified

1. **Fragmented documentation:** Quotations, bills and invoices are handled through offline processes.
2. **Record accessibility:** Historical information could benefit from a more organized and searchable structure.
3. **Job visibility:** A consolidated view of available repair and maintenance jobs could make operational monitoring easier.
4. **Cost visibility:** Structured cost information could help summarize repair-related expenses.
5. **Business insights:** Visual analytics could help identify job trends and understand operational activity.

These are initial problem areas and opportunities. Their precise impact and priority must be validated against the actual records and further business feedback.

---

## 3. Research on Existing Solutions

I examined existing approaches and software products to understand how repair and field-service operations can be managed.

### Solution 1: Manual Registers and Spreadsheets

**Description**

Traditional registers, spreadsheets and offline documents are commonly used to maintain business information.

They can contain:

- Customer and service information.
- Repair descriptions.
- Job dates and completion details.
- Quotation amounts.
- Bills and invoice references.
- Payment-related information.

**Advantages**

- Simple to understand.
- Minimal initial setup.
- No specialized software required.
- Flexible record formats.
- Suitable for small volumes of information.

**Limitations**

- Information may be distributed across multiple documents.
- Searching historical records can take additional effort.
- Data inconsistencies may go unnoticed.
- Business-wide summaries require manual calculations.
- There may not be a consolidated view of ongoing work.

**Relevance to FixTrack**

The existing offline documentation workflow discussed during fieldwork makes this approach relevant.

FixTrack will provide a centralized interface to import, validate, search and analyze available records without forcing the business to immediately replace its existing documentation process.

### Solution 2: Zoho FSM

**Product:** Zoho Field Service Management

**Website:** https://www.zoho.com/fsm/

**Description**

Zoho FSM is a field-service management platform designed to manage service operations.

Its functionality includes:

- Service request management.
- Work-order creation and tracking.
- Customer and service history management.
- Estimates and quotations.
- Appointment scheduling.
- Workforce assignment.
- Invoicing and payment management.
- Reports and analytics.

**Advantages**

- Comprehensive service-management workflow.
- Centralized customer and work-order information.
- Supports service appointments and workforce coordination.
- Includes quotation and invoicing capabilities.
- Provides reporting and operational insights.

**Limitations for the initial FixTrack use case**

- Its broad feature set may be more than what is necessary for a small, focused record-analysis MVP.
- Adopting a complete field-service platform requires configuration and workflow changes.
- FixTrack can focus specifically on analyzing the existing records without requiring migration of the entire business operation.

**Research sources:**

- https://www.zoho.com/fsm/features.html
- https://www.zoho.com/fsm/work-order-management.html
- https://www.zoho.com/fsm/features/efficient-operations/invoicing-payments.html

### Solution 3: Jobber

**Product:** Jobber Field Service Management

**Website:** https://www.getjobber.com/features/field-service-management-software/

**Description**

Jobber provides business-management tools for service businesses, including HVAC, electrical, plumbing and other field-service industries.

Its features include:

- Customer management.
- Service quotations.
- Scheduling.
- Invoicing and payments.
- Customer communication.
- Business performance insights.

**Advantages**

- Combines several service-business workflows.
- Provides quotation and scheduling functionality.
- Supports customer communication.
- Offers business management and reporting features.

**Limitations for the initial FixTrack use case**

- It is a broader commercial service-management platform.
- Its complete workflow is not necessary for the limited scope of this assignment.
- FixTrack focuses on a smaller problem: working with existing repair records and extracting useful operational insights.

**Research source:**
https://www.getjobber.com/features/field-service-management-software/

---

## 4. Comparison of Existing Solutions

| Capability           | Manual records      | Zoho FSM                   | Jobber                     | FixTrack MVP      |
| -------------------- | ------------------- | -------------------------- | -------------------------- | ----------------- |
| Record management    | Yes                 | Yes                        | Yes                        | Yes               |
| Job tracking         | Manual              | Yes                        | Yes                        | Yes               |
| Search and filtering | Limited             | Yes                        | Yes                        | Yes               |
| Data validation      | Manual              | Platform-based             | Platform-based             | Yes               |
| Cost summaries       | Manual              | Yes                        | Yes                        | Yes               |
| Visual analytics     | Limited             | Yes                        | Yes                        | Yes               |
| Quotations           | Offline             | Yes                        | Yes                        | Basic calculation |
| Workforce scheduling | Manual coordination | Yes                        | Yes                        | Not included      |
| CSV-based analysis   | Manual              | Depends on import workflow | Depends on import workflow | Core feature      |

_This comparison describes the researched product capabilities and the planned FixTrack MVP. It is not a claim that every listed feature has been tested in each product._

---

## 5. Proposed Solution: FixTrack

FixTrack will provide a simple dashboard for organizing and analyzing repair and maintenance records.

Instead of building a full enterprise resource planning or field-service management platform, the project will focus on a practical set of features that can be developed and demonstrated within the assignment timeline.

### Core Features

#### 1. CSV Data Import

- Upload actual repair records.
- Read CSV files using Pandas.
- Check whether required columns are available.
- Handle missing or inconsistent values.

#### 2. Data Validation

Identify:

- Duplicate job IDs.
- Missing mandatory information.
- Invalid job statuses.
- Negative or invalid cost values.
- Incorrect date formats.

Display validation results so that problematic records can be identified.

#### 3. Repair Dashboard

Display important business metrics such as:

- Total repair jobs.
- Pending jobs.
- Completed jobs.
- Jobs currently in progress.
- Total recorded repair costs.
- Average repair cost, where valid data is available.

#### 4. Job Explorer

Provide a searchable and filterable table of repair records.

Users should be able to:

- Search by job ID.
- Filter by status.
- Filter by service category.
- Explore individual repair records.
- Inspect available cost and date information.

#### 5. Quotation Calculator

Provide a basic quotation calculator using available pricing information.

The calculation can include:

- Labour charges.
- Material or spare-part costs.
- Additional charges, where applicable.
- Estimated total amount.

The calculator will be implemented only to the extent supported by actual business pricing information. It will not assume that historical invoice amounts represent standardized pricing.

#### 6. Business Analytics

Use Plotly to visualize:

- Jobs by status.
- Repair jobs by category.
- Repair activity over time.
- Cost distribution.
- Average repair cost.

Charts will be generated from the imported dataset rather than hardcoded values.

---

## 6. Technical Architecture

### Technology Selection

| Technology | Purpose             | Reason for selection                  |
| ---------- | ------------------- | ------------------------------------- |
| Python     | Application logic   | Simple data-processing capabilities   |
| Streamlit  | User interface      | Fast dashboard development            |
| Pandas     | Data processing     | CSV reading, filtering and validation |
| Plotly     | Visualizations      | Interactive charts                    |
| CSV        | Initial data source | Compatible with existing records      |
| Git        | Version control     | Track development changes             |
| GitHub     | Project hosting     | Public repository and submission      |

### Application Workflow

```text
       Actual Business Records
                 |
                 v
              CSV File
                 |
                 v
          Pandas Data Loader
                 |
                 v
          Data Validation
                 |
          +------+------+
          |             |
          v             v
     Valid Records   Invalid Records
          |             |
          v             v
    Job Management   Error Report
          |
     +----+-----+
     |          |
     v          v
  Dashboard  Job Explorer
     |
     v
  Analytics
     |
     v
  Business Insights
```

### Proposed Project Structure

```text
fixtrack/
│
├── app.py
├── requirements.txt
├── README.md
├── research.md
├── fieldwork.md
├── reflection.md
│
├── src/
│   ├── data_loader.py
│   ├── validation.py
│   ├── analytics.py
│   └── quotation.py
│
├── data/
│   └── data.csv
│
├── photos/
├── ai-chats/
└── screenshots/
```

---

## 7. Data Collection and Processing Strategy

The application will use records obtained from the repair business.

### Data Collection

The dataset should contain at least 20 genuine business records, as required by the assignment.

Before importing the records:

- Remove or anonymize personal customer information.
- Avoid publishing confidential commercial details.
- Preserve the original meaning of the available information.
- Do not invent missing values.
- Record any transformations made during cleaning.

### Proposed Data Fields

The following fields will be used only if they exist in, or can be accurately derived from, the available records.

| Field            | Description                                 |
| ---------------- | ------------------------------------------- |
| job_id           | Unique repair job identifier                |
| date             | Job or service date                         |
| service_type     | Type of repair or maintenance               |
| description      | Repair work description                     |
| status           | Job completion status, if recorded          |
| labour_cost      | Labour-related amount, if available         |
| material_cost    | Material or spare-part amount, if available |
| total_cost       | Recorded or accurately calculated total     |
| quotation_amount | Quoted amount, if available                 |

The final schema will be based on the actual dataset rather than forcing the business's records into predetermined fields.

---

## 8. Expected Outcomes

The expected outcomes of FixTrack are:

1. A centralized interface for exploring available repair records.
2. Faster identification of incomplete or inconsistent data.
3. Better visibility into pending and completed jobs where status information exists.
4. Easier calculation of repair-related cost summaries.
5. Interactive visualizations of business activity.
6. A simple, low-overhead application that can be demonstrated without setting up a database server.

The project's effectiveness will be evaluated through functional testing and feedback from the business representative, rather than assuming improvements have already been achieved.

---

## 9. Project Scope and Limitations

### Included in the MVP

- CSV import.
- Data cleaning and validation.
- Repair-job dashboard.
- Search and filtering.
- Cost summaries.
- Basic quotation calculation.
- Interactive analytics.

### Not Included in the Initial MVP

- User authentication.
- Multi-user access.
- Cloud database.
- Automated WhatsApp communication.
- AI-powered repair recommendations.
- Predictive maintenance.
- Manpower scheduling.
- Automated invoice generation.

These features may be considered in future versions if the business identifies a need for them.

---

## 10. Research References

### Business and Industry Research

1. Zoho FSM – Field Service Management Features  
   https://www.zoho.com/fsm/features.html

2. Zoho FSM – Work Order Management  
   https://www.zoho.com/fsm/work-order-management.html

3. Jobber – Field Service Management  
   https://www.getjobber.com/features/field-service-management-software/

### Technical Research

4. Streamlit Documentation  
   https://docs.streamlit.io/

5. Pandas Documentation  
   https://pandas.pydata.org/docs/

6. Plotly Python Documentation  
   https://plotly.com/python/

7. Python Documentation  
   https://docs.python.org/3/

---

## 11. Conclusion

The research indicates that repair and field-service businesses can benefit from structured job management, accessible records and operational analytics.

Existing products such as Zoho FSM and Jobber offer comprehensive service-management capabilities. However, FixTrack takes a narrower approach for this assignment.

It focuses on making existing repair records more accessible, validating their quality and generating useful business summaries through a lightweight Python application.

The final implementation will be driven by the actual records collected from Sarita Engineering Works and the requirements validated through fieldwork.

**Project:** FixTrack  
**Research focus:** Repair Job Management & Analytics  
**Implementation:** Python + Streamlit + Pandas + Plotly
