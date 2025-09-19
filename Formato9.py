import pandas as pd

# Ruta al archivo base
archivo = r"C:\Users\usuario\Desktop\Jorge\Informe de Gestión Anual 2024\UML ER 1.2.1 ESTD_EST_1_Pregrado_Grado.xlsx"

def procesar_hoja(sheet_name):
    df = pd.read_excel(archivo, sheet_name=sheet_name)
    df = df[df['Nivel_form'].isin(['2. Licenciatura', '5. Ingeniería'])]
    df['Aprobado'] = df['No_asig_repr'] == 0
    return df

# Unir primer ingreso y reingreso
df_pi = procesar_hoja("Primer Ingreso 2024")
df_ri = procesar_hoja("Reingreso 2024")
df_total = pd.concat([df_pi, df_ri], ignore_index=True)

# Lista de niveles a mostrar en orden
niveles = ['2. Licenciatura', '5. Ingeniería']

for nivel in niveles:
    print(f"\n--- {nivel} ---")
    df_nivel = df_total[df_total['Nivel_form'] == nivel]
    resumen = df_nivel.groupby('Sexo').agg(
        Matricula_Inicial=('Sexo', 'count'),
        Aprobados=('Aprobado', 'sum')
    ).reset_index()
    print(resumen.to_string(index=False))
# Mostrar resumen de matrícula inicial y aprobados por sexo
print("\n--- Resumen General ---")
resumen = df_total.groupby('Sexo').agg(
    Matricula_Inicial=('Sexo', 'count'),
    Aprobados=('Aprobado', 'sum')
).reset_index()