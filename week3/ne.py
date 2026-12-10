infile = open("week3/mean_temperature.txt", "r") 

mean_temps = []
for line in infile:
    data = line.split(' ')
    mean_temp = float(data[3])
    mean_temps.append(mean_temp)
    print(max(mean_temps))
    infile.close()
    