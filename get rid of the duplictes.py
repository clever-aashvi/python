student_data = {
    "id1": {"name": "sara", "class": "V", "subject_integriation": "english, math, science"},
    "id1": {"name": "david", "class": "V", "subject_integriation": "english, math, science"},
    "id1": {"name": "Surya", "class": "V", "subject_integriation": "english, math, science"},
    "id1": {"name": "sara", "class": "V", "subject_integriation": "english, math, science"},
}

result = {}
seen_keys = []

for student_id, details in student_data.items():
    unique_key = (details["name"], details["class"], details["subject_integriation"])

    if unique_key not in seen_keys:
        seen_keys.append(unique_key)
        result[student_id] = details

for k, v in result.items():
    print(k, ":", v)