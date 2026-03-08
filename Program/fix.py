import json, pathlib

p = pathlib.Path.home() / "Documents" / "FitnessApp" / "settings.json"
p.write_text(json.dumps({"theme": "darkly"}))
print("Fixed")