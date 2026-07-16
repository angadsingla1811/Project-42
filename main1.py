from tkinter import *
# Create main window
root = Tk()
root.title("Length Converter App")
root.geometry("400x400")

# Heading
heading = Label(root, text="Password Strength Checker",
                font=("Arial", 16, "bold"))
heading.pack(pady=20)

# Password Label
password_label = Label(root, text="Enter Password:",
                       font=("Arial", 12))
password_label.pack()

# Password Entry
password_entry = Entry(root, show="*", width=25,
                       font=("Arial", 12))
password_entry.pack(pady=10)

# Function
def check_strength():
    password = password_entry.get()
    length = len(password)

    if length <= 5:
        result_label.config(text="Weak", fg="red")
    elif length <= 8:
        result_label.config(text="Medium", fg="yellow")
    elif length <= 12:
        result_label.config(text="Strong", fg="light green")
    else:
        result_label.config(text="Very Strong", fg="dark green")

# Check Button
check_button = Button(root, text="Check Strength",
                      command=check_strength)
check_button.pack(pady=10)

# Result Label
result_label = Label(root, text="", font=("Arial", 14, "bold"))
result_label.pack(pady=20)

# Run window
root.mainloop()