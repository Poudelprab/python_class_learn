# data=open("junk.txt")
# for line in data:
#      print(line[0:-1])
# data.close()

infile = open("mean_temprature.txt", "r")

mean_temps =[]
for line in infile:
     data = line.split(' ')
     mean_temp = float(data[3])
     mean_temps.append(mean_temp)
print(max(mean_temps))
infile.close()