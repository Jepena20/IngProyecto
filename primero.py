from selenium import webdriver
from selenium.webdriver.common.by import By
from selenium.webdriver.chrome.service import Service
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC
from webdriver_manager.chrome import ChromeDriverManager
import time

# ---------------------------
# CONFIGURACIÓN DEL DRIVER
# ---------------------------
driver = webdriver.Chrome(service=Service(ChromeDriverManager().install()))
driver.maximize_window()

BASE_URL = "https://the-internet.herokuapp.com/login"

# ---------------------------
# FUNCIÓN PARA LIMPIAR CAMPOS
# ---------------------------
def limpiar_campos():
    """Limpia los campos de usuario y contraseña."""
    driver.find_element(By.ID, "username").clear()
    driver.find_element(By.ID, "password").clear()

# ---------------------------
# INICIO DE PRUEBAS
# ---------------------------
try:
    driver.get(BASE_URL)

    # Esperar a que cargue la página
    WebDriverWait(driver, 10).until(
        EC.presence_of_element_located((By.ID, "username"))
    )
    print("✅ Página cargada correctamente\n")

    # ---------------------------
    # TC07 - Validar título
    # ---------------------------
    print("--- TC07: Validar título de la página ---")
    if driver.title == "The Internet":
        print("✅ El título es correcto:", driver.title)
    else:
        print("❌ El título es incorrecto:", driver.title)

    # ---------------------------
    # TC08 - Validar campos visibles y habilitados
    # ---------------------------
    print("\n--- TC08: Validar campos visibles y habilitados ---")
    if driver.find_element(By.ID, "username").is_displayed() and driver.find_element(By.ID, "username").is_enabled():
        print("✅ Campo 'username' visible y habilitado")
    else:
        print("❌ Campo 'username' no disponible")

    if driver.find_element(By.ID, "password").is_displayed() and driver.find_element(By.ID, "password").is_enabled():
        print("✅ Campo 'password' visible y habilitado")
    else:
        print("❌ Campo 'password' no disponible")

    # ---------------------------
    # TC01 - Login exitoso
    # ---------------------------
    print("\n--- TC01: Login exitoso ---")
    limpiar_campos()
    driver.find_element(By.ID, "username").send_keys("tomsmith")
    driver.find_element(By.ID, "password").send_keys("SuperSecretPassword!")
    driver.find_element(By.CSS_SELECTOR, "button.radius").click()

    success_message = WebDriverWait(driver, 10).until(
        EC.presence_of_element_located((By.CSS_SELECTOR, ".flash.success"))
    ).text

    if "You logged into a secure area!" in success_message:
        print("✅ Login exitoso:", success_message)
    else:
        print("❌ Login falló:", success_message)

    # ---------------------------
    # TC05 - Logout
    # ---------------------------
    print("\n--- TC05: Logout ---")
    logout_button = WebDriverWait(driver, 10).until(
        EC.presence_of_element_located((By.CSS_SELECTOR, "a.button.secondary.radius"))
    )
    logout_button.click()

    # Esperar que vuelva a cargar el login
    WebDriverWait(driver, 10).until(
        EC.presence_of_element_located((By.ID, "username"))
    )

    # Validar que volvió a la página de login
    if driver.current_url == BASE_URL:
        print("✅ Logout correcto, regresó a la página de login")
    else:
        print("❌ Logout falló, URL actual:", driver.current_url)

    # ---------------------------
    # TC02 - Usuario incorrecto
    # ---------------------------
    print("\n--- TC02: Usuario incorrecto ---")
    limpiar_campos()
    driver.find_element(By.ID, "username").send_keys("usuario_invalido")
    driver.find_element(By.ID, "password").send_keys("SuperSecretPassword!")
    driver.find_element(By.CSS_SELECTOR, "button.radius").click()

    error_message = WebDriverWait(driver, 10).until(
        EC.presence_of_element_located((By.CSS_SELECTOR, ".flash.error"))
    ).text

    if "Your username is invalid!" in error_message:
        print("✅ Mensaje correcto:", error_message)
    else:
        print("❌ Mensaje incorrecto:", error_message)

    # ---------------------------
    # TC03 - Contraseña incorrecta
    # ---------------------------
    print("\n--- TC03: Contraseña incorrecta ---")
    limpiar_campos()
    driver.find_element(By.ID, "username").send_keys("tomsmith")
    driver.find_element(By.ID, "password").send_keys("password_invalido")
    driver.find_element(By.CSS_SELECTOR, "button.radius").click()

    error_message = WebDriverWait(driver, 10).until(
        EC.presence_of_element_located((By.CSS_SELECTOR, ".flash.error"))
    ).text

    if "Your password is invalid!" in error_message:
        print("✅ Mensaje correcto:", error_message)
    else:
        print("❌ Mensaje incorrecto:", error_message)

    # ---------------------------
    # TC04 - Campos vacíos
    # ---------------------------
    print("\n--- TC04: Campos vacíos ---")
    limpiar_campos()
    driver.find_element(By.CSS_SELECTOR, "button.radius").click()

    error_message = WebDriverWait(driver, 10).until(
        EC.presence_of_element_located((By.CSS_SELECTOR, ".flash.error"))
    ).text

    if "Your username is invalid!" in error_message:
        print("✅ Mensaje correcto para campos vacíos:", error_message)
    else:
        print("❌ Mensaje incorrecto para campos vacíos:", error_message)

    # ---------------------------
    # TC06 - Validar URL después de login
    # ---------------------------
    print("\n--- TC06: Validar URL después de login exitoso ---")
    limpiar_campos()
    driver.find_element(By.ID, "username").send_keys("tomsmith")
    driver.find_element(By.ID, "password").send_keys("SuperSecretPassword!")
    driver.find_element(By.CSS_SELECTOR, "button.radius").click()

    WebDriverWait(driver, 10).until(EC.url_contains("/secure"))
    current_url = driver.current_url

    if "/secure" in current_url:
        print("✅ URL correcta después de login:", current_url)
    else:
        print("❌ URL incorrecta después de login:", current_url)

except Exception as e:
    print("❌ Error inesperado durante las pruebas:", e)

finally:
    print("\nCerrando navegador...")
    time.sleep(2)
    driver.quit()
