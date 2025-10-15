import os
import csv
import pandas as pd

csv_file = "ventas_cliente.csv"
excel_file = "resumen_puntos.xlsx"

def compara():

    if not os.path.exists(csv_file):
        print(f"⚠️ No se encontró el archivo CSV: {csv_file}")
        return
    else:
        df = pd.read_csv(csv_file)
        # Exportar a Excel =======================================
        df.to_excel(excel_file, index=False, sheet_name="Ventas Cliente")

if __name__ == "__main__":                                                  #solo se ejecuta la funcion "def registro()" solo si el .py se ejecuta directamente
    #while True:
    compara()






