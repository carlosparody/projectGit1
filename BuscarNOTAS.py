import os
import PyPDF2

# Directorio en el que se encuentran los archivos PDF
directorio = 'G:/Mi unidad/BOLETINES/2024/IV'

# Palabra a buscar
palabra_buscar = 'N.A.'

# Recorre todos los archivos en el directorio
for archivo in os.listdir(directorio):
    if archivo.endswith('.pdf'):
        # Abre el archivo PDF
        with open(os.path.join(directorio, archivo), 'rb') as pdf_file:
            pdf_reader = PyPDF2.PdfReader(pdf_file)
            # Recorre todas las páginas del PDF
            for pagina in range(len(pdf_reader.pages)):
                # Extrae el texto de la página
                texto = pdf_reader.pages[pagina].extract_text()
                # Verifica si la palabra está en el texto
                if palabra_buscar in texto:
                    pdf_reader.stream.close()
                    # Cambia el nombre del archivo agregando "_N.A." al final
                    nuevo_nombre = archivo.replace('.pdf', '_N.A..pdf')
                    # Renombra el archivo
                    os.rename(os.path.join(directorio, archivo), os.path.join(directorio, nuevo_nombre))
                    break  # Sal del bucle cuando se encuentre la palabra en el archivo
