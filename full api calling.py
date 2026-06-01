import requests
def get_weather(city):
    url=f"https://wttr.in/{city}?format=j1"
    response=requests.get(url)
    if response.status_code!=200:
        return "city not found"
    data=response.json()
    
    current= data["current_condition"][0]
    temp_c=current["temp_C"]
    feels_like=current["FeelsLikeC"]
    humidity=current["humidity"]
    description=current["weatherDesc"][0]["value"]
    wind=current["windspeedKmph"]
    report=f"""city:{city.upper()}
temp_c:{temp_c}C
humidity:{humidity}%
wind:{wind}km/h  
condition:{description}"""
    return report\
    
def weather_agent():
    while True:
        city = input("enter city:")
        if city.lower()=="quite":
            print("agent off")
        if city.strip()=="":
            print("city name write")
            continue
        print("\n weater fetch ......")
        result=get_weather(city)
        print(result)


weather_agent()
