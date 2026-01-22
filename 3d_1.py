import numpy as np
import matplotlib.pyplot as plt
import mpl_toolkits.mplot3d.axes3d as plt3
fig = plt.figure(figsize=(15, 12))
plt.rcParams.update({'font.size': 10})
#a
axv1 = fig.add_subplot(200, projection='3d')
x = np.linspace(-2, 2, 40)
y = np.linspace(-2, 2, 40)
x, y = np.meshgrid(x, y)
z = x**2 + y**2
axv1.plot_surface(x, y, z, cmap='viridis', edgecolor='none')
axv1.set_title('Параболоид')
#b
axv2 = fig.add_subplot(222, projection='3d')
u = np.linspace(0, 2 * np.pi, 50)
v = np.linspace(-2, 2, 50)
u, v = np.meshgrid(u, v)
x = np.sqrt(1 + v**2) * np.cos(u)
y = np.sqrt(1 + v**2) * np.sin(u)
z = v
axv2.plot_surface(x, y, z, cmap='plasma', edgecolor='none')
axv2.set_title('Гиперболоид')
#v
axv3 = fig.add_subplot(223, projection='3d')
r = np.linspace(0, 2, 50)
theta = np.linspace(0, 2 * np.pi * 2, 50) 
r, theta = np.meshgrid(r, theta)
x = r * np.cos(theta)
y = r * np.sin(theta)
z = theta 
axv3.plot_surface(x, y, z, cmap='magma', edgecolor='none')
axv3.set_title('Геликоид')


#g
axv4 = fig.add_subplot(224, projection='3d')
r = np.linspace(0, 2, 50)
u = np.linspace(0, 2 * np.pi, 50)
r, u = np.meshgrid(r, u)
x = r * np.cos(u)
y = r * np.sin(u)
z = 2 * np.sin(2 * u) 
axv4.plot_surface(x, y, z, cmap='ocean', edgecolor='none')
axv4.set_title('Коноид')
plt.savefig('Коноид.png')