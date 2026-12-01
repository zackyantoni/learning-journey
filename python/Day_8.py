# operator bitwise,operasi biner, binary
a = 9
b = 5 

# bitwise OR (|)
c = a | b
print('\n=====or=====')
print('nilai :',a,', binary :',format(a,'08b'))
print('nilai :',b,', binary :',format(b,'08b'))
print('--------------------- (|)')
print('nilai :',c,', binary :',format(c,'08b'))

# bitwise AND (&)
c = a & b
print('\n=====AND=====')
print('nilai :',a,', binary :',format(a,'08b'))
print('nilai :',b,', binary :',format(b,'08b'))
print('--------------------- (&)')
print('nilai :',c,', binary :',format(c,'08b'))

# bitwiswe XOR (^)
c = a ^ b
print('\n=====AND=====')
print('nilai :',a,', binary :',format(a,'08b'))
print('nilai :',b,', binary :',format(b,'08b'))
print('--------------------- (^)')
print('nilai :',c,', binary :',format(c,'08b'))

# bitwise NOT (~)
print('\n=====NOt=====')
print('nilai :',a,', binary :',format(a,'08b'))
print('--------------------- (~)')
print('nilai :',c,', binary :',format(c,'08b'))
print('--------------------- (^)')
d = 0b0000001001
e = 0b1111111111
print('nilai :',e^d,' , binary :',format(e^d,'08b'))

# shifting

# shift right (>>)
c = a >> 2
print('\n=====NOt=====')
print('nilai :',a,', binary :',format(a,'08b'))
print('--------------------- (~)')
print('nilai :',c,', binary :',format(c,'08b'))
print('--------------------- (^)')
d = 0b0000001001
e = 0b1111111111
print('nilai :',e^d,' , binary :',format(e^d,'08b'))

# shifting left (<<)
c = a << 2
print('\n=====NOt=====')
print('nilai :',a,', binary :',format(a,'08b'))
print('--------------------- (~)')
print('nilai :',c,', binary :',format(c,'08b'))
print('--------------------- (^)')
d = 0b0000001001
e = 0b1111111111
print('nilai :',e^d,' , binary :',format(e^d,'08b'))
