from playwright.sync_api import sync_playwright
import time

# ---------------------------
# CONFIGURACIÓN DE PLAYWRIGHT
# ---------------------------
BASE_URL = "https://the-internet.herokuapp.com/login"

# ---------------------------
# FUNCIÓN PARA LIMPIAR CAMPOS
# ------------------------
def limpiar_campos(page):
    """Limpia los campos de usuario y contraseña."""
    page.fill("#username", "")
    page.fill("#password", "")

# ---------------------------
# INICIO DE PRUEBAS
# ---------------------------
with sync_playwright() as p:
    # Configurar el navegador
    browser = p.chromium.launch(headless=False)  # headless=False para ver el navegador
    context = browser.new_context(viewport={'width': 1366, 'height': 768})
    page = context.new_page()

    try:
        page.goto(BASE_URL)
        
        # Esperar a que cargue la página
        page.wait_for_selector("#username", timeout=10000)
        print("✅ Página cargada correctamente\n")

        # ---------------------------
        # TC07 - Validar título
        # ---------------------------
        print("--- TC07: Validar título de la página ---")
        title = page.title()
        if title == "The Internet":
            print("✅ El título es correcto:", title)
        else:
            print("❌ El título es incorrecto:", title)

        # ---------------------------
        # TC08 - Validar campos visibles y habilitados
        # ---------------------------
        print("\n--- TC08: Validar campos visibles y habilitados ---")
        username_field = page.query_selector("#username")
        if username_field and username_field.is_visible() and username_field.is_enabled():
            print("✅ Campo 'username' visible y habilitado")
        else:
            print("❌ Campo 'username' no disponible")

        password_field = page.query_selector("#password")
        if password_field and password_field.is_visible() and password_field.is_enabled():
            print("✅ Campo 'password' visible y habilitado")
        else:
            print("❌ Campo 'password' no disponible")

        # ---------------------------
        # TC01 - Login exitoso
        # ---------------------------
        print("\n--- TC01: Login exitoso ---")
        limpiar_campos(page)
        page.fill("#username", "tomsmith")
        page.fill("#password", "SuperSecretPassword!")
        page.click("button.radius")

        success_message = page.wait_for_selector(".flash.success", timeout=10000)
        success_text = success_message.text_content()

        if "You logged into a secure area!" in success_text:
            print("✅ Login exitoso:", success_text)
        else:
            print("❌ Login falló:", success_text)

        # ---------------------------
        # TC05 - Logout
        # ---------------------------
        print("\n--- TC05: Logout ---")
        logout_button = page.wait_for_selector("a.button.secondary.radius", timeout=10000)
        logout_button.click()

        # Esperar que vuelva a cargar el login
        page.wait_for_selector("#username", timeout=10000)

        # Validar que volvió a la página de login
        if page.url == BASE_URL:
            print("✅ Logout correcto, regresó a la página de login")
        else:
            print("❌ Logout falló, URL actual:", page.url)

        # ---------------------------
        # TC02 - Usuario incorrecto
        # ---------------------------
        print("\n--- TC02: Usuario incorrecto ---")
        limpiar_campos(page)
        page.fill("#username", "usuario_invalido")
        page.fill("#password", "SuperSecretPassword!")
        page.click("button.radius")

        error_message = page.wait_for_selector(".flash.error", timeout=10000)
        error_text = error_message.text_content()

        if "Your username is invalid!" in error_text:
            print("✅ Mensaje correcto:", error_text)
        else:
            print("❌ Mensaje incorrecto:", error_text)

        # ---------------------------
        # TC03 - Contraseña incorrecta
        # ---------------------------
        print("\n--- TC03: Contraseña incorrecta ---")
        limpiar_campos(page)
        page.fill("#username", "tomsmith")
        page.fill("#password", "password_invalido")
        page.click("button.radius")

        error_message = page.wait_for_selector(".flash.error", timeout=10000)
        error_text = error_message.text_content()

        if "Your password is invalid!" in error_text:
            print("✅ Mensaje correcto:", error_text)
        else:
            print("❌ Mensaje incorrecto:", error_text)

        # ---------------------------
        # TC04 - Campos vacíos
        # ---------------------------
        print("\n--- TC04: Campos vacíos ---")
        limpiar_campos(page)
        page.click("button.radius")

        error_message = page.wait_for_selector(".flash.error", timeout=10000)
        error_text = error_message.text_content()

        if "Your username is invalid!" in error_text:
            print("✅ Mensaje correcto para campos vacíos:", error_text)
        else:
            print("❌ Mensaje incorrecto para campos vacíos:", error_text)

        # ---------------------------
        # TC06 - Validar URL después de login
        # ---------------------------
        print("\n--- TC06: Validar URL después de login exitoso ---")
        limpiar_campos(page)
        page.fill("#username", "tomsmith")
        page.fill("#password", "SuperSecretPassword!")
        page.click("button.radius")

        page.wait_for_url("**/secure", timeout=10000)
        current_url = page.url

        if "/secure" in current_url:
            print("✅ URL correcta después de login:", current_url)
        else:
            print("❌ URL incorrecta después de login:", current_url)

    except Exception as e:
        print("❌ Error inesperado durante las pruebas:", e)

    finally:
        print("\nCerrando navegador...")
        time.sleep(2)
        browser.close()