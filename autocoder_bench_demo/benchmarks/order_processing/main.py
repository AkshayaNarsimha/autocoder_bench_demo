import json
from pathlib import Path
from typing import Any, Dict, List

def as_items(x: Any) -> List[Dict[str, Any]]:
    if not x:
        return []
    if isinstance(x, list):
        return x
    return []

def run(input_path: str, output_path: str):
    data = json.loads(Path(input_path).read_text())

    # Support both nested and flat shapes:
    # - Nested: {"order": {"customer_id": "...", "items": [...]}}
    # - Flat:   {"customer_id": "...", "items": [...]}
    order = data.get("order", data)

    customer_id = order.get("customer_id", "UNKNOWN")
    items = as_items(order.get("items"))

    # Only process items with qty > 0
    valid = [i for i in items if float(i.get("qty", 0)) > 0]

    # Calculate line_total for valid items
    for i in valid:
        qty = float(i.get("qty", 0))
        price = float(i.get("price", 0))
        i["line_total"] = round(qty * price, 2)

    # Subtotal
    subtotal = round(sum(i["line_total"] for i in valid), 2)

    # Discount rule: 10% if subtotal >= 5.00 else 0
    discount = round(0.10 * subtotal, 2) if subtotal >= 5.00 else 0.00

    # Final total
    final_total = round(subtotal - discount, 2)

    result = {
        "customer_id": customer_id,
        "final_total": final_total,
        "discount": discount,
        "processed_item_ids": [i["id"] for i in valid]
    }

    Path(output_path).write_text(json.dumps(result, indent=2))
    print(json.dumps(result, indent=2))

if __name__ == "__main__":
    here = Path(__file__).parent
    run(str(here / "input.json"), str(here / "output.json"))
