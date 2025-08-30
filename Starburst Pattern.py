import matplotlib.pyplot as plt
import numpy as np

# Estilo do gráfico
plt.style.use("dark_background")

# Definição do tempo
t = np.linspace(0, 2 * np.pi, 1500)

# Equações paramétricas
x = np.cos(t) * (1 + 0.6 * np.cos(20 * t))
y = np.sin(t) * (1 + 0.6 * np.cos(20 * t))

# Gráfico de dispersão
plt.scatter(x, y, c=t, cmap="spring", s=2)

# Ajuste dos eixos e exibição
plt.axis("equal")
plt.show()
