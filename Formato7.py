import pandas as pd

# Ruta del archivo base de datos
archivo = r"C:\Users\usuario\Desktop\Jorge\Informe de Gestión Anual 2024\UML ER 1.2.1 ESTD_EST_1_Pregrado_Grado.xlsx"

def filtrar_datos(df):
    """Filtra modalidad semipresencial."""
    df.columns = df.columns.str.strip()
    df['Modalidad'] = df['Modalidad'].astype(str).str.strip()
    df['Nivel_form'] = df['Nivel_form'].astype(str).str.strip()
    df['Área'] = df['Área'].astype(str).str.strip()
    df['Sexo'] = df['Sexo'].astype(str).str.strip()
    return df[df['Modalidad'].str.contains("Semipresencial", case=False, na=False)]

def contar_matricula_final(df):
    """Cuenta estudiantes con '1. Sí' en columnas CE, CF, CG, CH."""
    columnas_regimen = list(df.columns[82:86])  # CE=82, CF=83, CG=84, CH=85
    for col in columnas_regimen:
        df[col] = df[col].astype(str).str.strip().str.lower().str.replace("í", "i")
    condicion = (df[columnas_regimen] == "1. si").all(axis=1)
    return df[condicion]

def resumen_por_categoria(df, columna_categoria):
    """Agrupa por columna especificada y Sexo."""
    conteo = df.groupby([columna_categoria, 'Sexo']).size().unstack(fill_value=0)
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

# -----------------------
#     POR NIVEL_FORM
# -----------------------
pi_nivel = pi_filtrado[pi_filtrado['Nivel_form'].str.contains("Licenciatura|Ingeniería", case=False, na=False)]
re_nivel = re_filtrado[re_filtrado['Nivel_form'].str.contains("Licenciatura|Ingeniería", case=False, na=False)]

# 1. Primer ingreso inicial (Nivel_form)
primer_ingreso_inicial_nivel = resumen_por_categoria(pi_nivel, 'Nivel_form')

# 2. Matrícula inicial general (Nivel_form)
matricula_inicial_general_nivel = resumen_por_categoria(pd.concat([pi_nivel, re_nivel], ignore_index=True), 'Nivel_form')

# 3. Matrícula final de primer ingreso (Nivel_form)
pi_final_nivel = contar_matricula_final(pi_nivel)
primer_ingreso_final_nivel = resumen_por_categoria(pi_final_nivel, 'Nivel_form')

# 4. Matrícula final general (Nivel_form)
re_final_nivel = contar_matricula_final(re_nivel)
matricula_final_general_nivel = resumen_por_categoria(pd.concat([pi_final_nivel, re_final_nivel], ignore_index=True), 'Nivel_form')

# -----------------------
#     POR ÁREA
# -----------------------
# 1. Primer ingreso inicial (Área)
primer_ingreso_inicial_area = resumen_por_categoria(pi_filtrado, 'Área')

# 2. Matrícula inicial general (Área)
matricula_inicial_general_area = resumen_por_categoria(pd.concat([pi_filtrado, re_filtrado], ignore_index=True), 'Área')

# 3. Matrícula final de primer ingreso (Área)
pi_final_area = contar_matricula_final(pi_filtrado)
primer_ingreso_final_area = resumen_por_categoria(pi_final_area, 'Área')

# 4. Matrícula final general (Área)
re_final_area = contar_matricula_final(re_filtrado)
matricula_final_general_area = resumen_por_categoria(pd.concat([pi_final_area, re_final_area], ignore_index=True), 'Área')

# --- Mostrar resultados ---
print("\n--- NIVEL_FORM ---")
print("\nPrimer Ingreso Inicial:")
print(primer_ingreso_inicial_nivel)
print("\nMatrícula Inicial General:")
print(matricula_inicial_general_nivel)
print("\nMatrícula Final de Primer Ingreso:")
print(primer_ingreso_final_nivel)
print("\nMatrícula Final General:")
print(matricula_final_general_nivel)

print("\n--- ÁREA ---")
print("\nPrimer Ingreso Inicial:")
print(primer_ingreso_inicial_area)
print("\nMatrícula Inicial General:")
print(matricula_inicial_general_area)
print("\nMatrícula Final de Primer Ingreso:")
print(primer_ingreso_final_area)
print("\nMatrícula Final General:")
print(matricula_final_general_area)
