#given number 123456

num = 123456
print(num)
a = num%10
num = num//10
print(num)
b = num%10
num = num//10
c = num%10
num = num//10
d = num%10
num = num//10
e = num%10
f = num//10

reverse = f*100000+e*10000+d*1000+c*100+b*10+a

print(reverse)
