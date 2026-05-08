#Esta función guarda el DataFrame de gastos limpios
def guardar_gastos_limpios(df_gastos):
    df_gastos.to_csv('data/procesados/gastos_limpio.csv', index=False) #Convierte el DataFrame en un archivo CSV y lo guarda en la carpeta procesados
    #Y el index=False evita guardar la numeracion automatica de Pandas
    print(">> Gastos limpios guardados en data/procesados/gastos_limpio.csv") 

#Es lo mismo de la otra funcion, pero con el DataFrame de categorías limpias
def guardar_categorias_limpias(df_categorias):
    df_categorias.to_csv('data/procesados/categorias_limpio.csv', index=False)
    print(">> Categorias limpias guardadas en data/procesados/categorias_limpio.csv")
    ##Muestra un mensaje indicando que el archivo se guardo correctamente