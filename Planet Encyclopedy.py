from tkinter import *
from PIL import ImageTk, Image
from tkinter import ttk

vent= Tk()
vent.geometry("500x500")
vent.title("Planet Encyclopedy :P")
vent.configure(background="#89AD74")

Mercury = ImageTk.PhotoImage(Image.open ('mercury.jpg'))
Venus = ImageTk.PhotoImage(Image.open ('venus.jpg'))
Earth = ImageTk.PhotoImage(Image.open ('earth.jpg'))



label_planet = Label(vent,text="planet: ", bg="lightblue")
label_planet_name = Label(vent,font=("courier",18, "bold" ),bg="lightblue")
label_planet_image = Label(vent,font="gold2",highlightthickness=5, borderwidth=2, relief=SOLID)
label_planet_gravity_radius = Label(vent,font=("castellar"), bg="lightblue")
label_planet_info = Label(vent,font=("courier",10,"bold"), bg="lightblue", wraplength=500)

planets = ["Mercury","Venus", "Earth"]
selectedval = StringVar()
dropdown = ttk.Combobox(vent,values = planets, textvariable=selectedval)

def PlanetInfo():
    planets = selectedval.get()
    if planets == "Mercury":
        label_planet_name['text'] = "Mercury"
        label_planet_image['image']= Mercury
        label_planet_gravity_radius['text'] = "Gravity : 3.7 m/s² \n Radius : 2,439.7 km"
        label_planet_info['text'] = " Mercury is the smallest planet in our solar system. It's just a little bigger than Earth's moon"
    elif planets == "Venus":
        label_planet_name['text'] = "Venus"
        label_planet_image['image']= Venus
        label_planet_gravity_radius['text'] = "Gravity : 8.87 m/s² \n Radius : 6,051.8 km"
        label_planet_info['text'] = "Venus is the brightest object in the sky after the Sun and the Moon, and sometimes looks like a bright star in the morning or evening sky."
    elif planets == "Earth":
        label_planet_name['text'] = "Earth"
        label_planet_image['image'] = Earth
        label_planet_gravity_radius['text'] = "Gravity : 9.807 m/s² \n Radius : 6,371 km"
        label_planet_info['text'] = "Earth is the only place in the known universe confirmed to host life and it's the only one known for sure to have liquid water on its surface"
        
        
dropdown.place(relx=0.5, rely=0.1, anchor=CENTER)
btn = Button(vent, text="Show Planet Info", command=PlanetInfo)
btn.place(relx=0.5, rely=0.18, anchor=CENTER)


label_planet.place(relx=0.2, rely=0.1, anchor=CENTER)
label_planet_name.place(relx=0.5, rely=0.25, anchor=CENTER)
label_planet_image.place(relx=0.5, rely=0.5, anchor=CENTER)
label_planet_gravity_radius.place(relx=0.5, rely=0.8, anchor=CENTER)
label_planet_info.place(relx=0.5, rely=0.9, anchor=CENTER)


vent.mainloop()