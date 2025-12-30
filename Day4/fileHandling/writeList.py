f = open('MyList.txt','w')
list = ['malaya','Mahesh','Suresh','Ramesh']
for item in list:
    f.write(item + ' ')
f.close()