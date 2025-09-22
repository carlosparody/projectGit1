import os
import PyPDF2
from PyPDF2 import PdfReader, PdfWriter


def eliminar_paginas(ruta_carpeta, paginas):
    for nombre_archivo in os.listdir(ruta_carpeta):
        if nombre_archivo.endswith('.pdf'):
            ruta_archivo = os.path.join(ruta_carpeta, nombre_archivo)
            pdf = PdfReader(ruta_archivo)
            writer = PdfWriter()

            for numero_pagina in range(len(pdf.pages)):
                if numero_pagina+1 not in paginas:
                    pagina = pdf.pages[numero_pagina]
                    writer.add_page(pagina)

            with open(ruta_archivo, 'wb') as salida:
                writer.write(salida)

# Elimina las páginas 6, 8 y 10 de todos los pdf en la ruta especificada
eliminar_paginas('C:/Users/gesti/Downloads/Prueba', [6, 8, 10])
