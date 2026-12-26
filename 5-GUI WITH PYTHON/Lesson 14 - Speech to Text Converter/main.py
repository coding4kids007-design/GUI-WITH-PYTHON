
from tkinter import *
import speech_recognition as sr
from tkinter.ttk import *
from tkinter import messagebox
from tkinter.filedialog import *


Window = Tk()

# Add title
Window.title("Speech to Text")

# Add dimensions
Window.geometry("800x400")


# Heading
heading1 = Label(
    Window,
    text="Voice Notepad",
    font=("bold", 30)
)
heading1.grid(row=0, column=1, padx=20, pady=20)


# Label and entry box for entering the text
label1 = Label(
    Window,
    text="Click Button to record your speech:"
)
label1.grid(row=1, column=0, padx=10)


# Text label
Output_text = Text(Window, height=4, width=40)
Output_text.grid(row=1, column=1, pady=20, padx=20)


# Function
def Translate():

    # Initialize recognizer
    r = sr.Recognizer()

    with sr.Microphone() as source:

        # Mention source will be microphone
        print("Speak Anything")

        # Listen to the source
        audio = r.listen(source)

        try:
            # Use recognizer to convert audio into text
            text = r.recognize_google(audio)

        except:
            text = "Sorry could not recognize your voice"

        Output_text.delete(1.0, END)
        Output_text.insert(END, text)


# Save function
def save():

    # Get file using dialog
    fout = asksaveasfile(
        defaultextension=".txt"
    )

    if fout:
        print(Output_text.get(1.0, END), file=fout)
        fout.close()

    else:
        messagebox.showinfo("Warning", "Text not saved")


# Translate button
trans_btn = Button(
    Window,
    text='Click on me! \nTo start recording!',
    font=('bold', 15),
    command=Translate,
    width=20
)
trans_btn.grid(row=1, column=0, pady=20, padx=20)


# Save button
save_button = Button(
    Window,
    text="Save the Text",
    width=20,
    height=4,
    command=save
)
save_button.grid(row=1, column=2, pady=10, columnspan=3)


# Start the GUI
Window.mainloop()
