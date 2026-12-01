# operasi komparasi

# setiap hasil dari operasi adalah  boolean

# >,<,>=,<=,==,!=,is,is not

a = 4
b =2

# lebih besar dari >
print("============= lebih besar dari (>)")
hasil=(a > 3)
print(a,'>',3,'=',hasil)
hasil=(b > 3)
print(b,'>',3,'=',hasil)
hasil=(b > 2)
print(b,'>',2,'=',hasil)

# kurang dari <
print("============= kurang dari (<)")
hasil=(a < 3)
print(a,'<',3,'=',hasil)
hasil=(b < 3)
print(b,'<',3,'=',hasil)
hasil=(b < 2)
print(b,'<',2,'=',hasil)

# lebih besar dari >=
print("============= lebih besar dari sama dengan (>=)")
hasil=(a >= 3)
print(a,'>=',3,'=',hasil)
hasil=(b >= 3)
print(b,'>=',3,'=',hasil)
hasil=(b >= 2)
print(b,'>=',2,'=',hasil)

# kurang dari <=
print("============= kurang dari sama dengan(<=)")
hasil=(a <= 3)
print(a,'<=',3,'=',hasil)
hasil=(b <= 3)
print(b,'<=',3,'=',hasil)
hasil=(b <= 2)
print(b,'<=',2,'=',hasil)

# sama dengn (==)
print('==========  sama dengan(==)')
hasil = a == 4
print(a,'==',4,'=')
hasil = b == 4
print(b,'==',4,'=')

# tidak sama dengn (!=)
print('========== tidak sama dengan(!=)')
hasil = a != 4
print(a,'!=',4,'=',hasil)
hasil = b != 4
print(b,'!=',4,'=',hasil)

# 'is' sebagai komparasi object identity (sama kek sama dengan)
x = 5
y = 5
print('nilai x =',x,'id = ',hex(id(x)))
print('nilai x =',y,'id = ',hex(id(y)))
hasil = x is y
print('x is x =',hasil)

# 'is not' sebagai komparasi object identity( sama kek tidak sama dengan)
x = 5
y = 5
print('nilai x =',x,'id = ',hex(id(x)))
print('nilai x =',y,'id = ',hex(id(y)))
hasil = x is not y
print('x is not x =',hasil)







