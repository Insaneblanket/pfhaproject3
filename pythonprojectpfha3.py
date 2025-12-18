file1 = open('main.txt','r')
file2  = open('second.txt','r')

cont = file1.readlines()
type(cont)
for line in file1.readline():
    if (line.startswith('A')):
        for i in range(1,len(cont)+1):
            if (i % 2 == 0):
                file2.write(cont[i-1])
    
    else:
        pass

file2.close()

file2 = open('Second.txt','r')

cont1 = file2.read()

print(cont1)

file2.close()
file1.close()