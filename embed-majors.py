import json
import re
from pathlib import Path

root = Path(__file__).resolve().parent.parent
folder = root / "data"
html_file = root / "index.html"

major_db = json.loads((folder / "chsi-masters-majors.json").read_text(encoding="utf-8"))
direction_db = json.loads((folder / "chsi-research-directions-sample.json").read_text(encoding="utf-8"))

majors = [
    {
        "code": row["major_code"],
        "name": row["major_name"],
        "degree": {"10": 0, "20": 1}[row["degree_type_code"]],
        "discipline": row["discipline"],
        "disciplineCode": row["discipline_code"],
        "source": row["source_url"],
    }
    for row in major_db["majors"]
]
directions = [
    {
        "majorCode": row["major_code"],
        "code": row["direction_code"],
        "name": row["direction_name"],
        "institution": row["institution_name"],
        "year": row["admission_year"],
        "source": row["source_url"],
    }
    for row in direction_db["directions"]
]

assert len(majors) == len({row["code"] for row in majors}) == major_db["major_count"]
assert len(directions) == direction_db["direction_count"]
assert all(row["majorCode"] in {major["code"] for major in majors if major["degree"] == 0} for row in directions)
data = json.dumps({"majors": majors, "directions": directions}, ensure_ascii=False, separators=(",", ":")).replace("<", "\\u003c")
html = html_file.read_text(encoding="utf-8")
pattern = re.compile(r'(<script type="application/json" id="major-catalog-data">).*?(</script>)', re.S)
updated, matches = pattern.subn(lambda match: match[1] + data + match[2], html)
assert matches == 1
staged = html_file.with_suffix(".tmp")
staged.write_text(updated, encoding="utf-8")
staged.replace(html_file)
print(f"Embedded {len(majors)} majors and {len(directions)} directions.")
