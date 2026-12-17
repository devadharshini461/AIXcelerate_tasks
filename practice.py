file=open("students.txt","r")
for line in file:
    data=(line.strip()).split("|")
    print(data[1])