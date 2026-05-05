import matplotlib.pyplot as plt
import numpy as np

y = dataset['precio_venta']

plt.figure(figsize=(6,4))

plt.boxplot(y)

# jitter
x = np.random.normal(1, 0.04, size=len(y))
plt.scatter(x, y, alpha=0.4)
plt.scatter(x, y, color='#333333', alpha=0.4)

plt.title('Distribuição de Preço de Venda')
plt.ylabel('Precio')

# fondo transparente
plt.gca().set_facecolor('none')
plt.gcf().patch.set_alpha(0)

plt.show()