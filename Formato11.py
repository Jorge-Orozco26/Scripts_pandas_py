import pandas as pd

# Ruta al archivo base
archivo = r"C:\Users\usuario\Desktop\Jorge\Informe de Gestión Anual 2024\UML ER 1.2.1 ESTD_EST_1_Pregrado_Grado.xlsx"

def limpiar_datos(df):
    df.columns = df.columns.str.strip()
    df['Nivel_form'] = df['Nivel_form'].astype(str).str.strip()
    df['Área'] = df['Área'].astype(str).str.strip()
    df['Nombre_carrera4'] = df['Nombre_carrera4'].astype(str).str.strip()
    df['Sexo'] = df['Sexo'].astype(str).str.strip()
    return df[
        (df['Nivel_form'].str.contains("Licenciatura", case=False, na=False) |
         df['Nivel_form'].str.contains("Ingeniería", case=False, na=False))
    ]

def resumen_carrera(df):
    conteo = df.groupby(['Nombre_carrera4', 'Nivel_form', 'Área', 'Sexo']).size().unstack(fill_value=0)
    if '1. Femenino' not in conteo.columns:
        conteo['1. Femenino'] = 0
    if '2. Masculino' not in conteo.columns:
        conteo['2. Masculino'] = 0
    conteo = conteo.rename(columns={'1. Femenino': 'F', '2. Masculino': 'M'})
    conteo['T'] = conteo['F'] + conteo['M']
    conteo = conteo.reset_index()
    return conteo[['Nombre_carrera4', 'Nivel_form', 'Área', 'F', 'M', 'T']]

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

# --- Matrícula inicial ---
matricula_inicial_carrera = resumen_carrera(df_total)

# --- Aprobados ---
aprobados_carrera = resumen_carrera(df_total[df_total['Aprobado']])

# --- Mostrar resultados ---
print("\n--- MATRÍCULA INICIAL POR CARRERA / NIVEL / ÁREA ---")
print(matricula_inicial_carrera)

print("\n--- APROBADOS POR CARRERA / NIVEL / ÁREA ---")
print(aprobados_carrera)
