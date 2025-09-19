import pandas as pd


archivo = r"C:\Users\usuario\Desktop\Jorge\Informe de Gestión Anual 2024\UML ER 1.2.1 ESTD_EST_1_Pregrado_Grado.xlsx"

def conteo_becas(nombre_hoja):
    df = pd.read_excel(archivo, sheet_name=nombre_hoja)
    
    # Limpiar espacios
    df['Beca'] = df['Tipo_beca'].astype(str).str.strip()
    df['Sexo'] = df['Sexo'].astype(str).str.strip()
    
    # Filtrar solo los valores requeridos
    df_filtrado = df[df['Beca'].isin(['2. Arancel de colegiatura parcial', '5. Ninguna'])]
    
    # Agrupar por tipo de beca y sexo
    conteo = df_filtrado.groupby(['Beca', 'Sexo']).size().unstack(fill_value=0)
    
    # Asegurar columnas F y M
    if '1. Femenino' not in conteo.columns:
        conteo['1. Femenino'] = 0
    if '2. Masculino' not in conteo.columns:
        conteo['2. Masculino'] = 0
    
    # Renombrar
    conteo = conteo.rename(columns={'1. Femenino': 'F', '2. Masculino': 'M'})
    
    # Total por fila
    conteo['T'] = conteo['F'] + conteo['M']
    
    return conteo.reset_index()

# Resultados por hoja
becas_primer_ingreso = conteo_becas("Primer Ingreso 2024")
becas_reingreso = conteo_becas("Reingreso 2024")

# Total general sumando ambas hojas
becas_total_general = pd.concat([becas_primer_ingreso, becas_reingreso]) \
    .groupby('Beca')[['F', 'M', 'T']] \
    .sum() \
    .reset_index()

# Mostrar resultados
print("\n--- Becas (Nuevo Ingreso) ---")
print(becas_primer_ingreso)

print("\n--- Becas (Reingreso) ---")
print(becas_reingreso)

print("\n--- TOTAL General (Nuevo Ingreso + Reingreso) ---")
print(becas_total_general)

