import json

with open("entries.txt", "r") as f:
    content = f.read().strip()

# remove last trailing comma if exists
if content.endswith(","):
    content = content[:-1]

# wrap in array
final_json = f"[\n{content}\n]"

# validate JSON
data = json.loads(final_json)

with open("entries.json", "w") as f:
    json.dump(data, f, indent=2)

print("Valid entries.json created successfully")
print("Total entries:", len(data))