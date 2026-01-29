import tkinter as tk
from tkinter import ttk, messagebox
import mysql.connector
from tkinter import *


def GetValue(event):
    e1.delete(0, END)
    e2.delete(0, END)
    e3.delete(0, END)
    e4.delete(0, END)
    row_id = listBox.selection()[0]
    select = listBox.set(row_id)
    e1.insert(0,select['empId'])
    e2.insert(0,select['empName'])
    e3.insert(0,select['mobileNo'])
    e4.insert(0,select['salary'])

def Add():
    eId = e1.get()
    eName = e2.get()
    eMobile = e3.get()
    eSalary = e4.get()
    mysqldb = mysql.connector.connect(host='localhost', user='root', password='bhavasql@0906', database='employee')
    mycursor = mysqldb.cursor()
    try:
        sql = "insert into registration(empId, empName, mobileNo, salary) values (%s, %s, %s, %s)"
        val = (eId, eName, eMobile, eSalary)
        mycursor.execute(sql, val)
        mysqldb.commit()
        lastid = mycursor.lastrowid
        messagebox.showinfo("information", "Employee record inserted successfully...")
        e1.delete(0, END)
        e2.delete(0, END)
        e3.delete(0, END)
        e4.delete(0, END)
        e1.focus_set()
    except Exception as e:
        print(e)
        mysqldb.rollback()
        mysqldb.close()

def Update():
    eId = e1.get()
    eName = e2.get()
    eMobile = e3.get()
    eSalary = e4.get()
    mysqldb = mysql.connector.connect(host='localhost', user='root', password='bhavasql@0906', database='employee')
    mycursor = mysqldb.cursor()
    try:
        sql = "update registration set empName= %s, mobileNo= %s, salary= %s where empId= %s"
        val = (eId, eName, eMobile, eSalary)
        mycursor.execute(sql, val)
        mysqldb.commit()
        lastid = mycursor.lastrowid
        messagebox.showinfo("information", "Employee record updated successfully...")
        e1.delete(0, END)
        e2.delete(0, END)
        e3.delete(0, END)
        e4.delete(0, END)
        e1.focus_set()
    except Exception as e:
        print(e)
        mysqldb.rollback()
        mysqldb.close()

def Delete():
    eId = e1.get()
    mysqldb = mysql.connector.connect(host='localhost', user='root', password='bhavasql@0906', database='employee')
    mycursor = mysqldb.cursor()
    try:
        sql = "delete from registration where empId= %s"
        val = (eId,)
        mycursor.execute(sql, val)
        mysqldb.commit()
        lastid = mycursor.lastrowid
        messagebox.showinfo("information", "Employee record deleted successfully...")
        e1.delete(0, END)
        e2.delete(0, END)
        e3.delete(0, END)
        e4.delete(0, END)
        e1.focus_set()
    except Exception as e:
        print(e)
        mysqldb.rollback()
        mysqldb.close()

def show():
    mysqldb = mysql.connector.connect(host='localhost', user='root', password='bhavasql@0906', database='employee')
    mycursor = mysqldb.cursor()
    mycursor.execute('select empId, empName, mobileNo, Salary from registration')
    records = mycursor.fetchall()
    print(records)
    for i, (id, name, mobile, salary) in enumerate(records, start=1):
        listBox.insert("","end", values=(id, name, mobile, salary))
        mysqldb.close()

# design
root = Tk()
root.geometry("900x500")
global e1
global e2
global e3
global e4
tk.Label(root, text="Employee Registration", fg="red", font=(None, 30)).place(x=300, y=5)
tk.Label(root, text="Employee ID").place(x=10, y=10)
tk.Label(root, text="Employee Name").place(x=10, y=40)
Label(root, text="Mobile Number").place(x=10, y=70)
Label(root, text="Salary").place(x=10, y=100)
e1 = Entry(root)
e1.place(x=140, y=10)
e2 = Entry(root)
e2.place(x=140, y=40)
e3 = Entry(root)
e3.place(x=140, y=70)
e4 = Entry(root)
e4.place(x=140, y=100)
Button(root, text="Add", command=Add, height=3, width=13).place(x=30, y=130)
Button(root, text="Update", command=Update, height=3, width=13).place(x=140, y=130)
Button(root, text="Delete", command=Delete, height=3, width=13).place(x=250, y=130)
cols = ('empId','empName','mobileNo','salary')
listBox = ttk.Treeview(root, columns=cols, show='headings')
for col in cols:
    listBox.heading(col, text=col)
    listBox.grid(row=1, column=0, columnspan=2)
    listBox.place(x=10, y=200)
show()
listBox.bind('<Double-Button-1>',GetValue)

root.mainloop()