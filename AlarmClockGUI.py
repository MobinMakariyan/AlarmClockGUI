# imports and global variables
import tkinter as tk
from tkinter import messagebox
from datetime import datetime

alarm_time = None

root = tk.Tk()
root.title("Alarm Clock")
root.resizable(width=False, height=False)
root.geometry("300x400")


# function for getting current time
def get_current_time():
    current_time = datetime.now()
    time_label.configure(text=current_time.strftime("%H:%M:%S"))
    compare_alarm_with_current_time(current_time)
    root.after(1000, get_current_time)


# function for set alarm timer
def set_alarm():
    global alarm_time
    current_time = datetime.now()
    alarm_time = current_time.replace(
        hour=int(hour_alarm_entry.get()),
        minute=int(minute_alarm_entry.get()),
        second=0,
        microsecond=0,
    )
    latest_alarm_label.configure(text=alarm_time.strftime("%H:%M:%S"))


# function for comparing time with alarm
def compare_alarm_with_current_time(current_time):
    global alarm_time
    if alarm_time is not None and current_time >= alarm_time:
        print("ring ring ring")
        messagebox.showinfo("showinfo", "Your Alarm has gone off")
        latest_alarm_label.configure(text="No Alarm has been set")
        alarm_time = None


# ui design

# text time
time_label = tk.Label(root, text="12:30:28", font=("", 35))
time_label.pack()

# text input hour
tk.Label(root, text="Hour").pack()
# input entry
hour_alarm_entry = tk.Entry(root)
hour_alarm_entry.pack()

# text input minute
tk.Label(root, text="Minute").pack()
# input entry
minute_alarm_entry = tk.Entry(root)
minute_alarm_entry.pack()

# button to set alarm
tk.Button(root, text="Set Alarm", command=set_alarm).pack()

# showing last alarm
latest_alarm_label = tk.Label(root, text="No Alarm has been set")
latest_alarm_label.pack()

# running application
get_current_time()
root.mainloop()
