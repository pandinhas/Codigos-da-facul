import matplotlib.pyplot as plt
import numpy as np

y = [180.85, 170.38, 172.79, 173.83]
n = [1.44, 3.60, 2.55, 2.17]

mediax = sum(n) / len(n)
mediay = sum(y) / len(y)

b1 = 0
b2 = 0

for i in range(len(n)):
    b1 += (n[i] - mediax) * (y[i] - mediay)
    b2 += (n[i] - mediax) ** 2

b = b1 / b2

a = mediay - b * mediax

print(f"a = {a:.4f}")
print(f"b = {b:.4f}")

# Opcional: Plotando a reta ajustada
x = np.linspace(0, 7, 100)
y_pred = np.zeros((x.size))
y_pred[x >= 0] = a + b * x

plt.scatter(n, y, color='red', label='Dados')
plt.plot(x, y_pred, color='blue',
         label=f'Ajuste Linear (a = {a:.3f}, b = {b:.3f})')
plt.xlabel('n')
plt.ylabel('y(m)')
plt.legend()
plt.xlim(0, 5.5)
plt.grid(True)
plt.show()
