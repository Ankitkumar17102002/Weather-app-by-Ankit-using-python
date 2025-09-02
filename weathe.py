from tkinter import *
from tkinter import ttk
import requests

# Function to get weather data
def get_weather():
    city_name = com.get()
    if city_name == "":
        w_lable1.config(text="N/A")
        wb_lable1.config(text="N/A")
        temp_lable1.config(text="N/A")
        per_lable1.config(text="N/A")
        return

    # API call
    api_key = "90d6b3c2653924a8456225d4b4c7ab21"
    url = f"https://api.openweathermap.org/data/2.5/weather?q={city_name}&appid={api_key}&units=metric"
    data = requests.get(url).json()

    if data.get("cod") != 200:
        w_lable1.config(text="Error")
        wb_lable1.config(text="Error")
        temp_lable1.config(text="Error")
        per_lable1.config(text="Error")
        return

    # Update values
    weather = data["weather"][0]["main"]
    description = data["weather"][0]["description"]
    temp = str(data["main"]["temp"]) + " °C"
    pressure = str(data["main"]["pressure"]) + " hPa"

    w_lable1.config(text=weather)
    wb_lable1.config(text=description)
    temp_lable1.config(text=temp)
    per_lable1.config(text=pressure)

# Main Window
win = Tk()
win.title("Weather App Created By Ankit")
win.config(bg="black")
win.geometry("500x570")

# Heading
name_lable = Label(win, text="Weather App Created By Ankit",
                   font=("Times New Roman", 20, "bold"),
                   bg="black", fg="red")
name_lable.place(x=25, y=50, height=50, width=450)

# Dropdown states
list_name = ["Andhra Pradesh","Arunachal Pradesh","Assam","Bihar","Chhattisgarh","Goa",
             "Gujarat","Haryana","Himachal Pradesh","Jammu and Kashmir","Jharkhand",
             "Karnataka","Kerala","Madhya Pradesh","Maharashtra","Manipur","Meghalaya",
             "Mizoram","Nagaland","Odisha","Punjab","Rajasthan","Sikkim","Tamil Nadu",
             "Telangana","Tripura","Uttar Pradesh","Uttarakhand","West Bengal",
             "Andaman and Nicobar Islands","Chandigarh","Dadra and Nagar Haveli",
             "Daman and Diu","Lakshadweep","Delhi","Puducherry"]

com = ttk.Combobox(win, values=list_name,
                   font=("Times New Roman", 14, "bold"))
com.place(x=25, y=120, height=50, width=450)

# Button
done_button = Button(win, text="Done", font=("Times New Roman", 20, "bold"),
                     bg="red", fg="white", command=get_weather)
done_button.place(y=190, height=50, width=100, x=200)

# Labels
w_lable = Label(win, text="Weather Climate", font=("Times New Roman", 18),
                bg="black", fg="red")
w_lable.place(x=25, y=260, height=50, width=210)
w_lable1 = Label(win, text="", font=("Times New Roman", 18),
                 bg="black", fg="white")
w_lable1.place(x=250, y=260, height=50, width=210)

wb_lable = Label(win, text="Weather Description", font=("Times New Roman", 16),
                 bg="black", fg="red")
wb_lable.place(x=25, y=330, height=50, width=210)
wb_lable1 = Label(win, text="", font=("Times New Roman", 16),
                  bg="black", fg="white")
wb_lable1.place(x=250, y=330, height=50, width=210)

temp_lable = Label(win, text="Temperature", font=("Times New Roman", 18),
                   bg="black", fg="red")
temp_lable.place(x=25, y=400, height=50, width=210)
temp_lable1 = Label(win, text="", font=("Times New Roman", 18),
                    bg="black", fg="white")
temp_lable1.place(x=250, y=400, height=50, width=210)

per_lable = Label(win, text="Pressure", font=("Times New Roman", 18),
                  bg="black", fg="red")
per_lable.place(x=25, y=470, height=50, width=210)
per_lable1 = Label(win, text="", font=("Times New Roman", 18),
                   bg="black", fg="white")
per_lable1.place(x=250, y=470, height=50, width=210)

win.mainloop()
