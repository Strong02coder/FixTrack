
from pathlib import Path

import pandas as pd


EXPECTED_COLUMNS = [
  "bill_no",
  "bill_date",
  "record_type",
  "party_name",
  "sr_no",
  "service_category",
  "description",
  "quantity",
  "unit",
  "rate",
  "line_amount",
  "bill_subtotal",
  "cgst",
  "sgst",
  "grand_total",
  "status",
  "invoice_format"
]

NUMERIC_COLUMNS = [
  "sr_no",
  "quantity",
  "rate",
  "line_amount",
  "bill_subtotal",
  "cgst",
  "sgst",
  "grand_total"
]


def normalize_columns(data):
  data = data.copy()

  data.columns = (
    data.columns
    .str.strip()
    .str.lower()
    .str.replace(" ", "_")
  )

  return data


def load_repair_data(file_path):
  path = Path(file_path)

  if not path.exists():
    raise FileNotFoundError(
      f"Data file not found: {path}"
    )

  data = pd.read_csv(path, dtype={"bill_no": str, "bill_date": str})
  data = normalize_columns(data)

  missing_columns = [
    column
    for column in EXPECTED_COLUMNS
    if column not in data.columns
  ]

  if missing_columns:
    raise ValueError(
      f"Missing columns: {', '.join(missing_columns)}"
    )

  for col in NUMERIC_COLUMNS:
    data[col] = pd.to_numeric(data[col], errors="coerce")

  data["parsed_date"] = pd.to_datetime(
    data["bill_date"],
    dayfirst=True,
    format="mixed",
    errors="coerce"
  )

  return data
