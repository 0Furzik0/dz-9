from bs4 import BeautifulSoup
import requests
r = requests.get("https://bank.gov.ua/ua/markets/exchangerates")
if r.status_code == 200:
    soup = BeautifulSoup(r.content, 'html.parser')
    soup_list = soup.find_all('td', attrs={'data-label': 'Офіційний курс'})
    text_val = soup_list[8].text
    float_val = float(text_val.replace(",", "."))
    a=float(input("Введеть суму в гривнях"))
    print(a/float_val,'$')