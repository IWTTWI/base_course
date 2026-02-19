import numpy as np
from scipy.integrate import odeint
import matplotlib.pyplot as plt
import sympy as sym

#obrazec
def radio_function(m, t):
    dmdt = - k * m
    return dmdt

t = np.arange(0, 10**6)
m_0 = 10
k = 1.61 * 10**(-6)
solve_Bi = odeint(radio_function, m_0, t)
plt.plot(t, solve_Bi[:, 0], label='Распад Висмута 210')
plt.xlabel('Период распада, секунды')
plt.ylabel('Функция распада')
plt.title('Радиоактивный распад')
plt.legend()
plt.savefig('fig.png')

#1
def f(N, t):
    return k*N
k=1/15
m=5
N_t= odeint(f,m,t)
plt.plot(t, N_t[:,0], label='Bacily')
plt.savefig('fig2.png')

#3
def f(m,Fsopr,a_0,V_0):
    return a*t
V_0=0
w=float(input("Enter koff Fsopr: "))
Fsopr=(t*(V_0+1))**2
mw=w
