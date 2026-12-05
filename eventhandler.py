from tkinter import*

window = Tk()
window.title("Tkinter")
window.geometry("100x100")


def handle_keypress(event):
    """build the key assositated with the key press"""
    print(event.char)

window.bind("<Key>", handle_keypress)

def handle_click(event):
    print("The button was clicked")

button = Button(text="Click me!")
button.pack()

button.bind("<Button-1>", handle_click)


window.mainloop()






