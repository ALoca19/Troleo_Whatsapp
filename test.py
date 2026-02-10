# Importaciones
from selenium import webdriver
from selenium.webdriver.chrome.service import Service
from selenium.webdriver.common.by import By
from selenium.webdriver.common.keys import Keys
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC
from webdriver_manager.chrome import ChromeDriverManager
import time
import os
import random
import datetime

# Configuracion del navegador
options = webdriver.ChromeOptions()

#cuando solo tienes un usuario de chrome, puedes usar el perfil por defecto, pero si tienes varios usuarios, es mejor crear un perfil específico para este proyecto
#options.add_argument("--user-data-dir=chrome-whatsapp")  # Permite mantener la sesión iniciada

# Ruta segura: dentro de tu carpeta actual
project_dir = os.path.abspath(os.getcwd())
perfil_path = os.path.join(project_dir, "perfil-bot-seguro")
print(f"Usando perfil en: {perfil_path}")

# Crea la carpeta si no existe
os.makedirs(perfil_path, exist_ok=True)

options.add_argument(f"--user-data-dir={perfil_path}")
options.add_argument("--no-sandbox")
options.add_argument("--disable-dev-shm-usage")
options.add_argument("--disable-gpu")
options.add_argument("--remote-debugging-port=9223")

driver = webdriver.Chrome(service=Service(ChromeDriverManager().install()), options=options) # Inicia el navegador con las opciones configuradas

# Abre WhatsApp Web
driver.get("https://web.whatsapp.com/")
print("Escanea el código QR para iniciar sesión en WhatsApp Web.")

#cONTACTO AL QUE SE LE ENVIARÁ EL MENSAJE
contacto = "Pedro XD"  # Cambia esto por el nombre del contacto o grupo al que quieres enviar el mensaje


# Lista de mensajes (como en JS)
mensajes = [
    "SHREK",
    "THE END",
    "Tercer mensaje de prueba",
    "JAJAJA te estoy trolleando desde Python!",
    "a mira creo no jalaba por los emojis",
    "que cosas no?",
    "por ahora todos los mensajes que te mando son de prueba",
    "luego te mando algo más serio"
]

hora_programada = "17:03"  # Cambia a tu hora (24h format)

# Función para calcular segundos hasta la hora
def segundos_hasta_hora(hora_str):
    ahora = datetime.datetime.now()
    hh, mm = map(int, hora_str.split(":"))
    target = ahora.replace(hour=hh, minute=mm, second=0, microsecond=0)
    if target < ahora:
        target += datetime.timedelta(days=1)
    return (target - ahora).total_seconds()

delay = segundos_hasta_hora(hora_programada)
print(f"Esperando hasta {hora_programada} ({delay/60:.1f} min)")

esperado = time.time() + delay
while time.time() < esperado:
    restantes = esperado - time.time()
    print(f"Quedan {restantes/60:.1f} minutos... durmiendo 60 seg")
    time.sleep(60)

print("¡Hora de enviar! Cargando chat...")

# Busca el contacto y haz clic en él
try:
    contacto_element = WebDriverWait(driver, 30).until(
        EC.presence_of_element_located((By.XPATH, f"//span[@title='{contacto}']"))
    )
    contacto_element.click()
except Exception as e:
    print(f"No se pudo encontrar el contacto '{contacto}'. Asegúrate de que el nombre sea correcto y que el contacto esté visible en la lista.")
    driver.quit()
    exit()

# Espera a que se cargue el cuadro de mensaje y envía el mensaje
try:
    

    for mensaje in mensajes:
        mensaje_box = WebDriverWait(driver, 30).until(
            EC.presence_of_element_located((By.XPATH, "//div[@contenteditable='true' and @data-tab='10']"))
        )
        mensaje_box.click()
        mensaje_box.send_keys(mensaje + Keys.ENTER)
        time.sleep(1+ random.random() * 2)  # Pequeña pausa entre mensajes
except Exception as e:
    print("No se pudo enviar el mensaje. Asegúrate de que el cuadro de mensaje esté visible y que el contacto esté seleccionado.")
    driver.quit()

    

# Espera un momento para asegurarse de que el mensaje se envíe antes de cerrar el navegador
time.sleep(5)



print("Mensaje enviado con éxito!")