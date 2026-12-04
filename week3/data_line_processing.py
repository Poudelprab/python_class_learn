# variant using a function for data line processing

def proocess_data_line(line):
    pieces = line.split(",")
    date = pieces[1]
    month = int(date[4:6])
    day = int(date[6:8])
    sunshine = float(pieces[3])
    print(month, day, sunshine)

infile = open("junk.txt")
line = infile.readline()
while line != '\n':
 line = infile.readline()

infile.readline()
infile.readline()

line = infile.readline()
while line != '\n':
    proocess_data_line(line)
    line = infile.readline()

    infile.close()