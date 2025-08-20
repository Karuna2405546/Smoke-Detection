import tkinter as tk
from tkinter import ttk
from tkinter import *
from PIL import Image,ImageTk
from tkinter.ttk import *

# Create the main application window
root = tk.Tk()
root.configure(background="whitesmoke")
root.title("Main")
w,h=root.winfo_screenwidth(),root.winfo_screenheight()
root.geometry("%dx%d+0+0"%(w,h))




def reg():
    from subprocess import call
    call(["python","registration.py"])
    
    
def log():
    from subprocess import call
    call(["python","login.py"])
    
    

    
    
    
lbl = tk.Label(root, text=" Smoke Detection System Using Deep Learning ",height=1,width=43, font=('Elephant', 35,' bold '),bg="white",fg="black")
lbl.place(x=1, y=15)


canvas0 = tk.Canvas(root,background="yellow",height=2,width=1500,borderwidth=0, highlightthickness=0)
canvas0.place(x=2,y=15)

canvas0 = tk.Canvas(root,background="yellow",height=2,width=1500,borderwidth=0, highlightthickness=0)
canvas0.place(x=2,y=80)


#Create a horizontal line by drawing a line on the Canvas
#line0 = canvas0.create_line(380, 20, 380, 120, fill="white", width=1)

# label = tk.Label(root, text='''PERSONALITY''' ,background="white",font=("Times New Roman",35))
# label.place(x=100,y=500)


# label01=tk.Label(root,text="CENTER",background="white",font=("Times New Roman",15),)
# label01.place(x=170,y=550)


              
              
# button2= tk.Button(root, text='''ABOUT US''' ,background="white",font=("Times New Roman",30),bd=0,command=about)
# button2.place(x=1000,y=500)

line01 = canvas0.create_line(860, 20, 860, 120, fill="White", width=1)


image_paths =[
              "img1.webp",
              # "202108-Sliders-06Corrections.png",
              # "202108-Sliders-05AttorneysInvestigative.png",
              # "202108-Sliders-03Government.png",
              # "202108-Sliders-02Poilice.png",
              # "202108-Sliders-01EyeDetect-branding.png"
              ]

image_label = tk.Label(root, height=500, width=1500,background="white")
image_label.place(x=0,y=150)

# Index to keep track of the current image
current_image_index = 0

canvas0 = tk.Canvas(root,background="yellow",height=45,width=1500,borderwidth=0, highlightthickness=0)
canvas0.place(x=2,y=650)

button1= tk.Button(root, text='''REGISTER''',background="white" ,font=("Times New Roman",30),bd=0,command=reg )
button1.place(x=0,y=400)



button4= tk.Button(root, text="LOG IN" ,background="white",font=("Times New Roman",30),bd=0,command=log)
button4.place(x=0,y=600)
# Function to update the image label
def update_image():
    global current_image_index
    # Open the next image
    webp_image = Image.open(image_paths[current_image_index])
    desired_width = 1500
    aspect_ratio = float(webp_image.height) / webp_image.width
    desired_height = int(aspect_ratio * desired_width)
    resized_image = webp_image.resize((desired_width, desired_height), Image.ANTIALIAS)
    converted_image = ImageTk.PhotoImage(resized_image)
     # Update the image label
    image_label.configure(image=converted_image)
    image_label.image = converted_image  # Keep a reference to avoid garbage collection
    # Increment the current image index, and loop back to the beginning if necessary
    current_image_index = (current_image_index + 1) % len(image_paths)
    
    # Schedule the next update after a certain delay (e.g., 2000ms or 2 seconds)
    root.after(2000, update_image)

update_image()
root.mainloop()