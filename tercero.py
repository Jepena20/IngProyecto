import asyncio
from pyppeteer import launch
import time

# ---------------------------
# CONFIGURACIÓN
# ---------------------------
BASE_URL = "https://the-internet.herokuapp.com/login"

# ---------------------------
# FUNCIÓN PARA LIMPIAR CAMPOS
# ---------------------------
async def limpiar_campos(page):
    """Limpia los campos de usuario y contraseña."""
    await page.evaluate('''() => {
        document.querySelector('#username').value = '';
        document.querySelector('#password').value = '';
    }''')

# ---------------------------
# INICIO DE PRUEBAS
# ---------------------------
async def main():
    browser = None
    try:
        # Configurar el navegador
        browser = await launch(
            headless=False, 
            defaultViewport={'width': 1366, 'height': 768},
            args=['--start-maximized']
        )
        page = await browser.newPage()

        await page.goto(BASE_URL)
        
        # Esperar a que cargue la página
        await page.waitForSelector('#username', timeout=10000)
        print("✅ Página cargada correctamente\n")

        # ---------------------------
        # TC07 - Validar título
        # ---------------------------
        print("--- TC07: Validar título de la página ---")
        title = await page.title()
        if title == "The Internet":
            print("✅ El título es correcto:", title)
        else:
            print("❌ El título es incorrecto:", title)

        # ---------------------------
        # TC08 - Validar campos visibles y habilitados
        # ---------------------------
        print("\n--- TC08: Validar campos visibles y habilitados ---")
        username_field = await page.querySelector('#username')
        if username_field:
            is_visible = await username_field.isVisible()
            is_enabled = await username_field.isEnabled()
            if is_visible and is_enabled:
                print("✅ Campo 'username' visible y habilitado")
            else:
                print("❌ Campo 'username' no disponible")
        else:
            print("❌ Campo 'username' no encontrado")

        password_field = await page.querySelector('#password')
        if password_field:
            is_visible = await password_field.isVisible()
            is_enabled = await password_field.isEnabled()
            if is_visible and is_enabled:
                print("✅ Campo 'password' visible y habilitado")
            else:
                print("❌ Campo 'password' no disponible")
        else:
            print("❌ Campo 'password' no encontrado")

        # ---------------------------
        # TC01 - Login exitoso
        # ---------------------------
        print("\n--- TC01: Login exitoso ---")
        await limpiar_campos(page)
        await page.type('#username', 'tomsmith')
        await page.type('#password', 'SuperSecretPassword!')
        await page.click('button.radius')

        await page.waitForSelector('.flash.success', timeout=10000)
        success_message = await page.querySelectorEval('.flash.success', '(el) => el.textContent')

        if "You logged into a secure area!" in success_message:
            print("✅ Login exitoso:", success_message.strip())
        else:
            print("❌ Login falló:", success_message.strip())

        # ---------------------------
        # TC05 - Logout
        # ---------------------------
        print("\n--- TC05: Logout ---")
        await page.waitForSelector('a.button.secondary.radius', timeout=10000)
        await page.click('a.button.secondary.radius')

        # Esperar que vuelva a cargar el login
        await page.waitForSelector('#username', timeout=10000)

        # Validar que volvió a la página de login
        current_url = page.url
        if current_url == BASE_URL:
            print("✅ Logout correcto, regresó a la página de login")
        else:
            print("❌ Logout falló, URL actual:", current_url)

        # ---------------------------
        # TC02 - Usuario incorrecto
        # ---------------------------
        print("\n--- TC02: Usuario incorrecto ---")
        await limpiar_campos(page)
        await page.type('#username', 'usuario_invalido')
        await page.type('#password', 'SuperSecretPassword!')
        await page.click('button.radius')

        await page.waitForSelector('.flash.error', timeout=10000)
        error_message = await page.querySelectorEval('.flash.error', '(el) => el.textContent')

        if "Your username is invalid!" in error_message:
            print("✅ Mensaje correcto:", error_message.strip())
        else:
            print("❌ Mensaje incorrecto:", error_message.strip())

        # ---------------------------
        # TC03 - Contraseña incorrecta
        # ---------------------------
        print("\n--- TC03: Contraseña incorrecta ---")
        await limpiar_campos(page)
        await page.type('#username', 'tomsmith')
        await page.type('#password', 'password_invalido')
        await page.click('button.radius')

        await page.waitForSelector('.flash.error', timeout=10000)
        error_message = await page.querySelectorEval('.flash.error', '(el) => el.textContent')

        if "Your password is invalid!" in error_message:
            print("✅ Mensaje correcto:", error_message.strip())
        else:
            print("❌ Mensaje incorrecto:", error_message.strip())

        # ---------------------------
        # TC04 - Campos vacíos
        # ---------------------------
        print("\n--- TC04: Campos vacíos ---")
        await limpiar_campos(page)
        await page.click('button.radius')

        await page.waitForSelector('.flash.error', timeout=10000)
        error_message = await page.querySelectorEval('.flash.error', '(el) => el.textContent')

        if "Your username is invalid!" in error_message:
            print("✅ Mensaje correcto para campos vacíos:", error_message.strip())
        else:
            print("❌ Mensaje incorrecto para campos vacíos:", error_message.strip())

        # ---------------------------
        # TC06 - Validar URL después de login
        # ---------------------------
        print("\n--- TC06: Validar URL después de login exitoso ---")
        await limpiar_campos(page)
        await page.type('#username', 'tomsmith')
        await page.type('#password', 'SuperSecretPassword!')
        await page.click('button.radius')

        await page.waitForNavigation(timeout=10000)
        current_url = page.url

        if "/secure" in current_url:
            print("✅ URL correcta después de login:", current_url)
        else:
            print("❌ URL incorrecta después de login:", current_url)

    except Exception as e:
        print("❌ Error inesperado durante las pruebas:", e)
        import traceback
        traceback.print_exc()

    finally:
        print("\nCerrando navegador...")
        await asyncio.sleep(2)
        if browser:
            await browser.close()

# Ejecutar las pruebas
if __name__ == "__main__":
    asyncio.get_event_loop().run_until_complete(main())