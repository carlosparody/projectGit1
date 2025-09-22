import os
import fitz  # PyMuPDF
import pandas as pd

# Directorio donde se encuentran tus archivos PDF
pdf_directory = "G:/Mi unidad/ICFES/2025/Citaciones"

# Lista para almacenar los datos extraídos de cada PDF
pdf_data = []

# Recorre todos los archivos en el directorio PDF
for filename in os.listdir(pdf_directory):
    if filename.endswith(".pdf"):
        # Crea la ruta completa del archivo PDF
        pdf_path = os.path.join(pdf_directory, filename)

        # Abre el archivo PDF usando PyMuPDF
        with fitz.open(pdf_path) as pdf:
            # Extrae el texto de todas las páginas
            full_text = ""
            for page in pdf:
                full_text += page.get_text()

            # Divide el texto en líneas
            lines = full_text.strip().split('\n')

            # Crea un diccionario donde cada clave es una columna (línea de texto)
            column_data = {f"Line {i+1}": [line] for i, line in enumerate(lines)}

            # Crea un DataFrame a partir del diccionario
            df = pd.DataFrame(column_data)

            # Agrega el nombre del archivo para referencia
            df["File Name"] = filename

            # Agrega el DataFrame a la lista de datos
            pdf_data.append(df)

# Concatena todos los DataFrames en uno solo
result_df = pd.concat(pdf_data, ignore_index=True)

# Guarda el DataFrame final en un archivo Excel
output_excel = "G:/Mi unidad/ICFES/2025/Citaciones/content.xlsx"
result_df.to_excel(output_excel, index=False)

print(f"Datos exportados a {output_excel}")
