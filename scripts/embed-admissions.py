from collections import defaultdict
import json
from pathlib import Path
import re

root = Path(__file__).resolve().parent.parent
quiz = root / "index.html"


def load(file):
    return json.loads((root / "data" / file).read_text(encoding="utf-8"))


def field(row, names):
    return next((row[key] for key in names if row.get(key)), None)


def exact_number(raw, unit=""):
    match = re.fullmatch(r"\s*(\d+(?:\.\d+)?)\s*" + unit + r"\s*", raw or "")
    return float(match[1]) if match else None


catalog = load("admissions-2027-programs.json")
institutions = {row["institution_code"]: row for row in load("chsi-institutions.json")["institutions"]}
historical = load("admissions-history-2024-2026.json")
grouped = {}


def group(code, department, major_code, name, study_mode, source, training_code=None):
    key = (code, training_code or department, major_code, study_mode)
    if key not in grouped:
        institution = institutions.get(code, {})
        grouped[key] = dict(code=code, unit=institution.get("name", ""), department=department,
                            province=institution.get("province") if not training_code else None,
                            major=major_code, name=name, mode=study_mode, sources=[], routes=[],
                            training=training_code, years=[], tuition=[], seats=[])
    row = grouped[key]
    if source not in row["sources"]:
        row["sources"].append(source)
    return row


programs = {(p["training_unit_code"], p["major_code"]): p for p in catalog["programs"]}
for direction in catalog["directions"]:
    p = programs[direction["training_unit_code"], direction["major_code"]]
    route = group(p["institution_code"], p["training_unit_name"], p["major_code"],
                  p["major_name"], direction["study_mode"], direction["source_url"], p["training_unit_code"])
    route["routes"].append(dict(name=direction["direction_name"],
                                 exams=[item["code"] for item in direction["exam_subjects"] or []]))


for source_row in catalog["announcement_table_rows"]:
    fields = source_row["fields"]
    department = field(fields, ("院系所名称", "院系所代码及名称", "学院名称", "学院代码学院名称", "学院"))
    mode = field(fields, ("学习方式", "学习形式"))
    name = re.sub(r"[（(](非全日制|全日制)[）)]", "", source_row["major_name"]).strip()
    row = group(source_row["institution_code"], department, source_row["major_code"],
                name, mode, source_row["source_url"])
    row["routes"].append(dict(name=field(fields, ("研究方向", "研究方向代码及名称", "研究方向名称")),
                              exams=[item["code"] for item in source_row["exam_subjects"] or []]))
    # Mark values only when the source states the unit or cohort unambiguously.
    years = exact_number(field(fields, ("学制", "学制（年）", "学制(年)")), "年?")
    annual_fee = exact_number(field(fields, ("学费", "学费标准")), r"元\s*/\s*(?:学)?年")
    if annual_fee is None:
        in_wan = exact_number(field(fields, ("学费", "学费标准")), r"万元\s*/\s*(?:学)?年")
        if in_wan is not None:
            annual_fee = in_wan * 10000
    if annual_fee is None:
        annual_fee = exact_number(field(fields, ("学费（元/年）", "学费标准（元/生·学年）")))
    seats = exact_number(field(fields, ("统考招生人数", "统考名额", "拟招统考人数", "统考计划")))
    for key, value in (("years", years), ("tuition", annual_fee * years if annual_fee is not None and years else None), ("seats", seats)):
        if value is not None and value not in row[key]:
            row[key].append(value)

index = defaultdict(list)
for row in grouped.values():
    assert row["unit"]
    for field_name in ("years", "tuition", "seats"):
        values = row[field_name]
        row[field_name] = values[0] if len(values) == 1 else None
    row["routes"] = list({
        (route["name"], tuple(route["exams"])): route for route in row["routes"]
    }.values())
    index[row["major"]].append(row)

emblems = {}
for code, record in load("emblems.json")["records"].items():
    filename = record["file"]
    if not filename:
        continue
    if not re.fullmatch(r"[0-9]{5}(?:-[0-9]{5})?\.webp", filename):
        raise ValueError(f"Invalid emblem filename for {code}")
    if not (root / "assets" / "emblems" / filename).is_file():
        raise FileNotFoundError(filename)
    emblems[code] = {"file": filename}
    if record["kind"] in ("parent", "parent_wordmark"):
        emblems[code]["parent"] = record["owner"]

payload = json.dumps({"catalog":index, "history":historical, "emblems":emblems}, ensure_ascii=False, separators=(",", ":")).replace("<", "\\u003c")
source = quiz.read_text(encoding="utf-8")
pattern = re.compile(r'(<script type="application/json" id="connected-project-data">).*?(</script>)', re.S)
updated, matches = pattern.subn(lambda match: match[1] + payload + match[2], source)
if matches != 1:
    raise ValueError("Expected one connected-project-data script in index.html")
temporary = quiz.with_suffix(".tmp")
temporary.write_text(updated, encoding="utf-8")
temporary.replace(quiz)
print(f"Embedded {len(grouped)} project groups across {len(index)} major codes.")
