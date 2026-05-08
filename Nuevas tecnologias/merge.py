#Se importa la librería Pandas para trabajar con DataFrames.
import pandas as pd

def merge(): #Esta funcion realizara la union entre los DataFrames de gastos y categorias
    #Aqui se cargan los archivos CSV ya limpiados
    df_gastos = pd.read_csv('data/procesados/gastos_limpio.csv')
    df_categorias = pd.read_csv('data/procesados/categorias_limpio.csv')

    # left join: solo los gastos que tengan categoria registrada
    df_gastos_categorias = df_gastos.merge(df_categorias, on='id_categoria', how='left')

    print(">> Merge realizado exitosamente")
    #Se muestra las primeras filas del DataFrame unido
    print(df_gastos_categorias.head())
    return df_gastos_categorias
    #La función devuelve el DataFrame final con toda la información unida