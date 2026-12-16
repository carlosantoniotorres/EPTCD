import os
from twilio.rest import Client
from twilio_conf import TWILIO_ACCOUNT_SID, TWILIO_AUTH_TOKEN, PHONE_NUMBER, API_KEY_WAPI, APP_ACCOUNT_PAS, CORREO
import time
from requests import Request, Session
from requests.exceptions import (ConnectionError, Timeout, TooManyRedirects)
import json
import pandas as pd
import smtplib
from email.mime.text import MIMEText
import requests
from bs4 import BeautifulSoup
from tqdm import tqdm
from datetime import datetime



query = "Coacalco"
api_key = API_KEY_WAPI

url_clima = f"http://api.weatherapi.com/v1/forecast.json?key={api_key}&q={query}&days=1&aqi=no&alerts=no"



responde = requests.get(url_clima).json()
responde


responde.keys()
responde['forecast']['forecastday'][0].keys()
len(responde['forecast']['forecastday'][0]['hour'])
responde['forecast']['forecastday'][0]['hour'][1]['time'].split()[0] #Fecha
int(responde['forecast']['forecastday'][0]['hour'][1]['time'].split()[1].split(':')[0]) #Hora
responde['forecast']['forecastday'][0]['hour'][0]['condition']['text'] #condicion
responde['forecast']['forecastday'][0]['hour'][0]['temp_c'] #Temperatura    
responde['forecast']['forecastday'][0]['hour'][0]['will_it_rain'] 
responde['forecast']['forecastday'][0]['hour'][0]['chance_of_rain']
def get_forecast(responde,i):
    fecha = responde['forecast']['forecastday'][0]['hour'][i]['time'].split()[0] #Fecha
    hora = int(responde['forecast']['forecastday'][0]['hour'][i]['time'].split()[1].split(':')[0]) #Hora
    condicion = responde['forecast']['forecastday'][0]['hour'][i]['condition']['text'] #condicion
    tempe = responde['forecast']['forecastday'][0]['hour'][i]['temp_c'] #Temperatura  
    rain = responde['forecast']['forecastday'][0]['hour'][i]['will_it_rain'] 
    prob_rain = responde['forecast']['forecastday'][0]['hour'][i]['chance_of_rain']



    return fecha,hora,condicion,tempe,rain,prob_rain
datos = []

for i in tqdm(range(len(responde['forecast']['forecastday'][0]['hour'])), colour = 'green'):
    datos.append(get_forecast(responde,i))
    
datos[10]
col = ['Fecha','Hora','Condicion','Temperatura','Lluvia','Prob_Lluvia']

df = pd.DataFrame(datos,columns=col)
df_rain = df[(df['Lluvia']==1) & (df['Hora']>6) & (df['Hora']< 22)]
df_rain = df_rain[['Hora','Condicion']]
df_rain = df_rain.set_index('Hora')
'\nHola! \n\n\n El prononostico del tiempo hoy '+ df['Fecha'][0] + ' en ' + query +' es : \n\n\n' + str(df_rain)
mensaje = '\nHola! \n\n\n El pronostico de lluvia hoy '+ df['Fecha'][0] +' en ' + query +' es : \n\n\n' + str(df_rain)

correo = MIMEText(mensaje)
correo['Subject'] = 'Pronóstico de lluvia'
correo['From'] = CORREO
correo['To'] = 'antoniotorresj15@gmail.com'

server = smtplib.SMTP('smtp.gmail.com', 587)
server.starttls()
server.login(CORREO, APP_ACCOUNT_PAS)
server.send_message(correo)
server.quit()

print('Mensaje Enviado')