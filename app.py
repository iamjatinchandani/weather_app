import streamlit as st
import requests
from dotenv import load_dotenv #import necessary things only else it will take lot of space in RAM so slow application
import os
load_dotenv()
st.set_page_config(page_title='Weather App',page_icon='🌥️')
API_KEY=os.getenv('WEATHER_API_KEY')
st.title('Weather App 🌥️')
st.write('Enter the city name and click the button to fetch weather data')
city=st.text_input('Enter the city name').strip()
API_URL=f"https://api.openweathermap.org/data/2.5/weather?q={city}&appid={API_KEY}&units=metric"
if(st.button('Fetch Weather Data')):
    response = requests.get(API_URL)
    if(response.status_code==200):
            data=response.json() #automatically converts the JSON data to dictionary
            st.success("Weather Data Fetched Successfully ")
            print(data)

            temperature=data['main']['temp']
            humidity=data['main']['humidity']
            wind_speed=data['wind']['speed']    
            weather=data['weather'][0]['main']
            name=data['name']
            country=data['sys']['country']

            st.subheader(f'Weather for {name},{country}')

            col1,col2=st.columns((2))
            col3,col4=st.columns((2))
            col1.metric('Temperature',f'🌡️{temperature}°C')
            col2.metric('humidity',f'💦{humidity}%')
            col3.metric('wind_speed',f'🍃{wind_speed}m/s')
            col4.metric('weather',f'🌥️{weather}')
    else:
          st.error('Invalid City name')
          
            
        