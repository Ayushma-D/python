def process_data_line(line):
    fields = line.strip().split(",")
    date = fields[1]
    month = int(date[4:6])
    day = int(date[6:8])
    sunshine = float(fields[3])
    print (month, day, sunshine)
    