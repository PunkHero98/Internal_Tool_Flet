import tkinter as tk
from tkinter import  ttk
from tkinter import messagebox
import os
import openpyxl

current_dir = os.path.dirname(os.path.abspath(__file__))
nameOfDatabase = "Non-iPhone Report.xlsm"
root = tk.Tk()

style = ttk.Style(root)
root.tk.call('source' , 'forest-light.tcl')
root.tk.call('source' , 'forest-dark.tcl')
style.theme_use('forest-dark')

combo_list = ["Subscribe" , "Not Subscribe" , "etc..."]
def toggle_mode():
    if mode_switch.instate(['selected']):
        style.theme_use("forest-light")
    else:
        style.theme_use("forest-dark")

def load_data():
    files = os.listdir(current_dir)
    if nameOfDatabase in files:
        workbook = openpyxl.load_workbook(os.path.join(current_dir , nameOfDatabase))
        if 'Watch' in workbook.sheetnames:
            sheet = workbook["Watch"]
            list_value = list(sheet.values)
            for col_name in list_value[0]:
                treeview.heading(col_name, text=col_name)

            for value_tuple in list_value[1:]:
                treeview.insert("", tk.END, values=value_tuple)
        else:
            messagebox.showerror("Fail", f"Workbook dont have sheet call Watch'")
    else:
        # print(f"Cannot find '{nameOfDatabase}'")
        messagebox.showerror("Fail" , f"Cannot find '{nameOfDatabase}'")

def insert_row():
    name = name_entry.get()
    age = int(age_spinbox.get())
    subscription_status = dropdown_box.get()
    employment_status = "Employed" if a.get() else "Unemployed"

    files = os.listdir(current_dir)
    if nameOfDatabase in files:
        workbook = openpyxl.load_workbook(os.path.join(current_dir , nameOfDatabase))
        sheet = workbook.active
        row_values = [name , age , subscription_status , employment_status]
        sheet.append(row_values)
        workbook.save(os.path.join(current_dir , nameOfDatabase))
        treeview.insert("" , tk.END , values=row_values)
        name_entry.delete(0, tk.END)
        age_spinbox.delete(0, tk.END)
        dropdown_box.current(0)
        a.set(False)
        messagebox.showinfo("Success" , f"Insert new record successfully")
    else:
        messagebox.showerror("Fail", f"Cannot find '{nameOfDatabase}'")

frame = ttk.Frame(root)
frame.pack()

widgets_frame = ttk.LabelFrame(frame , text="Insert Row")
widgets_frame.grid(row=0 ,  column=0 , padx= 20 , pady=10)

entry_style = ttk.Style()

name_entry = ttk.Entry(widgets_frame)
name_entry.insert(0 , "Name")
name_entry.grid(row=0 , column=0 , sticky="ew" , pady=(5 , 10) , padx=10)
name_entry.bind("<FocusIn>" , lambda e:name_entry.delete("0" , "end"))

age_spinbox = ttk.Spinbox(widgets_frame , from_=18 , to=100)
age_spinbox.insert(0 , "Age")
age_spinbox.grid(row=1 , column=0 , sticky="ew", pady=(0 , 5) , padx=10)

dropdown_box = ttk.Combobox(widgets_frame , values=combo_list)
dropdown_box.current(0)
dropdown_box.grid(row=2 , column=0 , sticky="ew" , pady=5 , padx=10)

a = tk.BooleanVar()
checkbox = ttk.Checkbutton(widgets_frame , text="Employee" , variable=a)
checkbox.grid(row=3 , column=0 , sticky="nsew" , pady=5 , padx=10)

button = ttk.Button(widgets_frame , text="Insert" , command=insert_row)
button.grid(row=4 , column=0 , sticky="nsew" , pady=5 , padx=10)

separator = ttk.Separator(widgets_frame)
separator.grid(row=5 , column=0 , padx=(20, 10) , pady=10 , sticky="ew")

mode_switch = ttk.Checkbutton(widgets_frame , text="Mode" , style="Switch" , command=toggle_mode)
mode_switch.grid(row=6  , column=0 , padx=5 , pady=10 ,sticky="nsew")

canvas_frame = ttk.Frame(frame)
canvas_frame.grid(row=0, column=1, pady=10, sticky="nsew")

canvas = tk.Canvas(canvas_frame)
canvas.grid(row=0, column=0, sticky="nsew")

scrollbar_y = ttk.Scrollbar(canvas_frame, orient="vertical", command=canvas.yview)
scrollbar_y.grid(row=0, column=1, sticky="ns")

scrollbar_x = ttk.Scrollbar(canvas_frame, orient="horizontal", command=canvas.xview)
scrollbar_x.grid(row=1, column=0, sticky="ew")

canvas.configure(yscrollcommand=scrollbar_y.set, xscrollcommand=scrollbar_x.set)

tree_container = ttk.Frame(canvas)
canvas.create_window((0, 0), window=tree_container, anchor="nw")

def on_configure(event):
    canvas.configure(scrollregion=canvas.bbox("all"))

tree_container.bind("<Configure>", on_configure)

cols = (
    "Date", "Job ID", "Dispatch ID", "SN", "Model", "Warranty", "WH CompTia", "Description",
    "Looper?", "Open Device", "LCD(LCG/LCM) Scanned", "HSG", "LCD(LCG/LCM)", "Matched LCD ?",
    "Screening Result", "REASON REJECTION", "Final Disposition", "Technician", "Remark"
)

treeview = ttk.Treeview(
    tree_container,
    show="headings",
    columns=cols,
    height=13
)

for col in cols:
    treeview.heading(col, text=col)
    treeview.column(col, width=150, stretch=False)  # tăng width mỗi cột nhé

treeview.pack()

load_data()




root.mainloop()