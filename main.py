import pandas as pd
import os
import numpy as np

#Informacion general de la ubicacion de archivos 
DATA_PATH = "data"
OUTPUT_PATH = "output/base_unificada.xlsx"

#Creo un diccionario para identificar los nombres de las columnas que eventualmente hay parecidas a las que necesito
COLUMN_MAPPING = {
    "name": ["description", "product", "item", "name"],
    "reference": ["reference", "ref", "model", "sku", "item no"],
    "qty_ctn": ["qty/ctn", "qty per carton", "quantity", "ctn"],
    "cbm_ctn": ["cbm/ctn", "cbm", "volume", "m3"],
    "unit_price": ["unit price", "price", "usd", "fob"],
    "product_size":["Product size","size"]
}
#Creo una funcion para estandarizar las columnas con base en el diccionario
def standardize_columns(df):
    df.columns = df.columns.astype(str).str.lower().str.strip()

    new_df = pd.DataFrame()

    for standard_col, keywords in COLUMN_MAPPING.items():
        found_col = None
        for col in df.columns:
            if any(keyword in col for keyword in keywords):
                found_col = col
                break

        if found_col:
            new_df[standard_col] = df[found_col]
        else:
            new_df[standard_col] = np.nan

    return new_df
#Ahora proceso cada archivo
all_data = []

for file in os.listdir(DATA_PATH):
    if file.endswith(".xlsx"):
        print(f"Procesando: {file}")
        file_path = os.path.join(DATA_PATH, file)

        # 👇 CLAVE DEL ÉXITO
        df = pd.read_excel(file_path, header=9)

        standardized_df = standardize_columns(df)
        standardized_df["source_file"] = file

        all_data.append(standardized_df)

#Ahora unifico todo en base de datos 
final_df = pd.concat(all_data, ignore_index=True)

final_df.rename(columns={
    "name": "Name",
    "reference": "Reference",
    "qty_ctn": "QTY_CTN",
    "cbm_ctn": "CBM_CTN",
    "unit_price": "Unit_Price"
}, inplace=True)

final_df.to_excel(OUTPUT_PATH, index=False)

print("✅ Base de datos creada con éxito")