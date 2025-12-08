import pyperclip
from playwright.sync_api import sync_playwright
from bs4 import BeautifulSoup
import datetime

def requesti(origin, destination):
    with sync_playwright() as p:
        fhour, shour, thour = '17:50', '17:54', '17:58'
        now = datetime.datetime.now()
        fdifference = sdifference = tdifference = f"{now.hour}:{now.minute}"

        # Lanzamos Chromium de forma compatible con Render
        browser = p.chromium.launch(
            headless=True,
            args=["--no-sandbox", "--disable-setuid-sandbox"]
        )
        page = browser.new_page()

        # Cargar la web
        page.goto(
            f"https://www.metrobilbao.eus/es/proximos-trenes?frmStn=SES&toStn=BAR&d=03-12-2025",
            wait_until="networkidle"
        )

        page.wait_for_timeout(2000)

        html = page.content()
        pyperclip.copy(html)

        # Si quieres parsearlo:
        # soup = BeautifulSoup(html, "html.parser")
        # spans = soup.find_all("span", class_="myApp-c272")
        # print(spans)

        browser.close()

        if "17:10" in html:
            print("True")

        firstTrain = {
            'origin': origin,
            'destination': destination,
            'hour': fhour,
            'difference': fdifference
        }

        print(firstTrain)

# Aquí defines origen y destino
origin = 3  # input("Where are you?")
destination = 2  # input("Where you want to go?")

# Llamamos a la función
requesti(origin, destination)
