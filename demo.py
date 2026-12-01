from tkinter import *
from tkinter import PhotoImage
from tkinter import ttk
import tkinter as tk
import json
#files
from PIL import ImageTk as itk






def create_battle_frame(container):

    frame1 = tk.Frame(container)
    frame1.config(bg="white")
    frame1.columnconfigure(0, weight=1)
    frame1.columnconfigure(0, weight=3)
    global background
    #image things
    background = tk.PhotoImage(file="place.gif")
    bg=tk.PhotoImage(file="place.gif")


    

    label = tk.Label(frame1, image=background).grid(column=0, row=0)
    label1=tk.Label(frame1,text="").grid(column=1,row=0)
    label2 = tk.Label(frame1, image=background).grid(column=2, row=1)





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





