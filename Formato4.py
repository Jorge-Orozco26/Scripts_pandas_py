import pandas as pd

# Ruta al archivo Excel
archivo = r"C:\Users\usuario\Desktop\Jorge\Informe de Gestión Anual 2024\UML ER 1.2.1 ESTD_EST_1_Pregrado_Grado.xlsx"

def procesar_matricula(nombre_hoja):
    df = pd.read_excel(archivo, sheet_name=nombre_hoja)
    
    # Limpiar espacios
    df['Sexo'] = df['Sexo'].astype(str).str.strip()
    df['Nivel_form'] = df['Nivel_form'].astype(str).str.strip()
    df['Modalidad'] = df['Modalidad'].astype(str).str.strip()
    
    # Filtrar por modalidad que contenga "Semipresencial"
    # y nivel que contenga "Licenciatura" o "Ingeniería"
    df_filtrado = df[
        df['Modalidad'].str.contains("Semipresencial", case=False, na=False) &
        (df['Nivel_form'].str.contains("Licenciatura", case=False, na=False) |
         df['Nivel_form'].str.contains("Ingeniería", case=False, na=False))
    ]
    
    # Agrupar por nivel y sexo
    conteo = df_filtrado.groupby(['Nivel_form', 'Sexo']).size().unstack(fill_value=0)
    
    # Asegurar columnas F y M
    if '1. Femenino' not in conteo.columns:
        conteo['1. Femenino'] = 0
    if '2. Masculino' not in conteo.columns:
        conteo['2. Masculino'] = 0
    
    # Renombrar
    conteo = conteo.rename(columns={'1. Femenino': 'F', '2. Masculino': 'M'})
    
    # Total
    conteo['T'] = conteo['F'] + conteo['M']
    
    return conteo.reset_index()

# Ejecutar para ambas hojas
primer_ingreso_matricula = procesar_matricula("Primer Ingreso 2024")
reingreso_matricula = procesar_matricula("Reingreso 2024")

print("\n--- Matricula Semipresencial (Nuevo Ingreso) ---")
print(primer_ingreso_matricula)

print("\n--- Matricula Semipresencial (Reingreso) ---")
print(reingreso_matricula)

