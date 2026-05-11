import scipy.stats as stats
import math
import numpy as np
import seaborn as sns
import matplotlib.pyplot as plt
import pandas as pd

print('''La librería "PANDAS" es una librería construída sobre la librería "NUMPY" que además de manejar arrays 
de "NUMPY" maneja otro tipo de objetos como Series o cómo Dataframes que son Tablas y pueden servirnos 
en este ejercicio.
      
Vamos a calcular un Test de Hipótesis para una media poblacional donde lo que se afirma es que el tiempo 
que los chicos de 3 a 5 años dedican a vrla Televisión cada semana es en promedio 22 horas. 
Entonces queremos probar la Hipótesis tomando una muestra y obteniendo la Media y el Desvío Estándar 
y verificar si la afirmación es realmente cierta utilizando un nivel de significancia (alpha) del 5% 
(alpha=0.05).

Entonces vamos a plantear un "Uo" y un "Ua", oséa un "Ho" y un "Ha" con un Uo=22 y Ua>22.

El comando "Z_critico = stats.norm.ppf(alpha)" recibe como parámetro un valor para "alpha" y devuelve 
el valor de "Z" cuya probabilidad acumulada es ese "alpha".
''')

# Vamos a definir las variables de la muestra
media_muestral = 25
media_Ho = 22
sd = 6
n = 64

# Vamos a construir el estadístico que vamos a usar del Test de Hipótesis
z = (media_muestral-media_Ho)/(sd/math.sqrt(n))
print("Estadístico del test: ",z)

# Voy a definir el nivel de significancia o alpha
alpha = 0.05
print("Nivel de significancia del test: ",alpha)

# Ahora vamos a calcular le Probabilidad de obtener un valor de 4 o más extremos para un "Z", dado que "Z" 
# tiene distribución normal de 0,1. Entonces sería calcular: P(Z>=4) = 1-P(Z<4)
probabilidad_z_mayorigual_a_4 = 1-stats.norm.cdf(z)
print("La probabilidad de que Z sea mayor o igual a 4 es de: ",probabilidad_z_mayorigual_a_4)
print('''
Esto significa que si "Ho" es verdadera, es muy baja la probabilidad de encontrar un valor de 4 que corresponda 
a la media muestral de 25 o más. Al ser P(Z>=4) > alpha entonces se rechaza "Ho".

Podemos llegar a esta misma conclusión de otra forma, por ejemplo si calculamos los valores 
que definen la región de rechazo y graficamos.
''')

# Vamos a definir el nivel de significancia o alpha
alpha = 1-0.05

# Vamos a definir un "Z" crítico
z_critico = stats.norm.ppf(alpha)
z_critico

# Vamos a definir los valores críticos del intervalo de confianza
critical_value = z_critico

# Hacemos el gráfico de la Distribución Normal
samples = 100
x_plot = np.linspace(-5,5,samples)
y_plot = stats.norm.pdf(x_plot,0.1)
plt.plot(x_plot,y_plot)

# Vamos a graficar la región crítica
x_crit = np.linspace(critical_value,5,samples)
y_crit = stats.norm.pdf(x_crit,0,1)
plt.fill_between(x_crit,y_crit,alpha=.5)

# Vamos a graficar el "Z_score"
plt.plot([z,z],[0,stats.norm.pdf(z)])
plt.legend(['Z crítico','Z score'])
plt.show()