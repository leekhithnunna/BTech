import csv

with open('Sample.csv','r') as csv_file:
    csv_reader = csv.reader(csv_file)

    for line in csv_reader:
        print(line)
        
#Here we can also specify the line[1], line[2],....for specify details
#If we want to skip the 1st line of the output write a code at line no.5 --> |next(csv_reader)|