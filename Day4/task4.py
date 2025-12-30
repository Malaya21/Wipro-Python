#input = prashant*is*a*good*programmer
#output = **** prashantisagoodprogrammer

str1 = input('Enter a string for conversion :')

def changeStr(str1):
    count = str1.count('*')
    list = str1.split("*")
    
    list2 ='*'*count+''.join(list)
    print(list2)
changeStr(str1)