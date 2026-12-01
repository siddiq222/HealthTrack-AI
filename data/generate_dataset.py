"""Generate a mock symptom -> condition dataset (FICTIONAL, not medical data)."""
import csv
import random

random.seed(42)  # reproducible

SYMPTOMS = [
    "fever", "cough", "sore_throat", "runny_nose", "sneezing", "headache",
    "body_ache", "fatigue", "chills", "nausea", "vomiting", "diarrhea",
    "abdominal_pain", "shortness_of_breath", "chest_pain", "loss_of_smell",
    "loss_of_taste", "itchy_eyes", "skin_rash", "joint_pain",
    "sensitivity_to_light", "dizziness", "loss_of_appetite", "frequent_urination",
    "burning_urination", "excessive_thirst", "wheezing", "stuffy_nose",
    "facial_pressure", "muscle_weakness",
]

# condition -> {symptom: probability the symptom appears for that condition}
PROFILES = {
    "Common Cold": {"runny_nose": .9, "sneezing": .85, "sore_throat": .7, "cough": .6,
                    "stuffy_nose": .7, "headache": .3, "fatigue": .3, "fever": .15},
    "Influenza": {"fever": .9, "body_ache": .85, "chills": .75, "fatigue": .85, "cough": .75,
                  "headache": .7, "sore_throat": .5, "loss_of_appetite": .5},
    "COVID-19": {"fever": .8, "cough": .8, "loss_of_smell": .75, "loss_of_taste": .75,
                 "fatigue": .8, "shortness_of_breath": .5, "body_ache": .5, "headache": .5,
                 "sore_throat": .4},
    "Allergic Rhinitis": {"sneezing": .9, "itchy_eyes": .85, "runny_nose": .85, "stuffy_nose": .7,
                          "headache": .2, "cough": .25},
    "Migraine": {"headache": .98, "sensitivity_to_light": .85, "nausea": .7, "vomiting": .35,
                 "dizziness": .4, "fatigue": .3},
    "Gastroenteritis": {"nausea": .85, "vomiting": .8, "diarrhea": .9, "abdominal_pain": .8,
                        "fever": .4, "loss_of_appetite": .6, "fatigue": .4, "chills": .25},
    "Urinary Tract Infection": {"burning_urination": .95, "frequent_urination": .9,
                                "abdominal_pain": .5, "fever": .25, "fatigue": .3, "nausea": .2},
    "Asthma": {"wheezing": .9, "shortness_of_breath": .9, "cough": .7, "chest_pain": .4,
               "fatigue": .3},
    "Type 2 Diabetes": {"excessive_thirst": .85, "frequent_urination": .85, "fatigue": .7,
                        "loss_of_appetite": .15, "dizziness": .3, "muscle_weakness": .3},
    "Sinusitis": {"facial_pressure": .9, "stuffy_nose": .85, "headache": .7, "runny_nose": .55,
                  "cough": .4, "fever": .3, "sore_throat": .3},
    "Dengue Fever": {"fever": .95, "headache": .8, "joint_pain": .8, "body_ache": .8,
                     "skin_rash": .6, "nausea": .5, "fatigue": .7, "chills": .4},
}

NOISE = 0.04          # chance of an unrelated symptom appearing (keeps data realistic)
ROWS_PER_CONDITION = 40

rows = []
for condition, profile in PROFILES.items():
    count = 0
    while count < ROWS_PER_CONDITION:
        row = {}
        for s in SYMPTOMS:
            p = profile.get(s, NOISE)
            row[s] = 1 if random.random() < p else 0
        if sum(row.values()) >= 2:      # every patient has at least 2 symptoms
            row["condition"] = condition
            rows.append(row)
            count += 1

random.shuffle(rows)

with open("data/symptoms_dataset.csv", "w", newline="") as f:
    writer = csv.DictWriter(f, fieldnames=SYMPTOMS + ["condition"])
    writer.writeheader()
    writer.writerows(rows)

print(f"Wrote {len(rows)} rows, {len(SYMPTOMS)} symptoms, {len(PROFILES)} conditions")
