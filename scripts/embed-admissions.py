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
directory = load("institution-profiles.json")
if directory["year"] != catalog["admission_year"]:
    raise ValueError("Location evidence must cover the catalog year")
if directory["profiles"].keys() != institutions.keys():
    raise ValueError("Institution directory is out of sync")
for code, profile in directory["profiles"].items():
    if profile["name"] != institutions[code]["name"] or profile["tier"] not in directory["tiers"]:
        raise ValueError(f"Inconsistent institution profile for {code}")
grouped = {}
row_places = directory.pop("byRow")
unit_places = directory.pop("byUnit")
applied = set()


def project_place(row):
    code = row["institution_code"]
    key = f"{code}/{row['table']}/{row['table_row']}"
    if key not in row_places:
        place = unit_places.get(code)
        if place:
            evidence = directory["places"][place]
            if evidence.get("catalogSource", evidence["source"]) != row["source_url"]:
                raise ValueError(f"Recheck location evidence for {code}")
        return place
    major, place = row_places[key]
    evidence = directory["places"][place]
    expected_url = evidence.get("catalogSource", evidence.get("source", row["source_url"]))
    if major != row["major_code"] or expected_url != row["source_url"]:
        raise ValueError(f"Recheck location mapping for {key}")
    applied.add(key)
    return place


def group(code, department, major_code, name, study_mode, source, training_code=None, place=None):
    key = (code, training_code or department, major_code, study_mode, place)
    if key not in grouped:
        institution = institutions.get(code, {})
        grouped[key] = dict(code=code, unit=institution.get("name", ""), department=department,
                            place=place,
                            major=major_code, name=name, mode=study_mode, sources=[], routes=[],
                            training=training_code, years=[], tuition=[], seats=[])
    row = grouped[key]
    if source not in row["sources"]:
        row["sources"].append(source)
    return row


programs = {(p["training_unit_code"], p["major_code"]): p for p in catalog["programs"]}
for direction in catalog["directions"]:
    p = programs[direction["training_unit_code"], direction["major_code"]]
    unit = directory["training"][p["training_unit_code"]]
    if unit["name"] != p["training_unit_name"]:
        raise ValueError(f"Recheck training unit {unit['name']}")
    place = unit.get("byMode", {}).get(direction["study_mode"], unit.get("arrangement"))
    route = group(p["institution_code"], p["training_unit_name"], p["major_code"],
                  p["major_name"], direction["study_mode"], direction["source_url"],
                  p["training_unit_code"], place)
    route["routes"].append(dict(name=direction["direction_name"],
                                 exams=[item["code"] for item in direction["exam_subjects"] or []]))


# The institute publishes exam subjects and directions in two separate tables.
geophysics_exams = {
    entry["major_code"]: entry["exam_subjects"]
    for entry in catalog["announcement_table_rows"]
    if entry["institution_code"] == "85401" and entry["table"] == 1
}
for source_row in catalog["announcement_table_rows"]:
    fields = source_row["fields"]
    department = field(fields, ("院系所名称", "院系所代码及名称", "学院名称", "学院代码学院名称", "学院"))
    mode = field(fields, ("学习方式", "学习形式"))
    suffix = re.search(r"[（(](非全日制|全日制)[）)]", source_row["major_name"])
    # The second table is a reading list for the majors already in the first.
    if source_row["institution_code"] == "10766" and source_row["table"] == 2:
        continue
    if not mode and suffix:
        mode = suffix[1]
    if source_row["institution_code"] == "10142":
        mode = "非全日制" if source_row["table"] == 2 else "全日制"
    name = re.sub(r"[（(](非全日制|全日制)[）)]", "", source_row["major_name"]).strip()
    subjects = source_row["exam_subjects"]
    location = project_place(source_row)
    if source_row["institution_code"] == "85401" and source_row["major_code"] == "070801":
        if source_row["table"] == 1:
            continue
        subjects = subjects or geophysics_exams["070801"]
    direction_name = field(fields, ("研究方向", "研究方向代码及名称", "研究方向名称", "研究方向及代码"))
    if source_row["institution_code"] == "11415" and fields.get("学院代码") == "516":
        direction_match = re.search(r"[（(](\d{2}[^）)]+)[）)]", name)
        if direction_match:
            direction_name = direction_match[1]
            name = name[:direction_match.start()].strip()
    row = group(source_row["institution_code"], department, source_row["major_code"],
                name, mode, source_row["source_url"], place=location)
    row["routes"].append(dict(name=direction_name,
                              exams=[item["code"] for item in subjects or []]))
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

if applied != row_places.keys():
    raise ValueError("Location evidence includes missing catalog rows")
index = defaultdict(list)
for row in grouped.values():
    assert row["unit"]
    if row["place"] and row["place"] not in directory["places"]:
        raise ValueError(f"Missing location evidence for {row['code']}")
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

payload = json.dumps({"catalog":index, "history":historical, "emblems":emblems, "directory":directory}, ensure_ascii=False, separators=(",", ":")).replace("<", "\\u003c")
source = quiz.read_text(encoding="utf-8")
pattern = re.compile(r'(<script type="application/json" id="connected-project-data">).*?(</script>)', re.S)
updated, matches = pattern.subn(lambda match: match[1] + payload + match[2], source)
if matches != 1:
    raise ValueError("Expected one connected-project-data script in index.html")
temporary = quiz.with_suffix(".tmp")
temporary.write_text(updated, encoding="utf-8")
temporary.replace(quiz)
print(f"Embedded {len(grouped)} project groups across {len(index)} major codes.")
