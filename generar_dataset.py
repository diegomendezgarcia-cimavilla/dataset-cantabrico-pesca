import pandas as pd
import numpy as np

# Fechas 20 años
fechas = pd.date_range("2005-01-01","2024-12-31")

np.random.seed(42)

df = pd.DataFrame()
df["fecha"] = fechas

df["mes"] = df["fecha"].dt.month
df["dia_año"] = df["fecha"].dt.dayofyear

# Temperatura del agua (patrón estacional)
df["temp_agua"] = 14 + 4*np.sin((df["dia_año"]-80)*2*np.pi/365) + np.random.normal(0,0.6,len(df))

# Oleaje
df["oleaje"] = np.random.gamma(2,1.1,len(df))

# Viento
df["viento"] = np.random.normal(15,4,len(df))

# Lluvia
df["lluvia"] = np.random.exponential(2,len(df))

# Presión
df["presion"] = np.random.normal(1015,5,len(df))

# Marea
df["coef_marea"] = np.random.randint(50,120,len(df))

# Fase lunar
df["fase_lunar"] = np.random.randint(0,29,len(df))

# Visibilidad agua
df["visibilidad_agua"] = np.where(df["oleaje"]>2,"turbia","limpia")

# Días desde temporal
df["dias_desde_temporal"] = np.random.randint(0,10,len(df))

# Temporada
df["temporada"] = np.where(df["mes"].isin([6,7,8]),"verano",
np.where(df["mes"].isin([9,10,11]),"otoño",
np.where(df["mes"].isin([12,1,2]),"invierno","primavera")))

# Vedas
df["veda_pulpo"] = df["mes"].isin([6,7])
df["veda_percebe"] = False
df["veda_lubina"] = False

# Capturas basadas en patrones pesqueros

df["captura_pulpo"] = np.where(
(df["temp_agua"]>16) &
(df["coef_marea"]>80) &
(df["visibilidad_agua"]=="turbia"),
np.random.gamma(2,7,len(df)),
np.random.gamma(0.5,2,len(df))
)

df["captura_lubina"] = np.where(
(df["oleaje"]>1) &
(df["oleaje"]<3),
np.random.gamma(2,4,len(df)),
np.random.gamma(0.5,1.5,len(df))
)

df["captura_percebe"] = np.where(
(df["coef_marea"]>90) &
(df["oleaje"]<2),
np.random.gamma(2,3,len(df)),
np.random.gamma(0.5,1,len(df))
)

df.to_csv("dataset_pesca_cantabrico.csv",index=False)

print("Dataset creado")
