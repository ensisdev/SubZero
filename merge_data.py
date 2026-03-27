import json, subprocess, sys

for part in ["gen_part1.py","gen_part2.py","gen_part3.py"]:
    result = subprocess.run([sys.executable, part], capture_output=True, text=True)
    print(result.stdout.strip())
    if result.returncode != 0:
        print(f"ERROR in {part}:", result.stderr)

combined = []
seen_ids = set()
for fname in ["part1.json","part2.json","part3.json"]:
    with open(fname, encoding="utf-8") as f:
        part_data = json.load(f)
    for item in part_data:
        if item["id"] not in seen_ids:
            seen_ids.add(item["id"])
            combined.append(item)

with open("c:/Users/Enes/Desktop/Enes/SubZero/data.json","w",encoding="utf-8") as f:
    json.dump(combined, f, ensure_ascii=False, indent=2)

cats = {}
for item in combined:
    cats[item["category"]] = cats.get(item["category"],0)+1
print(f"\n✅ TOPLAM: {len(combined)} uygulama")
print("Kategorilere göre:")
for cat, count in sorted(cats.items()):
    print(f"  {cat}: {count}")
