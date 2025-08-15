from tkinter import *
from tkinter import ttk
import requests
from io import BytesIO
from PIL import Image, ImageTk

CITY_OPTIONS = [
    "Karachi", "Lahore", "Islamabad", "Faisalabad", "Rawalpindi",
    "Multan", "Hyderabad (PK)", "Peshawar", "Quetta", "Sialkot",
    "Mumbai", "Delhi", "Bangalore", "Kolkata", "Chennai",
    "Hyderabad (IN)", "Ahmedabad", "Pune", "Jaipur", "Lucknow"
]

API_KEY = "253682c0bd759acfb4255d4aa08c3dd7"

def fetch_weather():
    city = city_var.get()
    if not city:
        weather_label.config(text="Please select a city first.")
        return
    
    url = f"http://api.openweathermap.org/data/2.5/weather?q={city}&appid={API_KEY}"
    try:
        res = requests.get(url)
        res.raise_for_status()
        weather_data = res.json()

        temp_k = weather_data['main']['temp']
        humidity = weather_data['main']['humidity']
        condition = weather_data['weather'][0]['description'].title()
        wind_speed = weather_data['wind']['speed']
        pressure = weather_data['main']['pressure']
        country = weather_data['sys']['country']

        if unit_var.get() == "Celsius":
            temp_display = f"{temp_k - 273.15:.2f} °C"
        else:
            temp_display = f"{(temp_k - 273.15) * 9/5 + 32:.2f} °F"

        icon_code = weather_data['weather'][0]['icon']
        icon_url = f"http://openweathermap.org/img/wn/{icon_code}@2x.png"
        icon_res = requests.get(icon_url)
        img_data = Image.open(BytesIO(icon_res.content))
        img_tk = ImageTk.PhotoImage(img_data)
        icon_label.config(image=img_tk)
        icon_label.image = img_tk

        weather_label.config(
            text=f"{city}, {country}\nTemperature: {temp_display}\nHumidity: {humidity}%\n"
                 f"Condition: {condition}\nWind: {wind_speed} m/s\nPressure: {pressure} hPa"
        )
    except requests.exceptions.RequestException:
        weather_label.config(text="Error: Unable to connect to weather service.")
    except KeyError:
        weather_label.config(text="Error: Invalid data. Try another city.")

def filter_cities(event):
    query = event.widget.get()
    matches = [c for c in CITY_OPTIONS if query.lower() in c.lower()]
    update_listbox(matches)

def update_listbox(options):
    city_listbox.delete(0, END)
    for item in options:
        city_listbox.insert(END, item)

def select_city(event):
    chosen = city_listbox.get(ACTIVE)
    city_var.set(chosen)
    update_listbox([])

root = Tk()
root.title("Weather Dashboard")
root.geometry("500x450")
root.config(bg="#e6f2ff")

title_lbl = Label(root, text="Weather Dashboard", font=("Arial", 22, "bold"), bg="#e6f2ff")
title_lbl.pack(pady=10)

city_var = StringVar()
unit_var = StringVar(value="Celsius")

city_entry = ttk.Combobox(root, textvariable=city_var, values=CITY_OPTIONS, font=("Arial", 12))
city_entry.pack(pady=5)
city_entry.bind("<KeyRelease>", filter_cities)

city_listbox = Listbox(root, font=("Arial", 11), height=5)
city_listbox.pack()
city_listbox.bind("<<ListboxSelect>>", select_city)

unit_frame = Frame(root, bg="#e6f2ff")
unit_frame.pack(pady=5)
Label(unit_frame, text="Unit:", bg="#e6f2ff", font=("Arial", 10)).pack(side=LEFT)
ttk.Radiobutton(unit_frame, text="Celsius", variable=unit_var, value="Celsius").pack(side=LEFT)
ttk.Radiobutton(unit_frame, text="Fahrenheit", variable=unit_var, value="Fahrenheit").pack(side=LEFT)

Button(root, text="Get Weather", font=("Arial", 12, "bold"), bg="#3399ff", fg="white", command=fetch_weather).pack(pady=10)

icon_label = Label(root, bg="#e6f2ff")
icon_label.pack()

weather_label = Label(root, text="", font=("Arial", 12), bg="#e6f2ff", justify=LEFT)
weather_label.pack(pady=10)

root.mainloop()





