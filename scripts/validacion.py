import pandas as pd

def validar(df: pd.DataFrame, nombre_fuente: str, columnas_requeridas: set, col_clave: str):
    errores = []

    faltantes = columnas_requeridas - set(df.columns)
    if faltantes:
        errores.append(f"Faltan columnas requeridas: {faltantes}")

    if col_clave in df.columns:
        if df[col_clave].duplicated().any():
            dups = df[col_clave][df[col_clave].duplicated()].tolist()
            errores.append(f"Claves duplicadas detectadas en {col_clave}: {dups}")
        if df[col_clave].isnull().any():
            errores.append(f"Existen valores nulos en la clave {col_clave}")

    if errores:
        raise ValueError(f"FALLO DE DATOS [{nombre_fuente}]: {'; '.join(errores)}")

    print(f"Dataframe validado con éxito -> [{nombre_fuente}] ({len(df)} registros)")