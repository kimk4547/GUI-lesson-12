from tkinter import *

from tkinter.ttk import *

from tkinter.filedialog import *

root = Tk()

root.title("Memorizer")

def add_item():
    listbox.insert(END, number.get())
    number.delete(0, END)

def delete_item():
    item = listbox.curselection()
    if item:
        listbox.delete(item)

def open_file():
    f = askopenfile(title = "Open File")
    if f:
        listbox.delete(0, END)
        items = f.readlines()

        for items in items:
            listbox.insert(END, item.strip())

def save_file():
    f = asksaveasfile(defaultextension = ".txt")
    if f:
        for item in listbox.get(0, END):
            print(item.strip(), file = f)
        listbox.delete(0, END)

btn_save = Button(root, text = "Save", command = save_file)

btn_save.pack(side = "left", padx = 5, pady = 5)

btn_add = Button(root, text = "Add", command = add_item)

btn_add.pack(side = "right", padx = 5, pady = 5)

number = Entry(root, width = 20)

number.pack(padx = 5, pady = 5)

btn_open = Button(root, text = "Open", command = open_file)

btn_open.pack(padx = 5, pady = 5)

btn_delete = Button(root, text = "Delete", command = delete_item)

btn_delete.pack(padx = 5, pady = 5)

frame = Frame(root)

scrollbar = Scrollbar(frame, orient = "vertical")

scrollbar.pack(side = RIGHT, fill = Y)

listbox = Listbox(frame, width = 50, yscrollcommand = scrollbar.set, background = "light pink")

for i in range(101):
    listbox.insert(END, "LIST" + str(i))
listbox.pack(side = "left", padx = 5)
scrollbar.config(command = listbox.yview)
frame.pack(side = "right")


root.mainloop()