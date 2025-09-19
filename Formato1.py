import pandas as pd

#la r es para evitar problemas con las barras invertidas en la ruta del archivo
archivo = r"C:\Users\usuario\Desktop\Jorge\Informe de Gestión Anual 2024\UML ER 1.2.1 ESTD_EST_1_Pregrado_Grado.xlsx"

#para procesar una hoja y devolver conteo por departamento y sexo
def procesar_hoja(nombre_hoja):
    df = pd.read_excel(archivo, sheet_name=nombre_hoja)
    conteo = df.groupby(['Dep_procedencia_Ni', 'Sexo']).size().unstack(fill_value=0)
    conteo = conteo.rename(columns={
        '1. Femenino': 'F',
        '2. Masculino': 'M'
    })
    conteo['T'] = conteo['F'] + conteo['M']
    return conteo.reset_index()


primer_ingreso = procesar_hoja("Primer Ingreso 2024")
reingreso = procesar_hoja("Reingreso 2024")


total_general = pd.concat([primer_ingreso, reingreso]) \
    .groupby('Dep_procedencia_Ni')[['F', 'M', 'T']] \
    .sum() \
    .reset_index()

#para ver por hojas separadas
print("\n--- Primer Ingreso 2024 ---")
print(primer_ingreso)

#print("\n--- Reingreso 2024 ---")
#print(reingreso)

print("\n--- TOTAL General (Primer Ingreso + Reingreso) ---")
print(total_general)

