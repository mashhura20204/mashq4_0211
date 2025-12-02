# mashq4_0211
#1- misol

kop  = lambda son:son * 5

res  = kop(20)
print(res)

#2 - misol

kop = lambda x,y: x * y
res = kop(3, 5)
print(res)
#3 - misol

juft_yoki_toq = lambda n: 'juft'if n % 2 == 0 else 'toq'
print(juft_yoki_toq(8))
print(juft_yoki_toq(5))

#4 - misol

katta = lambda x, y:x if x>y else y
print(katta(10, 7))
print(katta(3, 15))
#5 - misol

ism_uzun = lambda ism: True if  len(ism)>7 else False

print(ism_uzun("Abdulloh"))
print(ism_uzun("Tom"))
