import math
import sympy as sym
#1
x, y = sym.symbols('x y')
print(sym.sin(x) + sym.log(10,x)==x)

print(2**x-sym.log(10,x)==sym.acos(x))
#2
a_s = (2,2)
a_e = (6,5)
b_s = (7,7)
b_e = (11,2)
a = (a_e[0]-a_s[0], a_e[1]-a_s[1])  
b = (b_e[0]-b_s[0], a_e[1]-b_s[1])
sum_ab = (a[0]+b[0], a[1]+b[1])
d_ab = (a[0]-b[0], a[1]-b[1])
d = a[0]*b[0] + a[1]*b[1]
n2_a = a[0]**2 + a[1]**2
n2_b = b[0]**2 + b[1]**2
n_a = math.sqrt(n2_a)
n_b = math.sqrt(n2_b)
cos_t = d /(n_a * n_b)
print("a =", a)
print("b =", b)
print("a+b =", sum_ab)
print("a-b =", d_ab)
print("a*b =", d)
print("|a|^2 =", n2_a, "|a| =", n_a)
print("|b|^2 =", n2_b, "b| =", n_b)
print("cos(t) =", cos_t)
