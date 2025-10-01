from tkinter import *
from tkinter import messagebox
import random
import pyperclip
import json
# ---------------------------- PASSWORD GENERATOR ------------------------------- #
#Password Generator Project


def generate()  :

    letters = ['a', 'b', 'c', 'd', 'e', 'f', 'g', 'h', 'i', 'j', 'k', 'l', 'm', 'n',
               'o', 'p', 'q', 'r', 's', 't', 'u', 'v', 'w', 'x', 'y', 'z',
               'A', 'B', 'C', 'D', 'E', 'F', 'G', 'H', 'I', 'J', 'K', 'L', 'M', 'N',
               'O', 'P', 'Q', 'R', 'S', 'T', 'U', 'V', 'W', 'X', 'Y', 'Z']

    numbers = ['0', '1', '2', '3', '4', '5', '6', '7', '8', '9']
    symbols = ['!', '#', '$', '%', '&', '(', ')', '*', '+']

    # Randomly decide how many of each
    nr_letters = random.randint(8, 10)
    nr_symbols = random.randint(2, 4)
    nr_numbers = random.randint(2, 4)

    # Create password parts using random.choice
    password_letters = [random.choice(letters) for _ in range(nr_letters)]
    password_symbols = [random.choice(symbols) for _ in range(nr_symbols)]
    password_numbers = [random.choice(numbers) for _ in range(nr_numbers)]

    # Combine all characters into one list
    password_list = password_letters + password_symbols + password_numbers

    # Shuffle the characters
    random.shuffle(password_list)

    # Convert list into a single string
    password = ''.join(password_list)
    input_pass.insert(END, password)
    pyperclip.copy(password)

    print(f"Your password is: {password}")
# ---------------------------- SAVE PASSWORD ------------------------------- #
def save():
    Website =input_web.get()
    Email = input_email.get()
    Password =input_pass.get()
    new_data = {
        Website : {
            "email": Email,
            "password" : Password

        }
    }

    if len(Website) == 0 or len(Password) == 0:

        messagebox.showinfo(title="Oops", message="Please don't leave any fields empty!")
    else:
        try:
            with open("data.json", "r") as data_file:
            #json.dump(new_data, data_file, indent=4)
               data = json.load(data_file)
        except FileNotFoundError:
            with open("data.json", "w") as data_file :
                json.dump(new_data, data_file, indent=4)
        else:
            data.update(new_data)
            with open("data.json", "w") as data_file:
                 json.dump(data, data_file, indent=4)


        finally:
            input_web.delete(0, END)
            input_pass.delete(0, END)

# ---------------------------- SEARCH ------------------------------- #
def find_password():
    Website = input_web.get()
    try:
        with open("data.json", "r") as file_data:
            data = json.load(file_data)
    except FileNotFoundError:
        messagebox.showinfo(title="Error", message="No Data File Found")
    else:
            if Website in data:
                passw = data[Website].get("password")
                email_show = data[Website].get("email")
                messagebox.showinfo(title=Website, message=f"Email: {email_show}\nPassword: {passw}" )
                print(data[Website].get("password"))
            else:
                messagebox.showinfo(title="Error", message=f"No Details for {Website} exists")


# ---------------------------- UI SETUP ------------------------------- #
window = Tk()
window.title("Password Manager")
window.config(padx=50, pady=50)

# Logo
canvas = Canvas(height=200, width=200)
logo_img = PhotoImage(file="logo.png")
canvas.create_image(100, 100, image=logo_img)
canvas.grid(row=0, column=1)

# Website
label_website = Label(text="Website:")
label_website.grid(row=1, column=0, sticky="e")

input_web = Entry(width=21)
input_web.grid(row=1, column=1, sticky="w")
input_web.focus()

search_button = Button(text="Search", width=13, command=find_password)
search_button.grid(row=1, column=2, sticky="w")

# Email
label_email = Label(text="Email/Username:")
label_email.grid(row=2, column=0, sticky="e")

input_email = Entry(width=38)
input_email.grid(row=2, column=1, columnspan=2, sticky="w")
input_email.insert(END, "ahmedouvallmedlemin@gmail.com")

# Password
label_password = Label(text="Password:")
label_password.grid(row=3, column=0, sticky="e")

input_pass = Entry(width=21)
input_pass.grid(row=3, column=1, sticky="w")

button_generate = Button(text="Generate", width=13, command=generate)
button_generate.grid(row=3, column=2, sticky="w")

# Add Button
button_add = Button(text="Add", width=36, command=save)
button_add.grid(row=4, column=1, columnspan=2)









window.mainloop()
