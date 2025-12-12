import pandas, selenium
from bs4 import BeautifulSoup
from selenium import webdriver
from selenium_stealth import stealth
import time



url = "https://case-battle.my/" 



def init_webdriver(): #создаем webdriver для того что бы эмулировать работу пользователя
    driver = webdriver.Chrome()
    stealth(driver,
    languages=["en-US", "en"],
    vendor="Google Inc.", 
    platform="Win32",
    webgl_vendor="Intel Inc.",
    renderer="Intel Iris OpenGL Engine",
    fix_hairline=True,
    run_on_insecure_origins=False)
    return driver


def scrolldown(driver, deep): #прокручиваем странницу вниз что бы прогрузить странницу
    for _ in range(deep):
        driver.execute_script('window.scrollBy(0, 50)')
        time.sleep(0.001) 


def get_page(): 
    driver = init_webdriver()
    driver.get(url)
    scrolldown(driver, 340)
    time.sleep(2)
    html = driver.page_source
    driver.quit()
    return html



def titlee(): #парсим основные ветки из которых будем брать данные
    html = get_page()
    data = BeautifulSoup(html, 'lxml')
    case = data.find_all("div", id = 'caseList')
    individual_cases = data.find_all("a")

    titls_price = [] #список для вывода
    for cases in individual_cases: #парсим все нужные объекты что бы вывести их в тг бота
        bad_title = cases.find("h3")
        bad_price = cases.find("span", class_=lambda x: x in ["__currency", "price-bcn"])
        bad_link = cases.get("href")
        if bad_link:
            link = "https://case-battle.my" + bad_link
        else:
            link = "Нет ссылки"
        classes = cases.get("class", [])
        if "top-leftStart-burst" in classes:
             status = "В продаже"
        else:
            status = "Закончился"
        if bad_title and bad_price:
                titls_price.append({
                "title": bad_title.text.strip(),
                "price": bad_price.text.strip(),
                "status": status,
                "link": link
                })
    return titls_price


#input("1") -- тестовая комманда что бы проверить парсер




