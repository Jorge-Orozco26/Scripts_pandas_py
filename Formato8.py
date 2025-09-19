import pandas as pd

archivo = r"C:\Users\usuario\Desktop\Jorge\Informe de Gestión Anual 2024\UML ER 1.2.1 ESTD_EST_1_Pregrado_Grado.xlsx"

def filtrar_datos(df):
    df.columns = df.columns.str.strip()
    df['Modalidad'] = df['Modalidad'].astype(str).str.strip()
    df['Nivel_form'] = df['Nivel_form'].astype(str).str.strip()
    df['Área'] = df['Área'].astype(str).str.strip()
    df['Nombre_carrera4'] = df['Nombre_carrera4'].astype(str).str.strip()
    df['Sexo'] = df['Sexo'].astype(str).str.strip()
    return df[
        df['Modalidad'].str.contains("Semipresencial", case=False, na=False) &
        (df['Nivel_form'].str.contains("Licenciatura", case=False, na=False) |
         df['Nivel_form'].str.contains("Ingeniería", case=False, na=False))
    ]

def contar_matricula_final(df):
    columnas_regimen = list(df.columns[82:86])  # CE, CF, CG, CH
    for col in columnas_regimen:
        df[col] = df[col].astype(str).str.strip().str.lower().str.replace("í", "i")
    condicion = (df[columnas_regimen] == "1. si").all(axis=1)
    return df[condicion]

def resumen_detallado(df):
    conteo = df.groupby(['Nombre_carrera4', 'Nivel_form', 'Área', 'Sexo']).size().unstack(fill_value=0)
    if '1. Femenino' not in conteo.columns:
        conteo['1. Femenino'] = 0
    if '2. Masculino' not in conteo.columns:
        conteo['2. Masculino'] = 0
    conteo = conteo.rename(columns={'1. Femenino': 'F', '2. Masculino': 'M'})
    conteo['T'] = conteo['F'] + conteo['M']
    conteo = conteo.reset_index()
    return conteo[['Nombre_carrera4', 'Nivel_form', 'Área', 'F', 'M', 'T']]

# --- Cargar solo Primer Ingreso ---
primer_ingreso = pd.read_excel(archivo, sheet_name="Primer Ingreso 2024")

# --- Filtrar ---
pi_filtrado = filtrar_datos(primer_ingreso)

# --- MATRÍCULA INICIAL (PRIMER INGRESO) ---
matricula_inicial_primer_ingreso = resumen_detallado(pi_filtrado)

# --- MATRÍCULA FINAL (PRIMER INGRESO) ---
pi_final = contar_matricula_final(pi_filtrado)
matricula_final_primer_ingreso = resumen_detallado(pi_final)

# --- Mostrar resultados ---
print("\n--- MATRÍCULA INICIAL - PRIMER INGRESO ---")
print(matricula_inicial_primer_ingreso)

print("\n--- MATRÍCULA FINAL - PRIMER INGRESO ---")
print(matricula_final_primer_ingreso)

