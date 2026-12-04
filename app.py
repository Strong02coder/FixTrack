import io
import pandas as pd
import plotly.express as px
import plotly.graph_objects as go
import streamlit as st

from src.analytics import (
  calculate_metrics,
  get_client_revenue,
  get_monthly_sales_trend,
  get_rate_reference,
  get_service_revenue
)
from src.data_loader import EXPECTED_COLUMNS, NUMERIC_COLUMNS, load_repair_data
from src.quotation import calculate_quotation
from src.validation import validate_repair_data


st.set_page_config(
  page_title="FixTrack — Sarita Engineering Works",
  page_icon="��",
  layout="wide",
  initial_sidebar_state="collapsed"
)

st.markdown(
  """
  <style>
    header[data-testid="stHeader"] {
      background: transparent;
      height: 2.5rem;
    }
    .block-container {
      padding-top: 3.2rem;
      padding-bottom: 2rem;
      max-width: 1400px;
    }
    h3 {
      margin-top: 0 !important;
      padding-top: 0 !important;
    }
    [data-testid="stMetric"] {
      background-color: #131722;
      border: 1px solid #232838;
      border-radius: 12px;
      padding: 14px 16px;
    }
    [data-testid="stVerticalBlockBorderWrapper"] {
      background-color: #131722;
      border: 1px solid #232838 !important;
      border-radius: 12px !important;
    }
    .subtle-caption {
      color: #8b949e;
      font-size: 0.88rem;
      margin-top: -10px;
      margin-bottom: 12px;
    }
    .live-pill {
      display: inline-block;
      background-color: rgba(16, 185, 129, 0.14);
      color: #34d399;
      border: 1px solid rgba(16, 185, 129, 0.35);
      border-radius: 999px;
      padding: 3px 10px;
      font-size: 0.78rem;
      font-weight: 600;
    }
  </style>
  """,
  unsafe_allow_html=True
)


def format_inr(amount):
  if abs(amount) >= 100000:
    return f"₹{amount / 100000:.2f}L"
  if abs(amount) >= 1000:
    return f"₹{amount / 1000:.1f}K"
  return f"₹{amount:,.0f}"


def format_inr_exact(amount):
  return f"₹{amount:,.2f}"


def load_uploaded_csv(uploaded_file):
  buffer = io.StringIO(uploaded_file.getvalue().decode("utf-8"))
  raw_df = pd.read_csv(buffer, dtype={"bill_no": str, "bill_date": str})
  raw_df.columns = (
    raw_df.columns.str.strip().str.lower().str.replace(" ", "_")
  )
  missing = [c for c in EXPECTED_COLUMNS if c not in raw_df.columns]
  if missing:
    raise ValueError(f"Missing required columns: {', '.join(missing)}")
  for col in NUMERIC_COLUMNS:
    raw_df[col] = pd.to_numeric(raw_df[col], errors="coerce")
  raw_df["parsed_date"] = pd.to_datetime(
    raw_df["bill_date"], dayfirst=True, format="mixed", errors="coerce"
  )
  return raw_df


# --- Top Navigation Bar ---
nav_left, nav_mid, nav_right = st.columns([1.4, 3.2, 1.4], vertical_alignment="center")

with nav_left:
  st.markdown("### 🔧 FixTrack")

with nav_mid:
  page = st.segmented_control(
    "Navigation",
    options=["Overview", "Bills & Rates", "Data Audit", "Quotation"],
    default="Overview",
    label_visibility="collapsed"
  )
  if page is None:
    page = "Overview"

with nav_right:
  r1, r2 = st.columns(2)
  with r1:
    with st.popover("Upload CSV", use_container_width=True):
      uploaded_file = st.file_uploader(
        "Test another invoice CSV",
        type=["csv"],
        help="Leave empty to use verified local data.csv"
      )
  with r2:
    st.markdown(
      "<div style='text-align:right; padding-top:6px;'>"
      "<span class='live-pill'>● Live · FY 25-26</span></div>",
      unsafe_allow_html=True
    )

st.divider()

# --- Load Data ---
try:
  if uploaded_file is not None:
    df = load_uploaded_csv(uploaded_file)
    data_source_label = f"Uploaded CSV ({len(df)} rows)"
  else:
    df = load_repair_data("data.csv")
    data_source_label = f"data.csv · {df['bill_no'].nunique()} bills"
except Exception as exc:
  st.error(f"Failed to load data: {exc}")
  st.stop()

all_issues = validate_repair_data(df)
all_issues_df = pd.DataFrame(all_issues)

# =====================================================================
# PAGE 1: OVERVIEW
# =====================================================================
if page == "Overview":
  h_left, h_right = st.columns([4, 1], vertical_alignment="center")
  with h_left:
    st.markdown("## ✨ Overview")
    st.markdown(
      f"<div class='subtle-caption'>Sarita Engineering Works · {data_source_label} · "
      "All active HVAC & industrial contracts</div>",
      unsafe_allow_html=True
    )
  with h_right:
    csv_bytes = df.to_csv(index=False).encode("utf-8")
    st.download_button(
      "⬇ Export CSV",
      data=csv_bytes,
      file_name="fixtrack_invoices_export.csv",
      mime="text/csv",
      use_container_width=True
    )

  # --- Control Strip ---
  c1, c2, c3, c4 = st.columns([2.2, 1.2, 1.6, 1.5], vertical_alignment="center")
  with c1:
    period = st.segmented_control(
      "Period",
      options=["All", "May–Jul", "Aug–Oct", "Nov–Dec"],
      default="All",
      label_visibility="collapsed"
    )
  with c2:
    with st.popover("🎛 Filters", use_container_width=True):
      all_clients = sorted(df[df["record_type"] == "sales"]["party_name"].dropna().unique().tolist())
      selected_clients = st.multiselect("Clients", all_clients, default=all_clients)
      all_cats = sorted(df["service_category"].dropna().unique().tolist())
      selected_cats = st.multiselect("Service Categories", all_cats, default=all_cats)
  with c3:
    show_audit_notes = st.toggle("Show Audit Highlights", value=True)
  with c4:
    st.caption(f"Audit status: **{len(all_issues)} flags** detected")

  # Apply filters
  filtered_df = df.copy()
  if period == "May–Jul":
    filtered_df = filtered_df[filtered_df["parsed_date"].dt.month.isin([5, 6, 7])]
  elif period == "Aug–Oct":
    filtered_df = filtered_df[filtered_df["parsed_date"].dt.month.isin([8, 9, 10])]
  elif period == "Nov–Dec":
    filtered_df = filtered_df[filtered_df["parsed_date"].dt.month.isin([11, 12])]

  if selected_clients:
    filtered_df = filtered_df[
      (filtered_df["record_type"] == "purchase")
      | (filtered_df["party_name"].isin(selected_clients))
    ]
  if selected_cats:
    filtered_df = filtered_df[filtered_df["service_category"].isin(selected_cats)]

  metrics = calculate_metrics(filtered_df)
  filtered_issues = validate_repair_data(filtered_df)
  monthly_df = get_monthly_sales_trend(filtered_df)

  # Prepare sparkline series
  sales_bills = filtered_df.drop_duplicates(subset=["bill_no"])
  active_sales_bills = sales_bills[
    (sales_bills["record_type"] == "sales") & (sales_bills["status"] == "active")
  ].sort_values("parsed_date")

  cum_sales_spark = active_sales_bills["grand_total"].cumsum().tolist() or [0]
  bill_val_spark = active_sales_bills["grand_total"].tolist() or [0]
  gst_spark = (active_sales_bills["cgst"] + active_sales_bills["sgst"]).tolist() or [0]
  monthly_bills_spark = monthly_df["Bills"].tolist() or [0]

  # --- 4 Sparkline KPI Cards ---
  st.markdown("#### Revenue & Audit Pulse")
  k1, k2, k3, k4 = st.columns(4)
  k1.metric(
    "Active Sales (Incl. GST)",
    format_inr(metrics["total_sales_grand"]),
    delta=f"{metrics['active_sales_bills']} active bills",
    chart_data=cum_sales_spark,
    chart_type="area"
  )
  k2.metric(
    "Taxable Revenue",
    format_inr(metrics["total_sales_subtotal"]),
    delta=f"Avg {format_inr(metrics['average_bill_value'])} / bill",
    chart_data=bill_val_spark,
    chart_type="bar"
  )
  k3.metric(
    "GST Collected (18%)",
    format_inr(metrics["total_gst_collected"]),
    delta="9% CGST + 9% SGST",
    chart_data=gst_spark,
    chart_type="line"
  )
  k4.metric(
    "Audit Flags & Cancelled",
    f"{len(filtered_issues)} flags",
    delta=f"-{format_inr(metrics['cancelled_value'])} cancelled",
    delta_color="inverse",
    chart_data=monthly_bills_spark,
    chart_type="bar"
  )

  st.write("")

  # --- 2 Main Chart Cards ---
  chart_left, chart_right = st.columns([1.35, 1.0])

  with chart_left:
    with st.container(border=True):
      cl_head, cl_toggle = st.columns([3, 1], vertical_alignment="center")
      with cl_head:
        st.markdown("##### Revenue by Client & Month")
        st.markdown(
          "<div class='subtle-caption'>Active billed sales stacked by corporate client</div>",
          unsafe_allow_html=True
        )
      with cl_toggle:
        view_mode = st.segmented_control(
          "Mode",
          options=["₹", "%"],
          default="₹",
          label_visibility="collapsed"
        )

      active_lines = filtered_df[
        (filtered_df["record_type"] == "sales")
        & (filtered_df["status"] == "active")
        & (filtered_df["parsed_date"].notna())
      ].drop_duplicates(subset=["bill_no"]).copy()

      if not active_lines.empty:
        active_lines["Month"] = active_lines["parsed_date"].dt.to_period("M").astype(str)
        pivot = (
          active_lines.groupby(["Month", "party_name"], as_index=False)["grand_total"]
          .sum()
          .sort_values("Month")
        )
        if view_mode == "%":
          month_totals = pivot.groupby("Month")["grand_total"].transform("sum")
          pivot["value"] = (pivot["grand_total"] / month_totals * 100).round(1)
          y_label = "Share (%)"
        else:
          pivot["value"] = pivot["grand_total"]
          y_label = "Grand Total (₹)"

        fig_area = px.area(
          pivot,
          x="Month",
          y="value",
          color="party_name",
          color_discrete_sequence=["#7c74ff", "#10b981", "#f97316", "#38bdf8", "#ec4899"],
          labels={"value": y_label, "party_name": "Client", "Month": ""}
        )
        fig_area.update_layout(
          paper_bgcolor="rgba(0,0,0,0)",
          plot_bgcolor="rgba(0,0,0,0)",
          height=340,
          margin=dict(l=10, r=10, t=10, b=10),
          legend=dict(orientation="h", yanchor="bottom", y=1.02, xanchor="left", x=0, title=""),
          xaxis=dict(showgrid=False),
          yaxis=dict(gridcolor="#1f2536")
        )
        st.plotly_chart(fig_area, use_container_width=True)
      else:
        st.info("No active sales records match the current filter.")

  with chart_right:
    with st.container(border=True):
      st.markdown("##### Financial Bridge")
      st.markdown(
        "<div class='subtle-caption'>How taxable billing moves to net invoiced position</div>",
        unsafe_allow_html=True
      )

      taxable = metrics["total_sales_subtotal"]
      gst_amt = metrics["total_gst_collected"]
      cancelled = -metrics["cancelled_value"]
      purchases = -metrics["total_purchase_spend"]
      net_pos = taxable + gst_amt + cancelled + purchases

      fig_bridge = go.Figure(
        go.Waterfall(
          orientation="v",
          measure=["absolute", "relative", "relative", "relative", "total"],
          x=["Taxable", "+ GST", "Cancelled", "Purchases", "Net"],
          y=[taxable, gst_amt, cancelled, purchases, net_pos],
          text=[
            format_inr(taxable),
            f"+{format_inr(gst_amt)}",
            format_inr(cancelled),
            format_inr(purchases),
            format_inr(net_pos)
          ],
          textposition="outside",
          connector={"line": {"color": "#2b3245", "width": 1}},
          increasing={"marker": {"color": "#10b981"}},
          decreasing={"marker": {"color": "#f97316"}},
          totals={"marker": {"color": "#7c74ff"}}
        )
      )
      fig_bridge.update_layout(
        paper_bgcolor="rgba(0,0,0,0)",
        plot_bgcolor="rgba(0,0,0,0)",
        height=340,
        margin=dict(l=10, r=10, t=25, b=10),
        xaxis=dict(showgrid=False),
        yaxis=dict(gridcolor="#1f2536", title="")
      )
      st.plotly_chart(fig_bridge, use_container_width=True)

  if show_audit_notes and not all_issues_df.empty:
    st.info(
      "**Audit Highlight:** Automated validation caught a **₹1,350 pre-GST underbilling** on "
      "Bill `24-2025-26` (Deluxe Caterers, Item 14) and a printed Grand Total discrepancy on "
      "amended Bill `23/2025/26`. Switch to **Data Audit** to inspect all 7 flags."
    )

# =====================================================================
# PAGE 2: BILLS & RATES
# =====================================================================
elif page == "Bills & Rates":
  st.markdown("## 🧾 Bills & Historical Rate Explorer")
  st.markdown(
    "<div class='subtle-caption'>Search line items across 28 real bills and check past unit rates before bidding</div>",
    unsafe_allow_html=True
  )

  with st.container(border=True):
    f1, f2, f3, f4 = st.columns(4)
    rec_type = f1.selectbox("Record Type", ["All"] + sorted(df["record_type"].dropna().unique().tolist()))
    status_f = f2.selectbox("Status", ["All"] + sorted(df["status"].dropna().unique().tolist()))
    party_f = f3.selectbox("Client / Supplier", ["All"] + sorted(df["party_name"].dropna().unique().tolist()))
    cat_f = f4.selectbox("Service Category", ["All"] + sorted(df["service_category"].dropna().unique().tolist()))

    query = st.text_input(
      "Search work description or bill number",
      placeholder="e.g. York, Compressor, Valve, 24-2025-26..."
    )

    view_df = df.copy()
    if rec_type != "All":
      view_df = view_df[view_df["record_type"] == rec_type]
    if status_f != "All":
      view_df = view_df[view_df["status"] == status_f]
    if party_f != "All":
      view_df = view_df[view_df["party_name"] == party_f]
    if cat_f != "All":
      view_df = view_df[view_df["service_category"] == cat_f]
    if query.strip():
      q = query.strip().lower()
      view_df = view_df[
        view_df["description"].astype(str).str.lower().str.contains(q)
        | view_df["bill_no"].astype(str).str.lower().str.contains(q)
      ]

    st.caption(f"Showing **{len(view_df)}** line items across **{view_df['bill_no'].nunique()}** bills")
    cols = [
      "bill_no", "bill_date", "record_type", "party_name", "sr_no",
      "service_category", "description", "quantity", "unit", "rate",
      "line_amount", "grand_total", "status", "invoice_format"
    ]
    st.dataframe(view_df[cols], use_container_width=True, hide_index=True)

  st.write("")
  with st.container(border=True):
    st.markdown("##### Historical Rate Reference Card")
    st.markdown(
      "<div class='subtle-caption'>Min, average, and max billed rates by service category and unit</div>",
      unsafe_allow_html=True
    )
    st.dataframe(get_rate_reference(df), use_container_width=True, hide_index=True)

# =====================================================================
# PAGE 3: DATA AUDIT
# =====================================================================
elif page == "Data Audit":
  st.markdown("## ⚠️ Automated Data-Quality Audit")
  st.markdown(
    "<div class='subtle-caption'>All raw records are preserved intact — arithmetic, GST, and missing-field flags are surfaced below</div>",
    unsafe_allow_html=True
  )

  if all_issues_df.empty:
    st.success("No validation issues found in this dataset.")
  else:
    err_count = int((all_issues_df["severity"] == "Error").sum())
    warn_count = int((all_issues_df["severity"] == "Warning").sum())
    affected_bills = int(all_issues_df["bill_no"].nunique())

    a1, a2, a3 = st.columns(3)
    a1.metric("Total Audit Flags", len(all_issues_df), delta=f"{affected_bills} bills affected")
    a2.metric("Math & GST Errors", err_count, delta="Requires review", delta_color="inverse")
    a3.metric("Missing Field Warnings", warn_count, delta="Non-blocking")

    st.write("")
    with st.container(border=True):
      st.markdown("##### Flagged Discrepancies")
      st.dataframe(all_issues_df, use_container_width=True, hide_index=True)

# =====================================================================
# PAGE 4: QUOTATION CALCULATOR
# =====================================================================
elif page == "Quotation":
  st.markdown("## 🧮 Contractor Bidding & Quotation Calculator")
  st.markdown(
    "<div class='subtle-caption'>Models Sarita Engineering Works' exact 6-bucket pre-bid cost formula + 20–30% margin + 18% GST</div>",
    unsafe_allow_html=True
  )

  q_left, q_right = st.columns([1.15, 1.0])

  with q_left:
    with st.container(border=True):
      st.markdown("##### Cost Buckets & Margin")
      c_a, c_b = st.columns(2)
      raw_material = c_a.number_input("Raw Material Cost (₹)", min_value=0.0, value=12000.0, step=500.0)
      machine = c_b.number_input("Machine Charges (₹)", min_value=0.0, value=1500.0, step=250.0)
      labour = c_a.number_input("Labour Cost (₹)", min_value=0.0, value=8000.0, step=500.0)
      supervision = c_b.number_input("Supervision / Guidance (₹)", min_value=0.0, value=2000.0, step=250.0)
      travel = c_a.number_input("Travel / Transport (₹)", min_value=0.0, value=1000.0, step=200.0)
      lodging = c_b.number_input("Outstation Food & Lodging (₹)", min_value=0.0, value=0.0, step=500.0)

      margin = st.slider("Target Profit Margin (%)", min_value=0, max_value=50, value=25, step=1)
      gst_rate = st.segmented_control("GST Rate (%)", options=[0, 5, 12, 18], default=18)
      if gst_rate is None:
        gst_rate = 18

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
    with st.container(border=True):
      st.markdown("##### Bid Summary")
      st.metric(
        "Final Quoted Grand Total",
        format_inr_exact(quote["grand_total"]),
        delta=f"+{format_inr_exact(quote['margin_amount'])} profit ({margin}%)"
      )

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
        fig_donut = px.pie(
          breakdown_df,
          names="Bucket",
          values="Cost",
          hole=0.55,
          color_discrete_sequence=["#7c74ff", "#10b981", "#f97316", "#38bdf8", "#a855f7", "#eab308", "#ec4899"]
        )
        fig_donut.update_layout(
          paper_bgcolor="rgba(0,0,0,0)",
          plot_bgcolor="rgba(0,0,0,0)",
          height=260,
          margin=dict(l=0, r=0, t=10, b=0),
          legend=dict(orientation="h", yanchor="top", y=-0.05)
        )
        st.plotly_chart(fig_donut, use_container_width=True)
