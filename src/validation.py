import pandas as pd


VALID_STATUSES = {"active", "cancelled", "excluded"}
VALID_RECORD_TYPES = {"sales", "purchase"}


def validate_repair_data(data):
  issues = []
  df = data.reset_index(drop=True)
  seen_keys = set()

  for idx, row in df.iterrows():
    row_num = idx + 2
    bill_no = str(row.get("bill_no", "")).strip()
    sr_no = row.get("sr_no")

    if not bill_no or bill_no.lower() == "nan":
      issues.append({
        "row": row_num,
        "bill_no": "MISSING",
        "severity": "Error",
        "category": "Missing Field",
        "message": "Missing bill number"
      })
    else:
      key = (bill_no, sr_no)
      if key in seen_keys:
        issues.append({
          "row": row_num,
          "bill_no": bill_no,
          "severity": "Error",
          "category": "Duplicate",
          "message": f"Duplicate (bill_no, sr_no) entry: {bill_no} #{sr_no}"
        })
      seen_keys.add(key)

    parsed_date = pd.to_datetime(
      row.get("bill_date"),
      dayfirst=True,
      format="mixed",
      errors="coerce"
    )
    if pd.isna(parsed_date):
      issues.append({
        "row": row_num,
        "bill_no": bill_no,
        "severity": "Error",
        "category": "Invalid Date",
        "message": f"Could not parse bill_date '{row.get('bill_date')}'"
      })

    record_type = str(row.get("record_type", "")).strip().lower()
    if record_type not in VALID_RECORD_TYPES:
      issues.append({
        "row": row_num,
        "bill_no": bill_no,
        "severity": "Error",
        "category": "Invalid Category",
        "message": f"Invalid record_type '{record_type}'"
      })

    status = str(row.get("status", "")).strip().lower()
    if status not in VALID_STATUSES:
      issues.append({
        "row": row_num,
        "bill_no": bill_no,
        "severity": "Error",
        "category": "Invalid Status",
        "message": f"Invalid status '{status}'"
      })

    unit = row.get("unit")
    if pd.isna(unit) or str(unit).strip() == "":
      issues.append({
        "row": row_num,
        "bill_no": bill_no,
        "severity": "Warning",
        "category": "Missing Field",
        "message": f"Item {sr_no}: Missing quantity unit"
      })

    for col in ["quantity", "rate", "line_amount", "bill_subtotal", "cgst", "sgst", "grand_total"]:
      val = pd.to_numeric(row.get(col), errors="coerce")
      if pd.isna(val):
        issues.append({
          "row": row_num,
          "bill_no": bill_no,
          "severity": "Error",
          "category": "Missing Numeric",
          "message": f"Missing or invalid {col}"
        })
      elif val < 0:
        issues.append({
          "row": row_num,
          "bill_no": bill_no,
          "severity": "Error",
          "category": "Negative Value",
          "message": f"Negative {col}: {val}"
        })

    qty = pd.to_numeric(row.get("quantity"), errors="coerce")
    rate = pd.to_numeric(row.get("rate"), errors="coerce")
    line_amt = pd.to_numeric(row.get("line_amount"), errors="coerce")

    if not pd.isna(qty) and not pd.isna(rate) and not pd.isna(line_amt):
      expected_line = round(qty * rate, 2)
      if abs(expected_line - line_amt) > 0.05:
        diff = round(line_amt - expected_line, 2)
        issues.append({
          "row": row_num,
          "bill_no": bill_no,
          "severity": "Error",
          "category": "Line Math Mismatch",
          "message": (
            f"Item {sr_no}: {qty} x {rate} = {expected_line}, "
            f"but printed line_amount is {line_amt} (diff: {diff:+.2f})"
          )
        })

  for bill_no, group in df.groupby("bill_no", sort=False):
    active_rows = group[group["status"].str.lower() != "excluded"]
    if active_rows.empty:
      continue

    first_row_num = int(group.index[0]) + 2
    sum_lines = round(active_rows["line_amount"].sum(min_count=1), 2)
    printed_subtotal = group["bill_subtotal"].iloc[0]
    cgst = group["cgst"].iloc[0]
    sgst = group["sgst"].iloc[0]
    grand_total = group["grand_total"].iloc[0]

    if not pd.isna(sum_lines) and not pd.isna(printed_subtotal):
      if abs(sum_lines - printed_subtotal) > 0.05:
        issues.append({
          "row": first_row_num,
          "bill_no": bill_no,
          "severity": "Error",
          "category": "Subtotal Mismatch",
          "message": (
            f"Sum of active line items is {sum_lines}, "
            f"but printed bill_subtotal is {printed_subtotal}"
          )
        })

    if not pd.isna(printed_subtotal) and not pd.isna(cgst) and not pd.isna(sgst):
      expected_tax = round(printed_subtotal * 0.09, 2)
      if abs(expected_tax - cgst) > 1.0 or abs(expected_tax - sgst) > 1.0:
        issues.append({
          "row": first_row_num,
          "bill_no": bill_no,
          "severity": "Error",
          "category": "GST Mismatch",
          "message": (
            f"Expected 9% CGST/SGST of {expected_tax} on subtotal {printed_subtotal}, "
            f"but printed CGST={cgst}, SGST={sgst}"
          )
        })

    if not any(pd.isna(v) for v in [printed_subtotal, cgst, sgst, grand_total]):
      expected_grand = round(printed_subtotal + cgst + sgst, 2)
      if abs(expected_grand - grand_total) > 1.0:
        issues.append({
          "row": first_row_num,
          "bill_no": bill_no,
          "severity": "Error",
          "category": "Grand Total Mismatch",
          "message": (
            f"Subtotal ({printed_subtotal}) + GST ({cgst + sgst}) = {expected_grand}, "
            f"but printed grand_total is {grand_total}"
          )
        })

  return issues
