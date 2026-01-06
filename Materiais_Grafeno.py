import numpy as np
import matplotlib.pyplot as plt

# Constantes
c_onda = 1.55e-6           # comprimento de onda (m)
espessura = 0.34e-9        # espessura efetiva do grafeno (m)
T = 300                    # temperatura (K)
kb = 1.3806488e-23         # constante de Boltzmann (J/K)
Vf = 1e8                   # velocidade de Fermi (m/s)
mobilidade = 10000         # mobilidade (cm²/V·s)
e = 1.6e-19                # carga do elétron (C)
h = 6.62e-34               # constante de Planck (J·s)
hpi = h / (2 * np.pi)      # h-bar
omega = 2 * np.pi * 3e8 / c_onda   # frequência angular (rad/s)
Gama = 2e12                # taxa de relaxação (Hz)

# Condutividade do grafeno


def sigma(mi):
    sigma_intra = (1j * e**2 * kb * T) / (np.pi * hpi**2 * (omega + 2j * Gama)) * (
        (mi) / (kb * T) + 2 * np.log(np.exp(-mi / (kb * T)) + 1)
    )
    num = 2 * mi - (omega + 2j * Gama) * hpi
    den = 2 * mi + (omega + 2j * Gama) * hpi
    arg = np.array(num / den, dtype=complex)
    sigma_inter = (1j * e**2) / (4 * np.pi * hpi) * np.log(arg)
    return sigma_intra + sigma_inter


# Permissividade do vácuo
eps0 = 8.854187817e-12  # F/m

# Permissividade efetiva do grafeno


def epsilon_grafeno(mi):
    sigmaG = sigma(mi)
    return 1 + 1j * sigmaG / (omega * espessura * eps0)

# Índice de refração real e coeficiente de extinção


def n_grafeno(mi):
    eps = epsilon_grafeno(mi)
    eps_re = np.real(eps)
    eps_im = np.imag(eps)
    raiz = np.sqrt(eps_re**2 + eps_im**2)
    return np.sqrt((raiz + eps_re) / 2)


def k_grafeno(mi):
    eps = epsilon_grafeno(mi)
    eps_re = np.real(eps)
    eps_im = np.imag(eps)
    raiz = np.sqrt(eps_re**2 + eps_im**2)
    return np.sqrt((raiz - eps_re) / 2)


# Intervalo de mi (eV convertido em J)
mi_eV = np.linspace(0.1, 1, 10000)
mi_J = mi_eV * e

# Cálculos
n_vals = np.array([n_grafeno(mi) for mi in mi_J])
k_vals = np.array([k_grafeno(mi) for mi in mi_J])
eps_real = np.array([np.real(epsilon_grafeno(mi)) for mi in mi_J])
eps_imag = np.array([np.imag(epsilon_grafeno(mi)) for mi in mi_J])

# Plot
plt.figure(figsize=(12, 5))

plt.subplot(1, 2, 1)
plt.plot(mi_eV, n_vals, label='Real', color='red')
plt.plot(mi_eV, k_vals, label='Imaginário', color='black')
plt.xlabel('Nível de Fermi (eV)')
plt.ylabel('Índice de refração')
plt.title('Índice complexo do grafeno')
plt.grid(True)
plt.legend()

plt.subplot(1, 2, 2)
plt.plot(mi_eV, eps_real, label='Real', color='red')
plt.plot(mi_eV, eps_imag, label='Imaginário', color='black')
plt.xlabel('Nível de Fermi (eV)')
plt.ylabel('Permissividade')
plt.title('Permissividade efetiva do grafeno')
plt.grid(True)
plt.legend()

plt.tight_layout()
plt.show()
