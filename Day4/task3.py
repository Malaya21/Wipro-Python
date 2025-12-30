#count the number of repetation
str1 = input('Enter a string to check the frequency : ')
def freq(str1):
    dict ={}
    for i in str1:
        if i not in dict:
            dict[i] = 1
        else:
            dict[i] +=1
    for key in dict:
        print(f'{key} and number of repetaion is: {dict[key]}')
freq(str1)

