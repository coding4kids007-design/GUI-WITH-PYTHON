
# Importing required modules
from tkinter import *
from gtts import gTTS

# This module helps to play the converted audio
import os

# Create tkinter window
root = Tk()

# Styling the frame
# Make our background stylish
frame1 = Frame(root, bg="lightPink", height="150")
frame1.pack(fill=X)

# Place the widget in GUI window
frame2 = Frame(root, bg="lightgreen", height="750")
frame2.pack(fill=X)

# Styling the label which shows the text
# in our tkinter window
label = Label(
    frame1,
    text="Text to Speech",
    font=("bold", 30),
    bg="lightpink"
)

label.place(x=180, y=70)

# Entry is used to enter the text
entry = Entry(frame2, width=45, bd=4, font=14)

entry.place(x=130, y=52)
entry.insert(0, "")


# Define a function which can
# get text and convert into audio
def play():

    # Language in which you want to convert
    language = "en"

    # Passing the text and language
    # slow=False tells the module that
    # converted audio should have high speed

    myobj = gTTS(
        text=entry.get(),
        lang=language,
        slow=False
    )

    # Give the name as you want to
    # save the audio
    myobj.save("convert.wav")

    os.system("convert.wav")


# Create a button which holds
# our play function using command=play
btn = Button(
    frame2,
    text="SUBMIT",
    width=15,
    pady=10,
    font=("bold", 15),
    command=play,
    bg='yellow'
)

btn.place(x=250, y=130)

# Give a title
root.title("text_to_speech_convertor")

# We cannot change the size
# If you want you can change
root.geometry("650x550+350+200")

# Start the GUI
root.mainloop()
