import tkinter as  tk

root = tk.Tk()

root.title("Kalid title day 1")

root.geometry("300x200") 

label1 = tk.Label(root, text = "Hello, kalid try tk", 
font = ("Arial", 16))
label1.pack(pady = 15)

root.mainloop()