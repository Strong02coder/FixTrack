import io
import pandas as pd
import plotly.express as px
import streamlit as st

from src.analytics import (
  calculate_metrics,
  get_client_revenue,
  get_monthly_sales_trend,
  get_rate_reference,
  get_service_revenue
)
from src.data_loader import load_repair_data
from src.quotation import calculate_quotation
from src.validation import validate_repair_data


st.set_page_config(
  page_title="FixTrack — Sarita Engineering Works",
  page_icon="🔧",
  layout="wide"
)


def format_inr(amount):
  return f"₹{amount:,.2f}"


st.title("🔧 FixTrack — HVAC Billing Audit & Quotation System")
st.caption(
  "Built from real 2025–26 invoice records for Sarita Engineering Works "
  "(Kandivali West, Mumbai)"
)

with st.sidebar:
  st.header("Data Source")
  uploaded_file = st.file_uploader(
    "Upload a CSV to test (optional)",
    type=["csv"],
    help="Leave empty to use the verified local data.csv"
  )
  st.divider()
  st.markdown(
    "**Audit Scope**\n"
    "- Separates `sales`, `purchase`, and `cancelled` bills\n"
    "- Preserves all rows without silently deleting errors\n"
    "- Flags line math, subtotal, and 9% CGST/SGST mismatches"
  )

try:
  if uploaded_file is not None:
    temp_path = io.StringIO(uploaded_file.getvalue().decode("utf-8"))
    raw_df = pd.read_csv(temp_path, dtype={"bill_no": str, "bill_date": str})
    raw_df.columns = (
      raw_df.columns.str.strip().str.lower().str.replace(" ", "_")
    )
    from src.data_loader import EXPECTED_COLUMNS, NUMERIC_COLUMNS
    missing = [c for c in EXPECTED_COLUMNS if c not in raw_df.columns]
    if missing:
      st.error(f"Uploaded CSV is missing required columns: {', '.join(missing)}")
      st.stop()
    for col in NUMERIC_COLUMNS:
      raw_df[col] = pd.to_numeric(raw_df[col], errors="coerce")
    raw_df["parsed_date"] = pd.to_datetime(
      raw_df["bill_date"], dayfirst=True, format="mixed", errors="coerce"
    )
    df = raw_df
    st.sidebar.success(f"Loaded uploaded file ({len(df)} rows)")
  else:
    df = load_repair_data("data.csv")
    st.sidebar.info(f"Using local data.csv ({len(df)} rows)")
except Exception as exc:
  st.error(f"Failed to load invoice data: {exc}")
  st.stop()

metrics = calculate_metrics(df)
issues = validate_repair_data(df)
issues_df = pd.DataFrame(issues)

tab_overview, tab_explorer, tab_audit, tab_quote = st.tabs([
  "📊 Business Overview",
  "🧾 Bills & Rate Explorer",
  "⚠️ Data Quality Audit",
  "🧮 Bidding & Quotation Calculator"
])

with tab_overview:
  col1, col2, col3, col4, col5 = st.columns(5)
  col1.metric(
    "Active Sales (Incl. GST)",
    format_inr(metrics["total_sales_grand"]),
    f"{metrics['active_sales_bills']} bills"
  )
  col2.metric(
    "Taxable Revenue",
    format_inr(metrics["total_sales_subtotal"]),
    f"Avg {format_inr(metrics['average_bill_value'])}/bill"
  )
  col3.metric(
    "GST Collected (18%)",
    format_inr(metrics["total_gst_collected"]),
    "9% CGST + 9% SGST"
  )
  col4.metric(
    "Supplier Purchases",
    format_inr(metrics["total_purchase_spend"]),
    f"{metrics['purchase_bills']} bills"
  )
  col5.metric(
    "Audit Flags",
    len(issues),
    f"{metrics['cancelled_bills']} cancelled ({format_inr(metrics['cancelled_value'])})",
    delta_color="inverse"
  )

  st.divider()

  chart_left, chart_right = st.columns(2)

  client_df = get_client_revenue(df)
  with chart_left:
    st.subheader("Revenue by Client (Active Sales)")
    if not client_df.empty:
      fig_client = px.bar(
        client_df,
        x="Client",
        y="Grand_Total",
        text_auto=",.0f",
        color="Client",
        labels={"Grand_Total": "Grand Total (₹)"}
      )
      fig_client.update_layout(showlegend=False, height=380)
      st.plotly_chart(fig_client, use_container_width=True)
    else:
      st.info("No active sales records available.")

  service_df = get_service_revenue(df)
  with chart_right:
    st.subheader("Taxable Revenue by Service Category")
    if not service_df.empty:
      fig_service = px.bar(
        service_df,
        x="Taxable_Amount",
        y="Service Category",
        orientation="h",
        text_auto=",.0f",
        color="Service Category",
        labels={"Taxable_Amount": "Taxable Amount (₹)"}
      )
      fig_service.update_layout(
        showlegend=False,
        height=380,
        yaxis={"categoryorder": "total ascending"}
      )
      st.plotly_chart(fig_service, use_container_width=True)
    else:
      st.info("No active service categories available.")

  monthly_df = get_monthly_sales_trend(df)
  st.subheader("Monthly Billing Trend (Active Sales)")
  if not monthly_df.empty:
    fig_month = px.line(
      monthly_df,
      x="Month",
      y="Grand_Total",
      markers=True,
      text="Bills",
      labels={"Grand_Total": "Grand Total (₹)", "Month": "Billing Month"}
    )
    fig_month.update_traces(textposition="top center")
    fig_month.update_layout(height=340)
    st.plotly_chart(fig_month, use_container_width=True)

with tab_explorer:
  st.subheader("Filter Historical Invoice Line Items")

  f1, f2, f3, f4 = st.columns(4)
  record_types = ["All"] + sorted(df["record_type"].dropna().unique().tolist())
  selected_type = f1.selectbox("Record Type", record_types)

  statuses = ["All"] + sorted(df["status"].dropna().unique().tolist())
  selected_status = f2.selectbox("Status", statuses)

  parties = ["All"] + sorted(df["party_name"].dropna().unique().tolist())
  selected_party = f3.selectbox("Client / Supplier", parties)

  categories = ["All"] + sorted(df["service_category"].dropna().unique().tolist())
  selected_cat = f4.selectbox("Service Category", categories)

  search_text = st.text_input(
    "Search work description or bill number",
    placeholder="e.g. York, Compressor, 24-2025-26, Valve..."
  )

  filtered = df.copy()
  if selected_type != "All":
    filtered = filtered[filtered["record_type"] == selected_type]
  if selected_status != "All":
    filtered = filtered[filtered["status"] == selected_status]
  if selected_party != "All":
    filtered = filtered[filtered["party_name"] == selected_party]
  if selected_cat != "All":
    filtered = filtered[filtered["service_category"] == selected_cat]
  if search_text.strip():
    query = search_text.strip().lower()
    filtered = filtered[
      filtered["description"].astype(str).str.lower().str.contains(query)
      | filtered["bill_no"].astype(str).str.lower().str.contains(query)
    ]

  st.write(f"Showing **{len(filtered)}** line items across **{filtered['bill_no'].nunique()}** bills")
  display_cols = [
    "bill_no", "bill_date", "record_type", "party_name", "sr_no",
    "service_category", "description", "quantity", "unit", "rate",
    "line_amount", "grand_total", "status", "invoice_format"
  ]
  st.dataframe(filtered[display_cols], use_container_width=True, hide_index=True)

  st.divider()
  st.subheader("Historical Rate Reference Card (For Quoting)")
  st.caption("Past unit rates charged across active sales bills to help price new bids consistently.")
  rate_ref = get_rate_reference(df)
  st.dataframe(rate_ref, use_container_width=True, hide_index=True)

with tab_audit:
  st.subheader("Automated Invoice Data-Quality Audit")
  st.write(
    "All records are preserved intact. Below are genuine arithmetic, GST, and "
    "missing-field discrepancies detected in the billing records."
  )

  if issues_df.empty:
    st.success("No validation issues detected in this dataset!")
  else:
    err_count = int((issues_df["severity"] == "Error").sum())
    warn_count = int((issues_df["severity"] == "Warning").sum())

    a1, a2, a3 = st.columns(3)
    a1.metric("Total Flags", len(issues_df))
    a2.metric("Errors (Math / Tax)", err_count)
    a3.metric("Warnings (Missing Fields)", warn_count)

    st.dataframe(issues_df, use_container_width=True, hide_index=True)

    st.info(
      "**Real-world impact:** Bill `24-2025-26` (Item 14) underbilled ₹1,350 before GST "
      "(3 × ₹1,940 = ₹5,820 vs printed ₹4,470). Bill `23/2025/26` still shows the pre-revision "
      "Grand Total of ₹6,018 instead of ₹4,248 after item 2 was marked done previously."
    )

with tab_quote:
  st.subheader("Contractor Bidding & Quotation Calculator")
  st.caption(
    "Based on Sarita Engineering Works' real pre-bidding workflow: "
    "6 cost buckets + 20–30% profit margin + 18% GST."
  )

  q_left, q_right = st.columns([1.2, 1])

  with q_left:
    raw_material = st.number_input("Raw Material Cost (₹)", min_value=0.0, value=12000.0, step=500.0)
    machine = st.number_input("Machine Charges — Grinder / Drill / Welding (₹)", min_value=0.0, value=1500.0, step=250.0)
    labour = st.number_input("Labour Cost (Workers × Days) (₹)", min_value=0.0, value=8000.0, step=500.0)
    supervision = st.number_input("Supervision / Guidance Cost (₹)", min_value=0.0, value=2000.0, step=250.0)
    travel = st.number_input("Travel / Transport Cost (₹)", min_value=0.0, value=1000.0, step=200.0)
    lodging = st.number_input("Outstation Lodging & Food (₹)", min_value=0.0, value=0.0, step=500.0)
    margin = st.slider("Target Profit Margin (%)", min_value=0, max_value=50, value=25, step=1)
    gst_rate = st.selectbox("GST Rate (%)", [18.0, 12.0, 5.0, 0.0], index=0)

  quote = calculate_quotation(
    raw_material_cost=raw_material,
    machine_charges=machine,
    labour_cost=labour,
    supervision_cost=supervision,
    travel_cost=travel,
    lodging_food_cost=lodging,
    margin_percent=float(margin),
    gst_percent=float(gst_rate)
  )

  with q_right:
    st.markdown("### Quotation Summary")
    st.metric("Final Quoted Grand Total", format_inr(quote["grand_total"]))
    summary_df = pd.DataFrame([
      {"Component": "Base Direct Cost (6 Buckets)", "Amount (₹)": quote["base_cost"]},
      {"Component": f"Profit Margin ({margin}%)", "Amount (₹)": quote["margin_amount"]},
      {"Component": "Taxable Bid Subtotal", "Amount (₹)": quote["taxable_subtotal"]},
      {"Component": f"CGST ({gst_rate / 2:.1f}%)", "Amount (₹)": quote["cgst"]},
      {"Component": f"SGST ({gst_rate / 2:.1f}%)", "Amount (₹)": quote["sgst"]},
      {"Component": "Grand Total (Incl. GST)", "Amount (₹)": quote["grand_total"]}
    ])
    st.dataframe(summary_df, use_container_width=True, hide_index=True)

    breakdown_df = pd.DataFrame([
      {"Bucket": "Raw Materials", "Cost": raw_material},
      {"Bucket": "Machine Charges", "Cost": machine},
      {"Bucket": "Labour", "Cost": labour},
      {"Bucket": "Supervision", "Cost": supervision},
      {"Bucket": "Travel", "Cost": travel},
      {"Bucket": "Lodging & Food", "Cost": lodging},
      {"Bucket": "Profit Margin", "Cost": quote["margin_amount"]}
    ])
    breakdown_df = breakdown_df[breakdown_df["Cost"] > 0]
    if not breakdown_df.empty:
      fig_quote = px.pie(
        breakdown_df,
        names="Bucket",
        values="Cost",
        hole=0.45,
        title="Bid Cost & Margin Share (Pre-GST)"
      )
      fig_quote.update_layout(height=300)
      st.plotly_chart(fig_quote, use_container_width=True)
