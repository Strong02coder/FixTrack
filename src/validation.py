
import pandas as pd


VALID_STATUSES = {
  "pending",
  "in progress",
  "completed",
  "cancelled"
}


def validate_repair_data(data):
  issues = []

  for index, row in data.iterrows():
    row_number = index + 2
    job_id = row.get("job_id")

    if pd.isna(job_id) or str(job_id).strip() == "":
      issues.append(
        f"Row {row_number}: Missing job ID"
      )

    if not pd.isna(job_id):
      if data["job_id"].duplicated().loc[index]:
        issues.append(
          f"Row {row_number}: Duplicate job ID"
        )

    status = str(row.get("status", "")).strip().lower()

    if status not in VALID_STATUSES:
      issues.append(
        f"Row {row_number}: Invalid status '{status}'"
      )

    for column in ["parts_cost", "labour_cost"]:
      value = pd.to_numeric(
        row.get(column),
        errors="coerce"
      )

      if pd.isna(value):
        issues.append(
          f"Row {row_number}: Invalid or missing {column}"
        )
      elif value < 0:
        issues.append(
          f"Row {row_number}: Negative {column}"
        )

    date = pd.to_datetime(
      row.get("date"),
      errors="coerce"
    )

    if pd.isna(date):
      issues.append(
        f"Row {row_number}: Invalid or missing date"
      )

    hours = pd.to_numeric(
      row.get("completion_hours"),
      errors="coerce"
    )

    if not pd.isna(hours) and hours < 0:
      issues.append(
        f"Row {row_number}: Negative completion hours"
      )

  return issues
