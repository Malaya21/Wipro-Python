

def fun():
    ch = input("Enter a string: ")
    count =0
    for i in ch:
        ascii_val = ord(i)

        if (32 <= ascii_val <= 47) or (58 <= ascii_val <= 64) or \
       (91 <= ascii_val <= 96) or (123 <= ascii_val <= 126):
         count+=1
    
    if count == 0:
         print('No special char found.')
    else:
        print('The value is :',count)

fun()