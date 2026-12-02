scores = input("Enter student scores (separated by commas): ")

scores = scores.split(",")

scores = [float(score) for score in scores]

for score in scores:

    if score >= 90:
        grade = "A"
    elif score >= 80:
        grade = "B"
    elif score >= 70:
        grade = "C"
    elif score >= 60:
        grade = "D"
    else:
        grade = "F"

    print(f"Score: {score:.1f} - Grade: {grade}")

