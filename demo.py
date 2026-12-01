from tkinter import *
from tkinter import PhotoImage
from tkinter import ttk
import tkinter as tk
import json
import main
#files








def create_battle_frame(container):

    frame1 = tk.Frame(container)
    frame1.config(bg="white")
    frame1.columnconfigure(0, weight=1)
    frame1.columnconfigure(0, weight=3)


    pk1=ttk.Label(frame1,text='Your Party',width=50).grid(column=0, row=0)

    pk2=ttk.Label(frame1,text='Opponent Pokemon',width=50).grid(column=1, row=0)
    
    
    v1 = StringVar(frame1, "1")
    v2 = StringVar(frame1, "1")
    #your party

    

    values1 = {"" : "1",
          "RadioButton 2" : "2",
          "RadioButton 3" : "3",
          "RadioButton 4" : "4",
          "RadioButton 5" : "5",
          "RadioButton 6" : "6"}

    for (text, value) in values1.items():
        Radiobutton(frame1, text = text, variable = v1, 
                value = value, indicator = 0).grid(column=0)
    
    #opponent pokemon
    values2 = {"RadioButton 1" : "1",
          "RadioButton 2" : "2",
          "RadioButton 3" : "3",
          "RadioButton 4" : "4",
          "RadioButton 5" : "5",
          "RadioButton 6" : "6"}
    for (text, value) in values2.items():
        Radiobutton(frame1, text = text, variable = v2, 
                value = value, indicator = 0).grid(column=1)

    for widget in frame1.winfo_children():
        widget.grid(padx=4, pady=5)

    frame1.pack(pady=20, padx=20)  # Adding some padding around the frame
    
    return frame1
    
    

def create_main_window():
    root=Tk()
    root.title('Pokemon')



    battle_frame=create_battle_frame(root)
    battle_frame.grid(column=0, row=0)

    root.mainloop()

if __name__ == "__main__":
    create_main_window()




