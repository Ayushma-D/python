project_name = input("Enter a project name:")
bug_id = input("Enter bug id:")
bug_discription = input("Enter bug discription:")
bug_description = "Student marks are not saved after clicking Submit."

severity = int(input("Eneter bug severity (1-5):"))
fixing_hours = float(input("Enter estimated hours required to fix the bug:"))
hourly_rate = float(input("Enter the developer's hourly rate ($):"))

reproducible = input("Is the bug reproducible? (yes/no): ").lower()

fixing_cost = fixing_hours * hourly_rate
testing_hours = fixing_hours *(25/100)
total_hours = fixing_hours + testing_hours
testing_cost = testing_hours * hourly_rate
total_cost = fixing_cost + testing_cost

is_critical = severity >= 4
requires_more_than_8_hours = fixing_hours > 8
cost_exceeds_1000 = total_cost > 1000

requires_urgent_attention = is_critical and reproducible == "yes"

print("\n" + "=" * 50)
print("BUG REPORT")
print("=" * 50)

print(f"Project Name: {project_name}")
print(f"Bug ID: {bug_id}")
print(f"Bug Description: {bug_description}")
print(f"Severity Score: {severity}/5")
print(f"Fixing Hours: {fixing_hours:.2f}")
print(f"Developer Hourly Rate: ${hourly_rate:.2f}")
print(f"Reproducible: {reproducible}")

print("-" * 50)
print("COST AND TIME ESTIMATION")
print("-" * 50)

print(f"Estimated Fixing Cost: ${fixing_cost:.2f}")
print(f"Testing Time (25%): {testing_hours:.2f} hours")
print(f"Testing Cost: ${testing_cost:.2f}")
print(f"Total Development Time: {total_hours:.2f} hours")
print(f"Total Estimated Cost: ${total_cost:.2f}")

print("-" * 50)
print("BUG CONDITION ANALYSIS")
print("-" * 50)

print(f"Is Critical (Severity >= 4): {is_critical}")
print(f"Fixing Requires > 8 Hours: {requires_more_than_8_hours}")
print(f"Total Cost Exceeds $1,000: {cost_exceeds_1000}")
print(f"Requires Urgent Attention: {requires_urgent_attention}")

print("=" * 50)
print("END OF BUG REPORT")
print("=" * 50)
