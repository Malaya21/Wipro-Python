lst = list(map(int, input().split()))

def fun(lst):
    lst.sort()
    max1 = lst[-1]
    max2 = lst[-2]
    smal1 = lst[0]
    small2 = lst[1]
    pro1 = max1*max2
    pro2 = smal1*small2
    if pro1 > pro2:
        print('Max product is :',pro1)
        print('Max sum is :',max1+max2)
    else:    
        print('Max product is :',pro2)
        print('Max sum is :',smal1+smal1)

fun(lst)