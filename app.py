
# ----------------------------------------------------------------------------------------------------------------
# Datos editables 

route = r'X:\Documentos\crochet' # Ruta de la carpeta donde van a ir los archivos

url = 'https://es.scribd.com/document/692768035/Minnion-Navidad-1' # Url para obtener los datos

# ----------------------------------------------------------------------------------------------------------------
import sys, os, requests
from bs4 import BeautifulSoup
# ----------------------------------------------------------------------------------------------------------------
# Verificar que la url dada, sea correcta

base_url = 'https://es.scribd.com/document/' # El formato de inicio que todas las url's ingresadas deben tener

give_url = url[0: len(base_url)] # El formato que el usuario ingreso

if base_url != give_url:
    print(f"""
        La url ingresada es incorrecta
        Verifique que su url tenga este formato y vuelva a intentarlo:
        {base_url}
        """)
    
    sys.exit()

# ----------------------------------------------------------------------------------------------------------------
# Crear carpeta donde iran los archivos

# 1. Establecer el nombre de la carpeta

# 1.1 Quitar la base de la url de la url ingresada
folder_name = url[len(base_url): len(url)]

# 1.1 Separar en una lista con base en "/"
folder_name_split = folder_name.split('/')

# 1.2 Invertir el orden de la lista
folder_name_split_invert = [folder_name_split[index] for index in range(len(folder_name_split) - 1, -1, -1)]

# 1.3 Unir los elementos de la list
folder_name = " ".join(folder_name_split_invert)


# 2. Verificar que este carpeta no se haya creado anteriormente
folder_route = os.path.join(route, folder_name)

if os.path.isdir(folder_route):
    print(f"""
        El nombre de la carpeta: 
        {folder_name}
        Ya existe
    """)
    
    #sys.exit()

# 3. Crear carpeta
#os.makedirs(folder_route)


# ------------------------------------------------------------------------------------------------------------------
# Obtener los elementos que van dentro de la carpeta

# 1. Obtener el html de la pagina

html = requests.get(url).text
soup = BeautifulSoup(html, 'html.parser')

print(soup)