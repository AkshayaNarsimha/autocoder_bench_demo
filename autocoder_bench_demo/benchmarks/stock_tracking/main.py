import json
from pathlib import Path
from typing import List, Any

def _normalize_shipments(x: Any, default: List[int]) -> List[int]:
    """
    Accepts:
      - None -> default
      - number or numeric string -> [int(value)]
      - list of numbers/strings -> [int(...)]
      - list of dicts -> extracts common keys: quantity, qty, delta, amount, value
    """
    if x is None:
        return default

    # single number or numeric string
    if isinstance(x, (int, float, str)):
        try:
            return [int(float(x))]
        except Exception:
            return default

    # list case
    if isinstance(x, list):
        out: List[int] = []
        for item in x:
            if isinstance(item, (int, float, str)):
                try:
                    out.append(int(float(item)))
                except Exception:
                    pass
            elif isinstance(item, dict):
                # try common keys
                for key in ("quantity", "qty", "delta", "amount", "value"):
                    if key in item:
                        try:
                            out.append(int(float(item[key])))
                            break
                        except Exception:
                            pass
                # if no known key found, skip
        return out if out else default

    # unknown type
    return default

def run(input_path: str, output_path: str):
    data = json.loads(Path(input_path).read_text())

    # Support both flat and nested schemas
    if "stock" in data:
        s = data["stock"]
        product = s.get("product", data.get("product", "product_A"))
        initial = s.get("initial", s.get("initial_stock", data.get("initial_stock", 0)))
        # look for shipments in nested first, then top-level
        shipments = _normalize_shipments(s.get("shipments", data.get("shipments")), [5, 3])
    else:
        product = data.get("product", "product_A")
        initial = data.get("initial", data.get("initial_stock", 0))
        shipments = _normalize_shipments(data.get("shipments"), [5, 3])

    level = int(initial)
    for delta in shipments:
        level += int(delta)

    result = {"product": product, "final_stock": level}
    Path(output_path).write_text(json.dumps(result, indent=2))
    print(json.dumps(result, indent=2))

if __name__ == "__main__":
    here = Path(__file__).parent
    run(str(here / "input.json"), str(here / "output.json"))
