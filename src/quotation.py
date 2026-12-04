
def calculate_quotation(
  parts_cost,
  labour_cost,
  other_expenses=0
):
  values = [
    parts_cost,
    labour_cost,
    other_expenses
  ]

  if any(value < 0 for value in values):
    raise ValueError(
      "Costs cannot be negative."
    )

  return round(sum(values), 2)
