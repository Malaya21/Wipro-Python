import csv

name = input('Enter the name: ')
mob = input('Enter the mob: ')
email = input('Enter the email: ')
roll = input('Enter the roll: ')

p1=int(input('Enter mark for paper1 :'))
p2=int(input('Enter mark for paper2 :'))
p3=int(input('Enter mark for paper3 :'))

f = open('Marksheet.csv','a',newline='')
a = csv.writer(f)

a.writerow(['Roll','Name','Mob','P1','P2','P3','total','percentage','Email','result'])

total = p1+p2+p3
perc = total/3
if p1>40 & p2>40 & p3 > 40:
 result ='Pass'
else:
 result ='Fail'


a.writerow([roll,name,mob,p1,p2,p3,total,perc,email,result])

f.close()