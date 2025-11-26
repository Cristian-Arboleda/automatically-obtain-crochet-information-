# Localiza el chrome para el archivo .exe
import os, sys

def get_playwright_dir():
    base = sys._MEIPASS if hasattr(sys, "_MEIPASS") else os.getcwd()
    return os.path.join(base, "playwright")

os.environ["PLAYWRIGHT_BROWSERS_PATH"] = get_playwright_dir()
# ----------------------------------------------------------------------------------------------------------------
import os, sys
from playwright.sync_api import sync_playwright
import tkinter as tk
from tkinter import filedialog

# ----------------------------------------------------------------------------------------------------------------
# Crear interfaz

# Crear ventena
window = tk.Tk()

# Titulo
window.title('Obtener patrones de crochet')
# Tamano 
window.geometry('700x200')

# Url ------------------------------------------------
url_container = tk.Frame(window)
url_container.pack(pady=10,)

tk.Label(url_container, text='URL: ').pack(side='left', pady=5, padx=10)

url_input = tk.Entry(url_container, width=80)
url_input.pack(side='left', pady=5)
url_input.insert(0, 'Url aqui')
# Obtener ruta de la carpeta principal

# Ruta de la carpeta

def select_folder():
    route = filedialog.askdirectory()
    select_folder_input.delete(0, tk.END)
    select_folder_input.insert(0, route)

select_folder_container = tk.Frame(window)
select_folder_container.pack(pady=10)

select_folder_btn = tk.Button(select_folder_container, text='Select Folder', command=select_folder)
select_folder_btn.pack(pady=5, side='left', padx=10)

select_folder_input = tk.Entry(select_folder_container, width=80)
select_folder_input.pack(pady=5)


# ----------------------------------------------------------------------------------------------------------------
# Crear carpeta donde iran los archivos

def create_file_folder():
    
    URL = url_input.get()
    ROUTE = select_folder_input.get()
    
    # Verificar que la url dada, sea correcta -------------------------------------------------------------------------
    base_url = 'https://es.scribd.com/document/' # El formato de inicio que todas las url's ingresadas deben tener
    
    base_url_entered = URL[0: len(base_url)] # El formato que el usuario ingreso
    
    if base_url != base_url_entered:
        print(f"""
            La url ingresada es incorrecta
            Verifique que su url tenga el siguiente formato y vuelva a intentarlo:
            {base_url}
            """)
        
        sys.exit()
    # 1. Establecer el nombre de la carpeta
    
    # 1.1 Quitar la base de la url de la url ingresada
    folder_name = URL[len(base_url): len(URL)]
    
    # 1.1 Separar en una lista con base en "/"
    folder_name_split = folder_name.split('/')
    
    # 1.2 Invertir el orden de la lista
    folder_name_split_invert = [folder_name_split[index] for index in range(len(folder_name_split) - 1, -1, -1)]
    
    # 1.3 Unir los elementos de la list
    folder_name = " ".join(folder_name_split_invert)
    
    
    # 2. Verificar que este carpeta no se haya creado anteriormente ----------------------------------------------------
    global folder_route
    folder_route = os.path.join(ROUTE, folder_name)
    
    if os.path.isdir(folder_route):
        print(f"""
            El nombre de la carpeta: 
            {folder_name}
            Ya existe
        """)
        
        sys.exit()

    # 3. Crear carpeta
    os.makedirs(folder_route)
    print(f'Carpeta donde van a ir las imagenes: {folder_route}')

# ----------------------------------------------------------------------------------------------------------------
# Obtener imagenes
def quitar_obstaculos(page):
    
    # Eliminar anuncios
    try:
        page.wait_for_selector(
            '.GridContainer-module_wrapper_7Rx6L-._3-Y4VY._12m6WX.GridContainer-module_extended_fiqt9l',
            timeout=1000,
        ).evaluate('el => el.remove()')
        print('Se han elminado anuncios')
    except:
        pass
    
    
    # Aceptar anuncios que tapan el contenido
    try:
        page.wait_for_selector(
            'button.ButtonCore-module_wrapper_MkTb9s.ButtonShared-module_common_k3DYge.ButtonShared-module_large_DzeAnG.PrimaryButton-module_wrapper_8xHGkW.PrimaryButton-module_default_ykhsdl.QIQslB',
            timeout=100
        ).click()
        print('Se han aceptado anuncios que tapan el contenido')
    except:
        pass


def obtain_images():
    with sync_playwright() as p:
        browser = p.chromium.launch(
            headless=True
        ).new_context(
            viewport={'width': 1000, 'height': 900}
        )
        
        # Crear pagina
        page = browser.new_page()
        
        # Ir a la pagina
        page.goto(url_input.get())
        
        # Cerrar cookies
        cookies = page.locator('button.osano-cm-accept-all.osano-cm-buttons__button.osano-cm-button.osano-cm-button--type_accept')
        cookies.wait_for(state='visible')
        cookies.click()
        print('Se han aceptado las cookies')
        
        #Pantalla completa
        full_screen_container = page.locator('.breakpoint_hide.m.atAndBelow')
        full_screen = full_screen_container.nth(1)
        full_screen.click()
        print('Se ha establecido la pantalla completa')
        
        # Obtener el numero de paginas totales
        total_pages_element = page.locator('span[data-e2e="total-pages"]').text_content()
        print(f'Se han obtenido el numero de paginas totales')
        
        # Limpiar numero de paginas totales
        total_pages = [_ for _ in total_pages_element if _ not in [' ', '/']]
        total_pages = int(''.join(total_pages))
        print(total_pages)
        
        # Eliminar menu que interfiere
        page.locator('._2V7k8l._1Flu7J._3VA8q4').evaluate("el => el.remove()")
        print('Se eliminno el menu principal')
        
        #Eliminar "titulos relacionados"
        page.locator('.GfPAgr._36icjH._3n1L8j').evaluate('el => el.remove()')
        print('Se han eliminado los titulos relacionados')
        
        for n_page in range(1, total_pages + 1):
            
            quitar_obstaculos(page=page)
            
            element = f'#outer_page_{n_page}'
            try:
                # Identificar elemento
                element_page = page.locator(element)
                element_page.wait_for(timeout=60000)# 60s
                
                # Desplazarse hasta el elemento
                element_page.scroll_into_view_if_needed()
            except:
                print(f'\n Error al obtener el elemento: {element} ')
                print('Continuar con el siguiente elemento')
                continue
            
            # Tomar captura del elemento
            screenshot_route = os.path.join(folder_route, f'{n_page}.png')
            element_page.screenshot(path = screenshot_route)
            print(f'Captura numero: {n_page}')
        print('Se han descargado todas las imagenes de la url')


# Iniciar scripts
def start_scripts():
    create_file_folder()
    obtain_images()

start = tk.Button(window, text='Start', command=start_scripts)
start.pack(pady=5)

# Mensaje de resultado del codigo
result_message = tk.Label(window, text='')
result_message.pack(pady=10)

def print_message(message):
    result_message.config(text=message)

window.mainloop()