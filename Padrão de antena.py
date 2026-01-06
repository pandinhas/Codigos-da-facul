import numpy as np
import matplotlib.pyplot as plt

# Vetor de theta de 0 a 2*pi
theta = np.linspace(0, 2*np.pi, 2000)

# Expressão de U_rel(θ) por partes
U = np.where(theta <= np.pi*2,
             (np.cos(np.pi/4*np.cos(theta))-np.cos(np.pi/4))/np.sin(theta),
             -np.cos(theta)/10)

# Gráfico polar
plt.figure(figsize=(8, 6))
ax = plt.subplot(111, polar=True)
ax.plot(theta, U, label=r'$U_{\text{rel}}(\theta)$')
ax.set_theta_zero_location('N')  # 0 rad apontando para cima
ax.set_theta_direction(-1)       # Sentido horário
ax.set_title('Padrão de radiação no plano E', va='bottom')
ax.legend(loc='lower right')
plt.show()
