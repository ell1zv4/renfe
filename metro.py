import http.server
import playwright
import http
import os
import pyperclip
from playwright.sync_api import sync_playwright
import re
from bs4 import BeautifulSoup
import datetime


def requesti(origin, destination):

    with sync_playwright() as p:
        fhour, shour, thour = '17:50', '17:54', '17:58'
        hour = datetime.datetime.now() #Para ver cuanto tiempo queda
        fdifference, sdifference, tdifference = str(hour.hour) + ":" + str(hour.minute), str(hour.hour) + ":" + str(hour.minute), str(hour.hour) + ":" + str(hour.minute)
        browser = p.chromium.launch(headless=True)
        page = browser.new_page()

        # Cargar la web
        page.goto(f"https://www.metrobilbao.eus/es/proximos-trenes?frmStn={origin}&toStn=BAR&d=03-12-2025", wait_until="networkidle")

        page.wait_for_timeout(2000)

        html = page.content()
        pyperclip.copy(html)

        #soup = BeautifulSoup(html, "html.parser")
        #spans = soup.find_all("span", class_="myApp-c272")
            
        #print(spans)
        browser.close()

        if "07:54" in html:
            print("True")

        #firstTrain = [origin, destination, fhour, fdifference]
        #secondTrain = [origin, destination, shour, sdifference]
        #thirdTrain = [origin, destination, thour, tdifference]

        firstTrain = {
            'origin' : origin,
            'destination': destination,
            'hour': fhour,
            'difference': fdifference
        }

        

        # Por tanto si que lo detecta, solo te falta poder parsearlo
        # y ademas de eso exportarlo en formato que sea accesible para 
        # el movil
        
        # Tienes que hacer tambien una aplicacion para movil que coja esos
        # datos y los refleje, osea el formato de la aplicacion es lo mas importante

        # Tienes que hacer tambien un filtro para el texto, eso es muy facil
        
        # Tienes que optimizarlo para que tarde menos
        
        # Tienes que crear una tarea cron que actualice los datos cada minuto y 
        # lo ponga en un archivo para que el servidor del la aplicacion movil
        # solo tenga que leer el archivo y no tener que hacer una llamada al servidor
        # que tarda un poco en responder

        # Buscar donde servir este servicio python 

# class="myApp-c272", dentro de eso coge el <span>


origin = input("Where are you?")
destination = input("\nWhere you want to go?")


#Make here a comprobation of the text, a filter
requesti(origin,destination)
