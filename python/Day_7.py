# operasi boolean / logika

# not,or,and, dan xor

# NOT (kebalikan data awal)

print('====NOT====')
a = False
b = not a
print('data a =',a)
print('------- NOT')
print('data b =',b)

# OR = jika ada True maka True(true absolute)

print('====OR====')
a = False
b = False
c = a or b
print(a,'OR',b'=',c)

print('====OR====')
a = False
b = True
c = a or b
print(a,'OR',b'=',c)

print('====OR====')
a = True
b = False
c = a or b
print(a,'OR',b' =',c)

print('====OR====')
a = True
b = True
c = a or b
print(a,'OR',b' =',c)


# AND = jika ada False maka False

print('====AND====')
a = False
b = False
c = a and b
print(a,'AND',b'=',c)

print('====AND====')
a = False
b = True
c = a and b
print(a,'AND',b'=',c)

print('====AND====')
a = True
b = False
c = a and b
print(a,'AND',b' =',c)

print('====AND====')
a = True
b = True
c = a and b
print(a,'AND',b' =',c)

# XOR = jika beda maka True

print('====XOR====')
a = False
b = False
c = a ^ b
print(a,'XOR',b'=',c)

print('====XOR====')
a = False
b = True
c = a ^ b
print(a,'XOR',b'=',c)

print('====XOR====')
a = True
b = False
c = a ^ b
print(a,'XOR',b' =',c)

print('====XOR====')
a = True
b = True
c = a ^ b
print(a,'XOR',b' =',c)