import matplotlib.pyplot as plt
from scipy.stats import mannwhitneyu
import numpy as np

# separar grupos
grupo1 = dataset[dataset['cantidad_empleados'] == 1]['precio_venta']
grupo2 = dataset[dataset['cantidad_empleados'] == 2]['precio_venta']

# teste Mann-Whitney (unilateral)
stat, p_value = mannwhitneyu(grupo2, grupo1, alternative='greater')

# grafico
plt.figure(figsize=(8,5))

plt.boxplot([grupo1, grupo2], tick_labels=['1 empleado', '2 empleados'])

# diferentes colores
cores = ['#2b2b2b', '#6e6e6e']

# pontos
for i, grupo in enumerate([grupo1, grupo2]):
    x = np.random.normal(i+1, 0.04, size=len(grupo))
    plt.scatter(x, grupo, color=cores[i], alpha=0.4)

# mostrar resultado en el grafico
plt.text(1.5, max(dataset['precio_venta']) * 0.9,
         #f'U = {stat:.2f}\np = {p_value:.4f}',
         f'p = {p_value:.4f}',
         ha='center')

plt.title('Mann-Whitney U Test')
plt.ylabel('Precio')

# fondo transparente
plt.gca().set_facecolor('none')
plt.gcf().patch.set_alpha(0)

plt.show()