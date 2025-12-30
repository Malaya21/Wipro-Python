f1 = open('code.png','rb')
f2 = open('photo.jpg','wb')

data = f1.read()
f2.write(data)
f1.close()
f2.close()
print('Done')