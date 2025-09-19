import pandas as pd

# Ruta al archivo base
archivo = r"C:\Users\usuario\Desktop\Jorge\Informe de Gestión Anual 2024\UML ER 1.2.1 ESTD_EST_1_Pregrado_Grado.xlsx"

def limpiar_datos(df):
    df.columns = df.columns.str.strip()
    df['Área'] = df['Área'].astype(str).str.strip()
    df['Sexo'] = df['Sexo'].astype(str).str.strip()
    return df

def resumen_area(df):
    conteo = df.groupby(['Área', 'Sexo']).size().unstack(fill_value=0)
    if '1. Femenino' not in conteo.columns:
        conteo['1. Femenino'] = 0
    if '2. Masculino' not in conteo.columns:
        conteo['2. Masculino'] = 0
    conteo = conteo.rename(columns={'1. Femenino': 'F', '2. Masculino': 'M'})
    conteo['T'] = conteo['F'] + conteo['M']
    conteo = conteo.reset_index()
    return conteo[['Área', 'F', 'M', 'T']]

# --- Cargar Primer Ingreso ---
pi = pd.read_excel(archivo, sheet_name="Primer Ingreso 2024")
pi = limpiar_datos(pi)
pi['Aprobado'] = pi['No_asig_repr'] == 0

# --- Cargar Reingreso ---
ri = pd.read_excel(archivo, sheet_name="Reingreso 2024")
ri = limpiar_datos(ri)
ri['Aprobado'] = ri['No_asig_repr'] == 0

# --- Unir ---
df_total = pd.concat([pi, ri], ignore_index=True)

# --- Matrícula inicial por área ---
matricula_inicial_area = resumen_area(df_total)

# --- Aprobados por área ---
aprobados_area = resumen_area(df_total[df_total['Aprobado']])

# --- Mostrar resultados ---
print("\n--- MATRÍCULA INICIAL POR ÁREA ---")
print(matricula_inicial_area)

print("\n--- APROBADOS POR ÁREA ---")
print(aprobados_area)
