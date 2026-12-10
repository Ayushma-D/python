data = open("junk.txt") #Default is open for reading
for line in data:  #Process file line by line
    print(line[0:-1]) #Print the line without its final \n clear
    data.close()  #Do not need the file any more
    
    data = open("junk.txt")
    lines = data.readlines() #Get a list of all lines in the file
    for line in lines:  #Processes file line by line
        print(line[0:-1]) #Print the line without its final \n character
        data.close()