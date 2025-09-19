import pandas as pd

# Ruta del archivo base de datos
archivo = r"C:\Users\usuario\Desktop\Jorge\Informe de Gestión Anual 2024\UML ER 1.2.1 ESTD_EST_1_Pregrado_Grado.xlsx"

def filtrar_datos(df):
    """Filtra modalidad semipresencial y nivel Licenciatura/Ingeniería."""
    df.columns = df.columns.str.strip()
    df['Modalidad'] = df['Modalidad'].astype(str).str.strip()
    df['Nivel_form'] = df['Nivel_form'].astype(str).str.strip()
    df['Sexo'] = df['Sexo'].astype(str).str.strip()
    return df[
        df['Modalidad'].str.contains("Semipresencial", case=False, na=False) &
        (df['Nivel_form'].str.contains("Licenciatura", case=False, na=False) |
         df['Nivel_form'].str.contains("Ingeniería", case=False, na=False))
    ]

def contar_matricula_final(df):
    """Cuenta estudiantes con '1. Sí' en columnas CE, CF, CG, CH."""
    columnas_regimen = list(df.columns[82:86])  # CE=82, CF=83, CG=84, CH=85
    for col in columnas_regimen:
        df[col] = df[col].astype(str).str.strip().str.lower().str.replace("í", "i")
    condicion = (df[columnas_regimen] == "1. si").all(axis=1)
    return df[condicion]

def resumen_por_categoria(df):
    """Agrupa por Nivel_form y Sexo."""
    conteo = df.groupby(['Nivel_form', 'Sexo']).size().unstack(fill_value=0)
    if '1. Femenino' not in conteo.columns:
        conteo['1. Femenino'] = 0
    if '2. Masculino' not in conteo.columns:
        conteo['2. Masculino'] = 0
    conteo = conteo.rename(columns={'1. Femenino': 'F', '2. Masculino': 'M'})
    conteo['T'] = conteo['F'] + conteo['M']
    return conteo.reset_index()

# --- Cargar hojas ---
primer_ingreso = pd.read_excel(archivo, sheet_name="Primer Ingreso 2024")
reingreso = pd.read_excel(archivo, sheet_name="Reingreso 2024")

# --- Filtrar ---
pi_filtrado = filtrar_datos(primer_ingreso)
re_filtrado = filtrar_datos(reingreso)

# --- 1. Primer ingreso inicial 
primer_ingreso_inicial = resumen_por_categoria(pi_filtrado)

# --- 2. Matrícula final de primer ingreso
pi_final_df = contar_matricula_final(pi_filtrado)
primer_ingreso_final = resumen_por_categoria(pi_final_df)

#matricula inicial general
matricula_inicial_general_df = pd.concat([pi_filtrado, re_filtrado], ignore_index=True)
matricula_inicial_general = resumen_por_categoria(matricula_inicial_general_df)


#matricula final general 
re_final_df = contar_matricula_final(re_filtrado)
matricula_final_general_df = pd.concat([pi_final_df, re_final_df], ignore_index=True)
matricula_final_general = resumen_por_categoria(matricula_final_general_df)

# --- Mostrar resultados ---
print("\n--- Primer Ingreso Inicial ---")
print(primer_ingreso_inicial)

print("\n--- Matrícula Final de Primer Ingreso ---")
print(primer_ingreso_final)

print("\n--- Matrícula Inicial General ---")
print(matricula_inicial_general)


print("\n--- Matrícula Final General ---")
print(matricula_final_general)

