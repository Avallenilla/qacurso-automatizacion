import pytest
from utils.help import login_saucedemo, get_driver
from selenium import webdriver  
import sys
import os
sys.path.append(os.path.abspath(os.path.join(os.path.dirname(__file__),'..')))
from utils.help import login_saucedemo, get_driver


#Funciones
@pytest.fixture (scope="session")
def driver():
    #Configuracion para consultar a Selenium
    driver = get_driver()
    yield driver #le da al naveador el driver correspondiente
    driver.quit()


    #assert paa comparar si el valor que recibo del imput es el correcto
    #click al boton del login para el redirect a inventory.html debo hacer un assert que redirija a inventory.html
    #verificar el título de la pagina "Swag Labs" verficar si el nombre de la pagina es el correcto
def test_login(driver):
    login_saucedemo(driver)




#def test_catalogo():
    #precondicion haber realizado un login exitoso
    #verificar el titulo del html
    #comprobar si existen productos en la pagina (len()) mayor a 0
    #verificar elementos importantes de la pagina

#def test_carrito():
    #precondicion haber realizado un login exitoso
    #seleccionar un producto de la pagina yagreggar al carrito
    #el asset debería ser que la cantidad de productos en el carrito sea mayor a 0