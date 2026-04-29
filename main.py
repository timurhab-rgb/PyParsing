import requests
from bs4 import BeautifulSoup
from time import sleep
import re

headers = {"user-agent":
               "Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/147.0.0.0 Safari/537.36"}


url = f'https://msk.sushi-mag.com'
response = requests.get(url, headers=headers)
soup = BeautifulSoup(response.text, 'lxml')
data = soup.find_all('li', class_= 'grid-item')

def download(ul):
    resp = requests.get(ul, stream=True)
    r = open("C:\\Users\\timur\\Python_Parsing\\image\\" + ul.split('/')[-1], 'wb')
    for v in resp.iter_content(1024*1024):
        r.write(v)
    r.close()

def get_product_list():
    for i in data:
        name = i.find('a', class_='home-menu-item').get('href')
        yield name

def get_product_link():
    for j in get_product_list():
        bem = requests.get(j, headers=headers)
        sou = BeautifulSoup(bem.text, 'lxml')
        dat = sou.find_all('li', class_='grid-item')

        for card in dat:
            m = card.find('a', class_='category-item-link').get('href')
            yield m

def get_product_info():
    for k in get_product_link():
        resp = requests.get(k, headers=headers)
        so = BeautifulSoup(resp.text, 'lxml')
        name = so.find('h1').text
        price = str(so.find('span', attrs={'data-price': True})['data-price']) + ' Руб'
        x = so.find('img', id='image')['src']
        download(x)




        yield name, price