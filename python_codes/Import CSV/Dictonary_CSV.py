import csv

with open('Sample.csv','r') as csv_file:
    csv_reader = csv.DictReader(csv_file)

    with open('form_sample(1).csv','w') as new_file:
        fieldname = ['Name','Age','City','Occupation']
        csv_write = csv.DictWriter(new_file, fieldnames = fieldname, delimiter = '\t')

        csv_write.writeheader()

        for line in csv_reader:
            #del(line['Age'])
            csv_write.writerow(line)
