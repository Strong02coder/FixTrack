
from pathlib import Path

import pandas as pd


EXPECTED_COLUMNS = [
  "job_id",
  "date",
  "service_type",
  "equipment",
  "issue",
  "parts_cost",
  "labour_cost",
  "status",
  "completion_hours"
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
      f"Repair data file not found: {path}"
    )

  data = pd.read_csv(path)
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

  return data
