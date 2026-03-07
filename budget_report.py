# DMFD Budget Report – Practice Exercise
# Department of Macro Fiscal & Dev Finance
budget_items = {
  "Recurrent Expenditure": 45_000_000,
  "Development Programs":  12_000_000,
  "Debt Servicing":         8_750_000,
  "Reserve Fund":           5_250_000,
}

total = sum(budget_items.values())
print('=== DMFD BUDGET SUMMARY ===')
for item, amt in budget_items.items():
  pct = (amt / total) * 100
  print(f'{item}: Nu {amt:,} ({pct:.1f}%)')
print(f'TOTAL: Nu {total:,}')




