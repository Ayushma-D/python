with open("christchurch_sunshine.csv", encoding="utf-8") as file:
 line = file.readline()
while line and line.strip():
 line = file.readline()
file.readline()  # Skip the section heading.​
file.readline()  # Skip the column header.​
for line in file:
    if not line.strip():
     break
fields = line.strip().split(",")
date = fields[1]
print(int(date[4:6]), int(date[6:8]), float(fields[3]))