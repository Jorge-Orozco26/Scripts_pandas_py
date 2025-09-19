import pandas as pd
import re
import unicodedata

archivo = r"C:\Users\usuario\Desktop\Jorge\Informe de Gestión Anual 2024\UML ER 1.2.1 ESTD_EST_1_Pregrado_Grado.xlsx"

# Columnas de regímenes hasta el III
columnas_regimen = [
    'Matrícula_régimen_I',
    'Matrícula_régimen_II',
    'Matrícula_régimen_III'
]

# Normalizar texto
def normalize_for_check(x):
    if pd.isna(x):
        return ""
    s = str(x)
    s = unicodedata.normalize('NFKD', s).encode('ascii', 'ignore').decode('ascii')
    s = s.lower().strip()
    s = re.sub(r'[^0-9a-z\s]', ' ', s)
    s = re.sub(r'\s+', ' ', s).strip()
    return s

# Detectar "sí"
def is_yes_token(normed_text):
    return bool(re.search(r'\b1\b|\bsi\b', normed_text))

# Procesar cohortes y agrupar
def datos_cohorte(df, año_ingreso, dur_min, dur_max):
    for col in columnas_regimen:
        if col not in df.columns:
            df[col] = ""

    df = df.copy()
    df['Ingreso_Año'] = pd.to_numeric(df['Ingreso_Año'], errors='coerce')
    df['Duración_num'] = pd.to_numeric(df['Duración_carrera'], errors='coerce')

    coh = df[
        (df['Ingreso_Año'] == año_ingreso) &
        (df['Duración_num'] >= dur_min) &
        (df['Duración_num'] <= dur_max)
    ].copy()

    # Normalizar
    coh['Sexo'] = coh['Sexo'].astype(str).str.strip()
    coh['Nivel_form'] = coh['Nivel_form'].astype(str).str.strip()
    coh['Área'] = coh['Área'].astype(str).str.strip()
    coh['Nombre_carrera4'] = coh['Nombre_carrera4'].astype(str).str.strip()

    for col in columnas_regimen:
        coh[col] = coh[col].map(normalize_for_check)
        coh[f'_ok_{col}'] = coh[col].map(is_yes_token)

    # Matrícula inicial agrupada
    inicial = coh.groupby(['Nivel_form', 'Área', 'Nombre_carrera4', 'Sexo']).size().unstack(fill_value=0)
    inicial['T'] = inicial.sum(axis=1)

    # Matrícula final agrupada (regímenes I-III en "sí")
    ok_cols = [f'_ok_{c}' for c in columnas_regimen]
    coh_final = coh[coh[ok_cols].all(axis=1)]
    final = coh_final.groupby(['Nivel_form', 'Área', 'Nombre_carrera4', 'Sexo']).size().unstack(fill_value=0)
    final['T'] = final.sum(axis=1)

    return inicial.reset_index(), final.reset_index()

# Leer reingreso
df_reingreso = pd.read_excel(archivo, sheet_name="Reingreso 2024")

# Cohortes
cohortes_info = [
    ("Cohorte 4 años (2021)", 2021, 4.0, 4.25),
    ("Cohorte 4.5 años (2020)", 2020, 4.5, 4.75),
    ("Cohorte 5 años (2020)", 2020, 5.0, 5.5),
]

for nombre, año, dmin, dmax in cohortes_info:
    inicial, final = datos_cohorte(df_reingreso, año, dmin, dmax)
    print(f"\n=== {nombre} ===")
    print("\n--- MATRÍCULA INICIAL ---")
    print(inicial)
    print("\n--- MATRÍCULA FINAL ---")
    print(final)
