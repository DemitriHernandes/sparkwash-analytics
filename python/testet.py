import matplotlib.pyplot as plt
from scipy import stats
import numpy as np

# grupos separados
grupo1 = dataset[dataset['cantidad_empleados'] == 1]['precio_venta']
grupo2 = dataset[dataset['cantidad_empleados'] == 2]['precio_venta']

# teste t
t_stat, p_value = stats.ttest_ind(grupo2, grupo1, equal_var=False)

# medias
media1 = grupo1.mean()
media2 = grupo2.mean()

# gráfico
plt.figure(figsize=(8,5))

# boxplot
plt.boxplot([grupo1, grupo2], tick_labels=['1 empleado', '2 empleados'])

# diferentes colores
cores = ['#2b2b2b', '#6e6e6e']

# pontos (con jitter)
for i, grupo in enumerate([grupo1, grupo2]):
    x = np.random.normal(i+1, 0.04, size=len(grupo))
    plt.scatter(x, grupo, color=cores[i], alpha=0.4)

# título + resultado del teste
plt.title('Teste t: Resultado por Cantidad de Empleados')

# anotación con resultado
plt.text(1.5, max(dataset['precio_venta']) * 0.9,
         #f't = {t_stat:.2f}\np = {p_value:.4f}',
         f'p = {p_value:.4f}',
         ha='center')

plt.ylabel('Precio')

# fondo transparente
plt.gca().set_facecolor('none')
plt.gcf().patch.set_alpha(0)

plt.show()