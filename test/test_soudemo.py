import pytest
from selenium import webdriver  

#Funciones
@pytest.fixture
def driver():
    #Configuracion para consultar a Selenium

def test_login(driver):
    #assert paa comparar si el valor que recibo del imput es el correcto
    #click al boton del login para el redirect a inventory.html debo hacer un assert que redirija a inventory.html
    #verificar el título de la pagina "Swag Labs" verficar si el nombre de la pagina es el correcto

def test_catalogo():
    #precondicion haber realizado un login exitoso
    #verificar el titulo del html
    #comprobar si existen productos en la pagina (len()) mayor a 0
    #verificar elementos importantes de la pagina

def test_carrito():
    #precondicion haber realizado un login exitoso
    #seleccionar un producto de la pagina yagreggar al carrito
    #el asset debería ser que la cantidad de productos en el carrito sea mayor a 0