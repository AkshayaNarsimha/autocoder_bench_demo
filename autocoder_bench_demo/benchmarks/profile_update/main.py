import json
from pathlib import Path
from typing import Dict, Any

def merge_profile(profile: Dict[str, Any], update: Dict[str, Any]) -> Dict[str, Any]:
    # Only update known fields if you want to be strict; here we merge everything present in update.
    final = dict(profile)
    final.update(update or {})
    # Keep only typical fields if desired:
    # final = {k: v for k, v in final.items() if k in {"name", "email"}}
    return final

def run(input_path: str, output_path: str):
    data = json.loads(Path(input_path).read_text())

    # Support both nested and flat input shapes
    if "profile" in data:  # nested shape
        profile = dict(data["profile"])
        update = dict(data.get("update", {}))
    else:  # flat shape (e.g., {"name": "...", "email": "..."}, update may be top-level or under "update")
        profile = {"name": data.get("name"), "email": data.get("email")}
        update = dict(data.get("update", {}))
        # If update fields are at top-level (e.g., {"email": "new@..."}), prefer those
        if not update:
            # pick only known fields from top-level as an "update"
            for k in ("name", "email"):
                if k in data and data[k] != profile.get(k):
                    update[k] = data[k]

    final_profile = merge_profile(profile, update)

    result = {"profile": final_profile}
    Path(output_path).write_text(json.dumps(result, indent=2))
    print(json.dumps(result, indent=2))

if __name__ == "__main__":
    here = Path(__file__).parent
    run(str(here / "input.json"), str(here / "output.json"))
