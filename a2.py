#Program to remove lines that do no t start with Codingal

file1 = open("codingal.txt", 'r')
file2 = open("codingalupdated.txt", 'w')

#reading each line from the original
#text file

for line in file1.readlines():

    #reading all lines that do not begin with "Coding"
    if not (line.startswith('Coding')):

        #printing those lines
        print(line)

        #storing only thos lines that do not begin with "Coding"
        file2.write(line)

#close and save the files
file2.close()
file1.close()