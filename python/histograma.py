import matplotlib.pyplot as plt

grupo1 = dataset[dataset['cantidad_empleados'] == 1]['precio_venta']
grupo2 = dataset[dataset['cantidad_empleados'] == 2]['precio_venta']

fig, axes = plt.subplots(1, 2, figsize=(10,4))

# primero histograma
axes[0].hist(grupo1, bins=20, alpha=0.7, color='#2b2b2b')
axes[0].set_title('1 empleado')

# segundo histograma
axes[1].hist(grupo2, bins=20, alpha=0.7, color='#2b2b2b')
axes[1].set_title('2 empleados')

# eliminar fondo
for ax in axes:
    ax.set_facecolor('none')

# eliminar fondo de la figura
fig.patch.set_alpha(0)

plt.show()