from tkinter import*
import speech_recognition as sr
from tkinter import messagebox
from tkinter.filedialog import asksaveasfile

window = Tk()
window.title('Speech to Text')
window.geometry('800x600')

l1 = Label(window, text = 'Voice Notepad', font = ('Arial', 30, 'bold'))
l1.grid(row = 0, column = 0,padx = 20, pady = 20)

l2 = Label(window, text = 'Click button to start recording speech')
l2.grid(row = 1, column = 0, padx = 10, pady = 20)

t1 = Text(window, height = 15, width = 80)
t1.grid(row = 2, column = 0, padx = 20, pady = 20, columnspan = 2)

b1 = Button(window, text = 'Save the text', width = 20)
b1.grid(row = 3, column = 0, pady = 10)

b2 = Button(window, text = 'Click to record', font = ('Arial', 20, 'bold'), width = 15)
b2.grid(row = 3, column = 1, padx = 20, pady = 20)


window.mainloop()