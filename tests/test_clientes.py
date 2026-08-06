from selenium.webdriver.common.by import By
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC
from selenium.webdriver.common.by import By
import time


URL_LOGIN = "http://127.0.0.1:5000/"
URL_CLIENTES = "http://127.0.0.1:5000/clientes"


def login(driver):

    driver.get(URL_LOGIN)

    driver.find_element(
        By.ID,
        "txtUsuario"
    ).send_keys("admin")


    driver.find_element(
        By.ID,
        "txtPassword"
    ).send_keys("1234")


    driver.find_element(
        By.ID,
        "btnLogin"
    ).click()


    WebDriverWait(driver,10).until(
        EC.url_contains("/inicio")
    )



def test_cargar_pagina_clientes(driver):

    login(driver)

    driver.get(URL_CLIENTES)

    titulo = driver.find_element(
        By.CLASS_NAME,
        "card-header"
    )

    assert "Registrar Cliente" in titulo.text



def test_registrar_cliente(driver):

    login(driver)

    driver.get(URL_CLIENTES)


    correo_unico = f"juan{int(time.time())}@gmail.com"


    driver.find_element(
        By.ID,
        "txtNombre"
    ).send_keys("Juan")


    driver.find_element(
        By.ID,
        "txtApellido"
    ).send_keys("Perez")


    driver.find_element(
        By.ID,
        "txtCorreo"
    ).send_keys(correo_unico)


    driver.find_element(
        By.ID,
        "txtTelefono"
    ).send_keys("8095555555")


    driver.find_element(
        By.ID,
        "btnGuardar"
    ).click()


    mensaje = WebDriverWait(driver,10).until(

        EC.presence_of_element_located(
            (By.ID,"mensajeSistema")
        )

    )

    


    mensaje_texto = mensaje.text.lower()


    assert (
        "guardado" in mensaje_texto
        or
        "registrado" in mensaje_texto
        or
        "correctamente" in mensaje_texto
    )

def test_busqueda_cliente(driver):

    login(driver)

    driver.get(URL_CLIENTES)

    driver.find_element(
        By.ID,
        "txtBuscar"
    ).send_keys("Juan")

    driver.find_element(
        By.ID,
        "btnBuscar"
    ).click()

    assert "Juan" in driver.page_source


def test_eliminar_cliente(driver):

    login(driver)

    driver.get(URL_CLIENTES)

    driver.find_elements(
        By.XPATH,
        "//a[contains(@id,'btnEliminar')]"
    )[0].click()

    driver.switch_to.alert.accept()

    WebDriverWait(driver,10).until(
        EC.url_contains("/clientes")
    )