
def calculate_quotation(
  raw_material_cost,
  machine_charges,
  labour_cost,
  supervision_cost=0.0,
  travel_cost=0.0,
  lodging_food_cost=0.0,
  margin_percent=25.0,
  gst_percent=18.0
):
  costs = [
    raw_material_cost,
    machine_charges,
    labour_cost,
    supervision_cost,
    travel_cost,
    lodging_food_cost
  ]

  if any(val < 0 for val in costs):
    raise ValueError("Cost components cannot be negative.")

  if margin_percent < 0 or gst_percent < 0:
    raise ValueError("Margin and GST percentages cannot be negative.")

  base_cost = round(sum(costs), 2)
  margin_amount = round(base_cost * (margin_percent / 100.0), 2)
  taxable_subtotal = round(base_cost + margin_amount, 2)

  half_gst = gst_percent / 2.0
  cgst = round(taxable_subtotal * (half_gst / 100.0), 2)
  sgst = round(taxable_subtotal * (half_gst / 100.0), 2)
  grand_total = round(taxable_subtotal + cgst + sgst, 2)

  return {
    "base_cost": base_cost,
    "margin_percent": margin_percent,
    "margin_amount": margin_amount,
    "taxable_subtotal": taxable_subtotal,
    "cgst": cgst,
    "sgst": sgst,
    "grand_total": grand_total
  }
