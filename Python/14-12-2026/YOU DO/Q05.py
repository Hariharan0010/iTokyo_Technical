stock = {"marker": 8, "notebook": 12, "ruler": 5, "folder": 4}
print("Starting keys:", list(stock.keys()))
print("Starting quantities:", list(stock.values()))
stock.update({"marker": 10, "eraser": 6})
stapler_qty = stock.get("stapler", 0)
print("Stapler quantity:", stapler_qty)
removed_ruler = stock.pop("ruler")
print("Removed ruler quantity:", removed_ruler)
del stock["folder"]
total_quantity = 0
low_stock_count = 0
print("\nFinal stock items:")
for item, qty in stock.items():
    print(f"- {item}: {qty}")
    total_quantity += qty
    if qty < 10:
        low_stock_count += 1
print("\nTotal quantity:", total_quantity)
print("Items with fewer than 10 units:", low_stock_count)
