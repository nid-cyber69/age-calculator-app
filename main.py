# Import necessary libraries
from tkinter import *

# Create Window
root = Tk()
root.title('Login App')
root.geometry('400x400')

# Create a frame to organize elements better
frame = Frame(master=root, height=200, width=360, bg="#d0efff")

# Add widgets
# Add Label
lbl1 = Label(frame, text="day", bg="#3895D3", fg='white', width=12)
lbl2 = Label(frame, text="month", bg="#3895D3", fg='white', width=12)
lbl3 = Label(frame, text="year", bg="#3895D3", fg='white', width=12)

# Use Entry Widget to create a text box for user to enter details
day_entry = Entry(frame)
month_entry = Entry(frame)
year_entry = Entry(frame)
user_year=int(year_entry.get())
age= 2025-user_year


# Function to display message
def display():
	
	message = "its been"+current_day+"years sincde you were born on"+day_entry+"th of"+month_entry
	
	textbox.insert(END, message)


# Textbox to display message
textbox = Text(bg="#BEBEBE", fg="black")

# Add Button, when pressed, message will be displayed
btn = Button(text="Create Account", command=display, bg="red")

# Arrange all widgets
frame.place(x=20, y=0)
lbl1.place(x=20, y=20)
day_entry.place(x=150, y=20)
lbl2.place(x=20, y=80)
month_entry.place(x=150, y=80)
lbl3.place(x=20, y=140)
year_entry.place(x=150, y=140)
btn.place(x=130, y=210)
textbox.place(y=250)

root.mainloop()
