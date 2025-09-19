import pandas as pd


archivo = r"C:\Users\usuario\Desktop\Jorge\Informe de Gestión Anual 2024\UML ER 1.2.1 ESTD_EST_1_Pregrado_Grado.xlsx"


def procesar_por_etnia(nombre_hoja):
    df = pd.read_excel(archivo, sheet_name=nombre_hoja)
    conteo = df.groupby(['Etnia', 'Sexo']).size().unstack(fill_value=0)
    conteo = conteo.rename(columns={
        '1. Femenino': 'F',
        '2. Masculino': 'M'
    })
    conteo['T'] = conteo['F'] + conteo['M']
    return conteo.reset_index()


primer_ingreso_etnia = procesar_por_etnia("Primer Ingreso 2024")
reingreso_etnia = procesar_por_etnia("Reingreso 2024")


total_etnia_general = pd.concat([primer_ingreso_etnia, reingreso_etnia]) \
    .groupby('Etnia')[['F', 'M', 'T']] \
    .sum() \
    .reset_index()


print("\n--- Primer Ingreso 2024 por Etnia ---")
print(primer_ingreso_etnia)

#print("\n--- Reingreso 2024 por Etnia ---")
#print(reingreso_etnia)

#rint("\n--- TOTAL General por Etnia (Primer Ingreso + Reingreso) ---")
#print(total_etnia_general)


