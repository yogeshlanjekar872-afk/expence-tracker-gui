
from tkinter import *
from tkinter import ttk
from tkinter.messagebox import *
from datetime import datetime as Datetime
from sqlite3 import *

DB_NAME = "expences.db"
selected_id = None

# back function
def mw_to_vw():
	mw.withdraw()
	vw.deiconify()

def vw_to_mw():
	vw.withdraw()
	mw.deiconify()

def db_setup():
	try:
		with connect(DB_NAME) as con:
			sql = """create table if not exists expences(
				id integer primary key autoincrement,
				date text,
				expence_name text,
				amt real
			)"""
			cursor = con.cursor()
			cursor.execute(sql)
			con.commit()
			print("done")
	except Exception as e:
		print("issue", e)

db_setup()

# save function
def save():
	date = ent_date.get()

	if date == "":
		msg = "plz enter date"
		lab_msg.configure(text=msg, fg="red")
		ent_date.focus()
		return

	try:
		date_obj = Datetime.strptime(date, "%d/%m/%Y")
		date_obj2 = date_obj.strftime("%d/%m/%Y")
	except ValueError:
		msg = "invalid date"
		lab_msg.configure(text=msg, fg="red")
		ent_date.focus()
		return

	expence_name = ent_expname.get()

	if expence_name == "":
		msg = "plz enter expence name"
		lab_msg.configure(text=msg, fg="red")
		ent_expname.focus()
		return

	amt = ent_amt.get()

	if amt == "":
		msg = "Please enter amount"
		lab_msg.configure(text=msg, fg="red")
		ent_amt.focus()
		return

	try:
		amt = float(amt)
	except ValueError:
		msg = "Please enter a valid amount"
		lab_msg.configure(text=msg, fg="red")
		ent_amt.focus()
		return

	if amt <= 0:
		msg = "amt shud not be less than zero"
		lab_msg.configure(text=msg, fg="red")
		ent_amt.focus()
		return

	try:
		with connect(DB_NAME) as con:
			sql = "insert into expences(date,expence_name,amt) values(?,?,?)"
			cursor = con.cursor()
			cursor.execute(sql,(date_obj2,expence_name,amt))
			con.commit()

		print("done")
		showinfo("success", "data added")
		clear()
		view()

	except Exception as e:
		msg = "issue " + str(e)
		lab_msg.configure(text=msg, fg="red")

# view function
def view():
	try:
		with connect(DB_NAME) as con:
			sql = "select * from expences"
			cursor = con.cursor()
			cursor.execute(sql)
			data = cursor.fetchall()

			for item in tree.get_children():
				tree.delete(item)

			for d in data:
				tree.insert("",END,values=d)

	except Exception as e:
		print("issue", e)

def open_view():
	view()
	mw_to_vw()

# select expense function
def select_expense(event=None):
	global selected_id

	selected = tree.selection()

	if not selected:
		return

	data = tree.item(selected[0], "values")

	selected_id = data[0]

	ent_date.delete(0,END)
	ent_expname.delete(0,END)
	ent_amt.delete(0,END)

	ent_date.insert(0,data[1])
	ent_expname.insert(0,data[2])
	ent_amt.insert(0,data[3])

	vw.withdraw()
	mw.deiconify()
# update function
def update():
	global selected_id

	if selected_id == None:
		showwarning("warning", "plz select expense")
		return

	date = ent_date.get()

	if date == "":
		msg = "plz enter date"
		lab_msg.configure(text=msg, fg="red")
		ent_date.focus()
		return

	try:
		date_obj = Datetime.strptime(date, "%d/%m/%Y")
		date_obj2 = date_obj.strftime("%d/%m/%Y")
	except ValueError:
		msg = "invalid date"
		lab_msg.configure(text=msg, fg="red")
		ent_date.focus()
		return

	expence_name = ent_expname.get()

	if expence_name == "":
		msg = "plz enter expence name"
		lab_msg.configure(text=msg, fg="red")
		ent_expname.focus()
		return

	amt = ent_amt.get()

	if amt == "":
		msg = "plz enter amount"
		lab_msg.configure(text=msg, fg="red")
		ent_amt.focus()
		return

	try:
		amt = float(amt)
	except ValueError:
		msg = "invalid amount"
		lab_msg.configure(text=msg, fg="red")
		ent_amt.focus()
		return

	if amt <= 0:
		msg = "amt shud not be less than zero"
		lab_msg.configure(text=msg, fg="red")
		ent_amt.focus()
		return

	try:
		with connect(DB_NAME) as con:
			sql = """update expences
					 set date=?, expence_name=?, amt=?
					 where id=?"""
			cursor = con.cursor()
			cursor.execute(sql,(date_obj2,expence_name,amt,selected_id))

		showinfo("success","data updated")
		selected_id = None
		clear()
		view()

	except Exception as e:
		msg = "issue " + str(e)
		lab_msg.configure(text=msg, fg="red")

# clear function
def clear():
	global selected_id

	ent_date.delete(0,END)
	ent_expname.delete(0,END)
	ent_amt.delete(0,END)
	ent_date.focus()
	lab_msg.configure(text="")
	selected_id = None

# exit function
def quit():
	if askyesno("exit","do you want to exit"):
		mw.destroy()

# main window
mw = Tk()
mw.title("Expenses Tracker app")
mw.geometry("900x500+300+20")

f = ("Arial",25)
mf = ("Arial",30,"bold")

lab_header = Label(mw,text=" Expenses Tracker ",font=mf,bg="lightblue")
lab_date = Label(mw,text="Date (DD/MM/YYYY)",font=f)
ent_date = Entry(mw,font=f)
lab_expname = Label(mw,text="Expence name",font=f)
ent_expname = Entry(mw,font=f)
lab_amt = Label(mw,text="Amount",font=f)
ent_amt = Entry(mw,font=f)

btn_save = Button(mw,text="save",font=f,command=save)
btn_view = Button(mw,text="view",font=f,command=open_view)
btn_update = Button(mw,text="update",font=f,command=update)
btn_clear = Button(mw,text="clear",font=f,command=clear)

lab_msg = Label(mw,font=f)

lab_header.place(x=50,y=20)
lab_date.place(x=50,y=100)
ent_date.place(x=50,y=150)
lab_expname.place(x=450,y=100)
ent_expname.place(x=450,y=150)
lab_amt.place(x=50,y=200)
ent_amt.place(x=50,y=250)

btn_save.place(x=150,y=350)
btn_view.place(x=275,y=350)
btn_update.place(x=400,y=350)
btn_clear.place(x=550,y=350)
lab_msg.place(x=200,y=450)

# view window
vw = Toplevel()
vw.title("view window")
vw.geometry("800x500+300+30")

columns = ("id","date","expenses_name","amount")

tree = ttk.Treeview(vw,columns=columns,show="headings")
tree.pack(fill=BOTH,expand=True)

for col in columns:
	tree.heading(col,text=col)
	tree.column(col,width=120,anchor="center")

tree.bind("<<TreeviewSelect>>",select_expense)

btn_back = Button(vw,text="back",command=vw_to_mw)
btn_back.pack(pady=10)

vw.withdraw()

mw.protocol("WM_DELETE_WINDOW",quit)
vw.protocol("WM_DELETE_WINDOW",quit)

mw.mainloop()
