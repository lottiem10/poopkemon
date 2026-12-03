from tkinter import *
from tkinter import PhotoImage
from tkinter import ttk
import tkinter as tk
import json
#files
from PIL import ImageTk as itk

# Eosdryy ienn lau iinsteery nlul
# Ŵ8�I_�I�<��I_�I�<���'S�/*�J�(t
# Ŵ8� I_�I�<���'S��'S�/*�J�(t
# Ŵ8/*�J�(t/*
# Ŵ8�23I_�I�<���'S��J�(t





def create_battle_frame(container):

    frame1 = tk.Frame(container, width=500, height=250)
    frame1.config(bg="white")
    frame1.columnconfigure(0, weight=1)
    frame1.columnconfigure(0, weight=3)
    global background
    #image things
    background = tk.PhotoImage(file="place.gif") 
    bg=tk.PhotoImage(file="place.gif")

    ehealth=23
    health=100
    label = tk.Label(frame1, image=background, width=50, height=50).grid(column=0, row=1, ipady=40,ipadx=40, sticky=tk.W)
    label2 = tk.Label(frame1, image=background, width=50,height=50).grid(column=2, row=0, ipady=60,ipadx=60, sticky=tk.NE)

    healthb1=tk.Label(frame1,text=f"Charmander HP={ehealth}").grid(column=0,row=0, sticky=tk.NW, ipadx=30,ipady=30) #enemy healthbar
    healthb2=tk.Label(frame1,text=f"Pikachu HP={health}").grid(column=2,row=1, sticky=tk.E)



    for widget in frame1.winfo_children():
        widget.grid(padx=4, pady=5)
  # Adding some padding around the frame
    return frame1

def create_item_frame(container):

    frame2 = tk.Frame(container, width=500, height=100) 
    frame2.config(bg="green")
    frame2.columnconfigure(0, weight=1)
    frame2.columnconfigure(0, weight=3)
    
    

    for widget in frame2.winfo_children():
        widget.grid(padx=4, pady=5)

    #frame2.pack(pady=20, padx=20)  # Adding some padding around the frame (deciprecated)
    return frame2
    
def create_bag_frame(frame2, width=250, height=100):
    frame3 = tk.Frame(frame2)
    frame3.config(bg="green")
    frame3.columnconfigure(0, weight=1)
    frame3.columnconfigure(0, weight=3)
    label1=tk.Label(frame3,text="a wild crab appears").grid(column=0,row=0)


    return frame3

def create_main_window():
    root=Tk()
    root.title('Pokémon')


    
    battle_frame=create_battle_frame(root)
    battle_frame.grid(column=0, row=0)
    item_frame=create_item_frame(root)
    item_frame.grid(column=0, row=1)
    bag=create_bag_frame(item_frame)
    item_frame.grid_propagate(False)
    battle_frame.grid_propagate(False)
    root.mainloop()
    

if __name__ == "__main__":
    create_main_window()





