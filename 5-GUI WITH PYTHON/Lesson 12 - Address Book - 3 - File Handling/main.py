
from tkinter import *
from tkinter.ttk import *
from tkinter import messagebox
from tkinter.filedialog import *
import os
import ast

mainWin = Tk()
mainWin.title('Address Book')

# --------------------------------------------------
# FUNCTIONS
# --------------------------------------------------

myAddressBook = {}


# Clears all the text boxes on main screen
def clear_all():
    name.delete(0, END)
    address.delete(0, END)
    mobile.delete(0, END)
    email.delete(0, END)
    birthday.delete(0, END)


# Update the listbox
def update():
    key = name.get()

    if key == "":
        messagebox.showinfo("Error", "Name cannot be empty")

    else:
        # Adds to list box only if it is a new entry
        if key not in myAddressBook.keys():
            book_list.insert(END, key)

        # Update dictionary
        myAddressBook[key] = (
            address.get(),
            mobile.get(),
            email.get(),
            birthday.get()
        )

        # Clear the textboxes
        clear_all()


# Function to open a dictionary file
def openFile():
    global myAddressBook

    reset()

    # Opens file using dialog
    fin = askopenfile(title='Open File', mode='r')

    if fin:
        # Read file
        myAddressBook = ast.literal_eval(fin.read())
        fin.close()

        # Populate listbox
        for key in myAddressBook.keys():
            book_list.insert(END, key)

        # Display filename on screen
        bookName.configure(
            text=os.path.basename(fin.name)
        )

    else:
        messagebox.showinfo(
            "Warning",
            "No address book opened."
        )


# Function to display contact details
def display(event):

    # Toplevel creates a new window
    newWindow = Toplevel(mainWin)

    # Get selected line index
    index = book_list.curselection()

    # Variable to store details
    contact = ""

    if index:
        key = book_list.get(index[0])

        details = myAddressBook[key]

        # Add details to text
        contact += "NAME       : " + key + "\n\n"
        contact += "ADDRESS    : " + details[0] + "\n\n"
        contact += "MOBILE     : " + details[1] + "\n\n"
        contact += "E-MAIL     : " + details[2] + "\n\n"
        contact += "BIRTHDAY   : " + details[3] + "\n\n"

    # A Label widget to show in Toplevel
    lbl = Label(newWindow)
    lbl.grid(row=0, column=0)

    lbl.configure(text=contact)


# Reset function
def reset():

    clear_all()

    # Deletes the listbox
    book_list.delete(0, END)

    # Removes all existing entries
    myAddressBook.clear()

    bookName.configure(text='My Address Book')


# Function to save dictionary to file
def save():

    # Get file using dialog
    fout = asksaveasfile(
        defaultextension=".txt",
        mode='w'
    )

    if fout:
        print(myAddressBook, file=fout)
        fout.close()
        reset()

    else:
        messagebox.showinfo(
            "Warning",
            "Address Book not saved"
        )


# Edit the selected item
def edit():

    # Clear the textboxes if any
    clear_all()

    # Get selected line index
    index = book_list.curselection()

    if index:

        # Add name to text
        name.insert(0, book_list.get(index[0]))

        # Get details corresponding to name from dictionary
        details = myAddressBook[name.get()]

        # Add details to text boxes
        address.insert(0, details[0])
        mobile.insert(0, details[1])
        email.insert(0, details[2])
        birthday.insert(0, details[3])

    else:
        messagebox.showinfo("Error", "Select a name.")


# Delete selected item
def delete():

    # Get selected line index
    index = book_list.curselection()

    if index:

        # Delete from dictionary
        del myAddressBook[book_list.get(index[0])]

        # Delete from listbox
        book_list.delete(index[0])

        # Clear the textboxes if any
        clear_all()

    else:
        messagebox.showinfo("Error", "Select a name.")


# --------------------------------------------------
# DESIGN MAIN WINDOW
# --------------------------------------------------

# Label address book name
bookName = Label(
    mainWin,
    text='My Address Book',
    width=35
)
bookName.grid(row=0, column=1, pady=10, columnspan=3)


# Open address book
open_button = Button(
    mainWin,
    text='Open',
    command=openFile
)
open_button.grid(row=0, column=3, pady=10)


# Contact list
book_list = Listbox(
    mainWin,
    height=15,
    width=30
)
book_list.grid(
    row=2,
    column=0,
    columnspan=3,
    rowspan=5
)

book_list.bind("<<ListboxSelect>>", display)


# --------------------------------------------------
# TEXT FIELDS TO DISPLAY CONTACT INFORMATION
# --------------------------------------------------

# Name
name_label = Label(mainWin, text='Name:')
name_label.grid(row=2, column=3)

name = Entry(mainWin)
name.grid(row=2, column=4, padx=5)


# Address
address_label = Label(mainWin, text='Address:')
address_label.grid(row=3, column=3)

address = Entry(mainWin)
address.grid(row=3, column=4, padx=5)


# Mobile phone
mobile_label = Label(mainWin, text='Mobile:')
mobile_label.grid(row=4, column=3)

mobile = Entry(mainWin)
mobile.grid(row=4, column=4, padx=5)


# Email
email_label = Label(mainWin, text='Email:')
email_label.grid(row=5, column=3)

email = Entry(mainWin)
email.grid(row=5, column=4, padx=5)


# Birthday
birthday_label = Label(mainWin, text='Birthday:')
birthday_label.grid(row=6, column=3)

birthday = Entry(mainWin)
birthday.grid(row=6, column=4, padx=5)


# --------------------------------------------------
# BUTTONS
# --------------------------------------------------

# Edit contact button
Edit_button = Button(
    mainWin,
    text='Edit',
    width=10,
    command=edit
)
Edit_button.grid(row=7, column=0, padx=12, pady=12)


# Delete contact button
delete_button = Button(
    mainWin,
    text='Delete',
    width=10,
    command=delete
)
delete_button.grid(row=7, column=1, pady=12)


# Update/Add contact button
add_button = Button(
    mainWin,
    text='Update/Add',
    command=update
)
add_button.grid(row=7, column=4, pady=12)


# Save address book button
save_button = Button(
    mainWin,
    text='Save',
    width=35,
    command=save
)
save_button.grid(
    row=8,
    column=1,
    pady=10,
    columnspan=3
)


# Run the application
mainWin.mainloop()
