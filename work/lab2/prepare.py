import csv
from collections import Counter

fields = ("encounter_id", "patient_nbr", "age", "time_in_hospital", "readmitted", "medical_specialty")
totals = Counter()
missing = Counter()

with open("diabetic_data.csv", newline="", encoding="utf-8") as source, \
     open("encounters.tsv", "w", newline="", encoding="utf-8") as target:
    rows = csv.DictReader(source)
    writer = csv.writer(target, delimiter="\t", lineterminator="\n")
    for row in rows:
        totals[row["readmitted"]] += 1
        for col in ("weight", "payer_code", "medical_specialty"):
            if row[col] == "?":
                missing[col] += 1
        writer.writerow([row[k] if row[k] != "?" else "UNKNOWN" for k in fields])

print("Encounters:", sum(totals.values()))
print("Readmission:", dict(sorted(totals.items())))
print("Missing counts (?):", dict(missing))
