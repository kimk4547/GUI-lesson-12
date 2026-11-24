from tkinter import *

from tkinter.ttk import *

root = Tk()

root.title("Memorizer")

btn_save = Button(root, text = "Save")

btn_save.grid(row = 0, column = 2, pady = 10)

btn_add = Button(root, text = "Add")

btn_add.grid(row = 1, column = 2)

number = Entry(root, width = 20)

number.grid(row = 2, column = 2)

btn_open = Button(root, text = "Open")

btn_open.grid(row = 3, column = 0)

btn_delete = Button(root, text = "Delete")

btn_delete.grid(row = 3, column = 4)

root.mainloop()