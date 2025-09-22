import os
import xml.etree.ElementTree as ET
import pandas as pd

# Ruta donde se encuentran los archivos XML de informes DMARC
ruta = 'G:\Mi unidad\DMARC informes\XML'  # Reemplaza con la ruta correcta

# Crear un DataFrame para almacenar los datos
data = {'Archivo': [], 'Remitente': [], 'Destinatario': [], 'Estado_Autenticacion': []}

# Buscar archivos XML en la ruta especificada
archivos_xml = [f for f in os.listdir(ruta) if f.endswith('.xml')]

# Procesar cada archivo XML encontrado
for archivo_xml in archivos_xml:
    archivo_path = os.path.join(ruta, archivo_xml)
    tree = ET.parse(archivo_path)
    root = tree.getroot()
    
    # Inicializar datos para el archivo actual
    archivo_data = {'Archivo': archivo_xml, 'Remitente': "", 'Destinatario': "", 'Estado_Autenticacion': ""}
    
    # Iterar a través de los elementos XML y extraer datos relevantes
    for record in root.findall(".//feedback"):
        remitente = record.find("source_ip")
        destinatario = record.find("row/source_ip")
        estado_autenticacion = record.find("auth_results/dkim")
        
        # Verificar si los elementos existen antes de acceder a 'text'
        if remitente is not None and remitente.text is not None:
            archivo_data['Remitente'] = remitente.text
        
        if destinatario is not None and destinatario.text is not None:
            archivo_data['Destinatario'] = destinatario.text
        
        if estado_autenticacion is not None and estado_autenticacion.text is not None:
            archivo_data['Estado_Autenticacion'] = estado_autenticacion.text
    
    # Agregar datos al DataFrame
    data['Archivo'].append(archivo_data['Archivo'])
    data['Remitente'].append(archivo_data['Remitente'])
    data['Destinatario'].append(archivo_data['Destinatario'])
    data['Estado_Autenticacion'].append(archivo_data['Estado_Autenticacion'])

# Crear un DataFrame a partir de los datos
df = pd.DataFrame(data)

# Crear un archivo Excel y escribir los datos
with pd.ExcelWriter('informes_dmarc.xlsx') as writer:
    df.to_excel(writer, sheet_name='Datos_DMARC', index=False)

print("Datos consolidados en informes_dmarc.xlsx")