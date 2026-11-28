from tkinter import *
root = Tk()
root.title("Digital ATM Machine")
root.geometry('400x400')
detailinput_frame = Frame(master=root, relief=RIDGE, borderwidth=3)
Account_label = Label(detailinput_frame, text="Enter your account name", bg="black", fg="white", width=20)
password_label = Label(detailinput_frame, text="Enter your password", bg="black", fg="white", width=20)
Account_name = Entry(detailinput_frame)
password = Entry(detailinput_frame, show="#")
def confirm_pin():
    account_input = Account_name.get()
    password_input = password.get()
    message_box.delete(1.0, END)
    if Account_name == "" or password == "":
        message_box.insert(END, "Please enter both your account name AND password")
    else:
        greetings = f"Welcome {account_input}!, thank you for choosing Anayah's ATM for your cash-out today!" 
        message_box.insert(END, greetings)
message_box = Text(root, height=4, width=42, bg="black", fg="white") 
keypad_frame = Frame(master=root, relief=SUNKEN, borderwidth=4)  
numbers = [[1, 2, 3],
           [4, 5, 6],
           [7, 8, 9]
           ["ENTER", 0, "CLEAR"]
]
for i in range(4):
    keypad_frame.rowconfigure(i, weight=1, minsize=40)
    for j in range(3):
        keypad_frame.columnconfigure(i, weight=1, minsize=50)
        #creates a frame , the box for each no.
        cell = Frame(master=keypad_frame, relief=RAISED, borderwith=2)
        #puts that box in each row and column
        cell.grid(row=i , column=j)
        #puts a different no. label on each box
        number_label=Label(master=cell, text=numbers(i,j), bg="white", fg="black")
        #displays label on screen
        number_label.pack(padx=8, pady=8)
confirm_button = Button(root, text="Confirm pin", command=confirm_pin, bg="black", fg="white")
detailinput_frame.place(x=20, y=10)

