import pandas as pd


def calculate_metrics(data):
  total_jobs = len(data)

  statuses = (
    data["status"]
    .astype(str)
    .str.strip()
    .str.lower()
  )

  completed = (statuses == "completed").sum()
  pending = (statuses == "pending").sum()
  in_progress = (statuses == "in progress").sum()

  parts = pd.to_numeric(
    data["parts_cost"],
    errors="coerce"
  ).fillna(0)

  labour = pd.to_numeric(
    data["labour_cost"],
    errors="coerce"
  ).fillna(0)

  total_cost = parts + labour

  return {
    "total_jobs": total_jobs,
    "completed_jobs": int(completed),
    "pending_jobs": int(pending),
    "in_progress_jobs": int(in_progress),
    "average_repair_cost": (
      round(total_cost.mean(), 2)
      if total_jobs else 0
    ),
    "total_repair_cost": round(total_cost.sum(), 2)
  }


def get_status_distribution(data):
  return (
    data["status"]
    .astype(str)
    .str.strip()
    .str.title()
    .value_counts()
    .rename_axis("Status")
    .reset_index(name="Jobs")
  )


def get_service_distribution(data):
  return (
    data["service_type"]
    .value_counts()
    .rename_axis("Service Type")
    .reset_index(name="Jobs")
  )
