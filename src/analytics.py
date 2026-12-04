import pandas as pd


def _get_bill_level_df(data):
  return data.drop_duplicates(subset=["bill_no"]).copy()


def calculate_metrics(data):
  bills = _get_bill_level_df(data)
  record_types = bills["record_type"].astype(str).str.strip().str.lower()
  statuses = bills["status"].astype(str).str.strip().str.lower()

  active_sales = bills[(record_types == "sales") & (statuses == "active")]
  cancelled_sales = bills[(record_types == "sales") & (statuses == "cancelled")]
  purchases = bills[(record_types == "purchase") & (statuses == "active")]

  total_sales_subtotal = active_sales["bill_subtotal"].sum()
  total_sales_grand = active_sales["grand_total"].sum()
  total_gst_collected = (active_sales["cgst"] + active_sales["sgst"]).sum()
  avg_bill_value = (
    active_sales["grand_total"].mean()
    if len(active_sales) > 0 else 0.0
  )

  return {
    "total_bills": int(len(bills)),
    "active_sales_bills": int(len(active_sales)),
    "cancelled_bills": int(len(cancelled_sales)),
    "purchase_bills": int(len(purchases)),
    "total_sales_subtotal": round(float(total_sales_subtotal), 2),
    "total_sales_grand": round(float(total_sales_grand), 2),
    "total_gst_collected": round(float(total_gst_collected), 2),
    "average_bill_value": round(float(avg_bill_value), 2),
    "cancelled_value": round(float(cancelled_sales["grand_total"].sum()), 2),
    "total_purchase_spend": round(float(purchases["grand_total"].sum()), 2)
  }


def get_client_revenue(data):
  bills = _get_bill_level_df(data)
  active_sales = bills[
    (bills["record_type"].str.lower() == "sales")
    & (bills["status"].str.lower() == "active")
  ]
  return (
    active_sales.groupby("party_name", as_index=False)
    .agg(
      Bills=("bill_no", "count"),
      Taxable_Revenue=("bill_subtotal", "sum"),
      Grand_Total=("grand_total", "sum")
    )
    .rename(columns={"party_name": "Client"})
    .sort_values("Grand_Total", ascending=False)
  )


def get_service_revenue(data):
  active_sales_lines = data[
    (data["record_type"].str.lower() == "sales")
    & (data["status"].str.lower() == "active")
  ]
  return (
    active_sales_lines.groupby("service_category", as_index=False)
    .agg(
      Line_Items=("sr_no", "count"),
      Taxable_Amount=("line_amount", "sum")
    )
    .rename(columns={"service_category": "Service Category"})
    .sort_values("Taxable_Amount", ascending=False)
  )


def get_monthly_sales_trend(data):
  bills = _get_bill_level_df(data)
  active_sales = bills[
    (bills["record_type"].str.lower() == "sales")
    & (bills["status"].str.lower() == "active")
    & (bills["parsed_date"].notna())
  ].copy()

  if active_sales.empty:
    return pd.DataFrame(columns=["Month", "Bills", "Grand_Total"])

  active_sales["Month"] = active_sales["parsed_date"].dt.to_period("M").astype(str)
  return (
    active_sales.groupby("Month", as_index=False)
    .agg(
      Bills=("bill_no", "count"),
      Grand_Total=("grand_total", "sum")
    )
    .sort_values("Month")
  )


def get_rate_reference(data):
  active_sales_lines = data[
    (data["record_type"].str.lower() == "sales")
    & (data["status"].str.lower() == "active")
    & (data["rate"].notna())
  ].copy()
  active_sales_lines["clean_unit"] = (
    active_sales_lines["unit"]
    .fillna("Unspecified")
    .astype(str)
    .str.strip()
    .str.title()
  )
  return (
    active_sales_lines.groupby(["service_category", "clean_unit"], as_index=False)
    .agg(
      Count=("rate", "count"),
      Min_Rate=("rate", "min"),
      Avg_Rate=("rate", "mean"),
      Max_Rate=("rate", "max")
    )
    .round(2)
    .rename(columns={
      "service_category": "Service Category",
      "clean_unit": "Unit"
    })
    .sort_values(["Service Category", "Count"], ascending=[True, False])
  )
