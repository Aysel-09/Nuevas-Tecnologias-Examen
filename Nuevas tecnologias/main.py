import carga  #Carga los datos
import limpieza  #Limpia y corrige los datos
import persistencia  #Guarda informacion
import merge  #Une tablas o DataFrames
import analisis  #Analisa los datos finales

print("========== INICIO DEL PIPELINE ==========\n")
#El pipeline inicia
#\n genera un salto de linea

# 1. CARGA
df_gastos = carga.cargar_gastos()
df_categorias = carga.cargar_categorias()
#Se cargan los archivos de gastos y categorias

# 2. LIMPIEZA
df_gastos_limpio = limpieza.limpiar_gastos(df_gastos)
df_categorias_limpia = limpieza.limpiar_categorias(df_categorias)
#Se limpian los datos para corregir errores o valores vacios

# 3. PERSISTENCIA
persistencia.guardar_gastos_limpios(df_gastos_limpio)
persistencia.guardar_categorias_limpias(df_categorias_limpia)
#Se guardan los datos ya corregidos

# 4. MERGE
df_final = merge.merge()
#Se unen las tablas en un solo DataFrame

# 5. ANALISIS
analisis.analizar(df_final)
#Se realiza el análisis de los datos finales

#Muestra que el proceso terminó correctamente
print("========== FIN DEL PIPELINE ==========")