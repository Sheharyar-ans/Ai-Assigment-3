marks = {
    "math": 85,
    "english": 70,
    "science": 90,
    "history": "N/A" # Non-numeric value for testing
}

total_sum = 0

for value in marks.values():
    if isinstance(value, (int, float)):
        total_sum += value

print("Numeric items ka total sum hai:", total_sum)