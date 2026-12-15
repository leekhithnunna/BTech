import csv

with open('Sample.csv','r') as csv_file:
    csv_reader = csv.reader(csv_file)

    with open('form_sample.csv','w') as new_file:
        csv_write = csv.writer(new_file, delimiter = '\t')

        for line in csv_reader:
            csv_write.writerow(line)
