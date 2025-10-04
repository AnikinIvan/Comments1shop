import flask
from .models import Product
import os
import dotenv
import requests


def render_catalog():
    list_products = Product.query.all()
    
    if flask.request.method == "POST":
        category = flask.request.form["category"]
        if category != "all":
            list_products = Product.query.filter_by(category = category)
    return flask.render_template('catalog.html', list_products = list_products)

#Шлях до env
PATH_ENV = os.path.abspath(os.path.join(__file__, "..", "..", ".env"))

#Завантаження змінних з env
dotenv.load_dotenv(dotenv_path=PATH_ENV)

#Змінна з посиланням на API монобанку
API_URL_MONOBANK = 'https://api.monobank.ua/api/merchant/invoice/create'

#Змінна TOKEN_MONOBANK
TOKEN_MONOBANK = os.environ['TOKEN_MONOBANK']


def create_payment():
    ''''''

    #Запит на отримання id продукту 
    product_id =flask.request.args.get(key='productId')
    #Змінна продукту та отримання його id
    product = Product.query.get(int(product_id))
    #Змінна ціна продукту
    price = int(product.price) * 100
    
    #Словник payload з ключами "кількість", "валюта", 
    payload= {
        "amount": price,#кількість
        "ccy": 980,#валюта
        "redirectUrl": "http://127.0.0.1:5000/"#сторінка перенаправлення
    }

    #словник з ключом "X-Token" який дорівнює TOKEN_MONOBANK
    headers = {"X-Token": TOKEN_MONOBANK}

    #змінна з результатом POST запросу на API_URL_MONOBANK
    response = requests.post(API_URL_MONOBANK, json = payload, headers = headers)

    #змінна з посиланням на сторінку оплати
    payment_form_url = response.json()["pageUrl"]

    #повернення редіректу
    return flask.redirect(payment_form_url)
