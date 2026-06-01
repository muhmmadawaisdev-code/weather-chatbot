# import requests
# def get_weather(city):
#     api_key="4d69205f94fe65b45670c737a0b8fb4d"
#     url=f"http://api.openweathermap.org/data/2.5/weather?q={city}&appid={api_key}&units=metric"
#     response=requests.get(url)
#     data=response.json()
#     temp=data["main"]["temp"]  #main has the quantitative values likr temp & humidity etc 
#     condition=data["weather"][0]["main"]  #weather is the qualitative like haze or rain etc 
#     desc=data["weather"][0]["description"]
#     humidity=data["main"]["humidity"]
    
#     return f"{city} weather is : {condition}, {temp}C, humidity:{humidity}%  "


   
    
# print(get_weather("tangi") ) 


#__agent___
from dotenv import load_dotenv
import os  
load_dotenv()
import requests
from groq import Groq
client=Groq(api_key=os.getenv("groq_api_key"))
weather_api_key=os.getenv("weather_api_key")
def get_weather(city):
    url=f"http://api.openweathermap.org/data/2.5/weather?q={city}&appid={weather_api_key}&units=metric"
    try:
        response=requests.get(url)
        data=response.json()
        temp=data["main"]["temp"]  #main has the quantitative values likr temp & humidity etc 
        condition=data["weather"][0]["main"]  #weather is the qualitative like haze or rain etc 
        humidity=data["main"]["humidity"]
        return f"{city } weather is : {condition} , {temp}C, {humidity}%"
    except Exception as e:
        return f"weather not found.....{e}"
def set_history(name):
        return [
            {"role":"system", 
            "content": f"""you are a helpful assistant, user name is{name},
            if user ask about weather then you give city name in [WEATHER:cityname] this format,
            example:[WEATHER:Lahore]"""}
        ]
def get_response(history):
    try:
        response=client.chat.completions.create(
            model="llama-3.3-70b-versatile",
            messages=history,
            temperature=0.7,
            max_tokens=200
        )
        return response.choices[0].message.content
    except Exception as e:
        return f"error_come......{e}"
def chat():
    name=input("enter your name")
    history=set_history(name)
    while True:
        user=input("enter your msg:")
        if user =="quit":
            break
        history.append({"role":"user","content":user})
        reply= get_response(history)

        if  "[WEATHER:" in reply:
            city=reply.split("[WEATHER:")[1].split("]")[0]
            weather_data=get_weather(city)
            history.append({"role":"assistant","content":reply})
            history.append({"role":"user","content":f"weather data:{weather_data}"})
            reply=get_response(history)
        history.append({"role":"assistant","content":reply})
        print(f"ai_:{reply}")
chat()


        


       

