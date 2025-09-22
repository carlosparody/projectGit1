import re
import os
import PyPDF2
import unidecode
from PyPDF2 import PdfReader
from unidecode import unidecode

# Ruta al directorio que contiene los archivos PDF que deseas renombrar
directorio = r'C:\Users\Isabella\Downloads\Parciales III\Primaria'

# Se crea una función para eliminar acentos
def eliminar_acentos(texto):
    resultado = re.sub(r'[áäâà]', 'a', texto)
    resultado = re.sub(r'[éëêè]', 'e', resultado)
    resultado = re.sub(r'[íïîì]', 'i', resultado)
    resultado = re.sub(r'[óöôò]', 'o', resultado)
    resultado = re.sub(r'[úüûù]', 'u', resultado)
    resultado = re.sub(r'[ÁÄÂÀ]', 'A', resultado)
    resultado = re.sub(r'[ÉËÊÈ]', 'E', resultado)
    resultado = re.sub(r'[ÍÏÎÌ]', 'I', resultado)
    resultado = re.sub(r'[ÓÖÔÒ]', 'O', resultado)
    resultado = re.sub(r'[ÚÜÛÙ]', 'U', resultado)
    # Elimina espacios antes de minúsculas
    resultado = re.sub(r'\s([a-z])', r'\1', resultado)
    return resultado

# Itera a través de los archivos en el directorio
for archivo in os.listdir(directorio):
    if archivo.endswith('.pdf'):
        # Abre el archivo PDF
        ruta_pdf = os.path.join(directorio, archivo)
        pdf = PyPDF2.PdfReader(open(ruta_pdf, 'rb'))
        
        # Lee el contenido de la primera página y cierra el archivo
        pagina = pdf.pages[0]
        texto = pagina.extract_text()             
        pdf.stream.close()
        print(texto)

        # Renombra el archivo empezando en la posición "\nTI " + 3 hasta la posición de la palabra "\nTI " + 14
        nuevo_nombre = texto[texto.find('Estudiante: ')+12:texto.find('Curso:')-1] + '.pdf'
        nuevo_nombre = eliminar_acentos(nuevo_nombre)

        # Ruta completa para el nuevo archivo
        nueva_ruta_pdf = os.path.join(directorio, nuevo_nombre)
        
        # Renombra el archivo
        os.rename(ruta_pdf, nueva_ruta_pdf)
