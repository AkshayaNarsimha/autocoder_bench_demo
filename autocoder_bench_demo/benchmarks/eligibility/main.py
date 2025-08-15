import json
from pathlib import Path

def run(input_path: str, output_path: str):
    data = json.loads(Path(input_path).read_text())
    user = data["user"]
    eligible = (user.get("age", 0) > 18) and (user.get("country") == "US")
    result = {"status": f"User {user.get('name')} is {'eligible' if eligible else 'ineligible'}."}
    Path(output_path).write_text(json.dumps(result, indent=2))
    print(json.dumps(result, indent=2))

if __name__ == "__main__":
    here = Path(__file__).parent
    run(str(here / "input.json"), str(here / "output.json"))
