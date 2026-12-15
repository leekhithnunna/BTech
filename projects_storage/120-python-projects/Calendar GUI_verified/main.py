# Importing tkinter module
from tkinter import *
# Importing calendar module
import calendar

# Function to show calendar of the given year
def showCalendar():
    year = int(year_field.get())
    gui = Tk()
    gui.config(background='grey')
    gui.title("Calendar for the Year")
    gui.geometry("550x600")
    gui_content = calendar.calendar(year)
    calYear = Label(gui, text=gui_content, font="Consolas 10 bold")
    calYear.grid(row=5, column=1, padx=20)
    gui.mainloop()

# Main GUI setup
main_gui = Tk()
main_gui.config(background='grey')
main_gui.title("Calendar")
main_gui.geometry("250x150")

# Year label and field
year_label = Label(main_gui, text="Enter Year", bg='grey')
year_label.grid(row=1, column=1)

year_field = Entry(main_gui)
year_field.grid(row=2, column=1)

# Show Calendar button
show_button = Button(main_gui, text='Show Calendar', command=showCalendar)
show_button.grid(row=3, column=1)

main_gui.mainloop()
