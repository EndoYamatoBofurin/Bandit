# импортируем модуль
from tkinter import *
from tkinter.ttk import Combobox
import subprocess
import pyautogui
import time

def add_and_update(lvl,new_pas,okno):
    with open("passwords.txt", "a",encoding="utf-8") as f:
        f.write(f"\n{lvl}:{new_pas}")
    passwords.clear()
    with open("passwords.txt", "r",encoding="utf-8") as f:
        for line in f:
            if ":" in line :
                key, value = line.split(":",1)
                passwords[int(key.strip())] = value.strip()
    okno.destroy()

def get_to_connect():
    lvl = combo_lvl.get()
    i = int(lvl.replace("Level ",""))
    host="bandit"+str(i)+"@bandit.labs.overthewire.org"
    pas = ""
    if (i in passwords):
        pas = passwords[i]
    else:
        enter_pass = Toplevel(root)
        enter_pass.title("Enter password for current level.")
        enter_pass.geometry("1150x150")
        lbl_pas1 = Label(enter_pass,text="Пароль для данного уровня отсутствует в текущей  базе.")
        lbl_pas1.grid(column=0,row=0)
        lbl_pas2 = Label(enter_pass,text="Введите его, для добавления в базу и подключения.")
        lbl_pas2.grid(column=0,row=2)
        new_pas = Entry(enter_pass,width=33)
        new_pas.grid(column=0,row=3)
        add = Button(enter_pass,text="Добавить и подключится.",command=lambda :[add_and_update(i,new_pas.get(),enter_pass)])
        add.grid(column=1,row=3)
        root.wait_window(enter_pass)
        pas = passwords[i]
    port=2220
    connect(host,pas,port)

def connect(host,pas,port):
    root.clipboard_clear()
    root.clipboard_append(pas)
    root.update()
    subprocess.Popen(["powershell","-NoExit","-Command",f"ssh -o StrictHostKeyChecking=no {host} -p {port}"],creationflags=subprocess.CREATE_NEW_CONSOLE)
    time.sleep(10)
    screen_w, screen_h = pyautogui.size()
    pyautogui.leftClick(screen_w // 2, screen_h // 2)
    pyautogui.rightClick(screen_w // 2, screen_h // 2)
    time.sleep(0.1)
    pyautogui.press('enter')


size = 34
levels = []
passwords = {}
with open("passwords.txt", "r",encoding="utf-8") as f:
    for line in f:
        if ":" in line :
            key, value = line.split(":",1)
            passwords[int(key.strip())] = value.strip()
for i in range(size+1):
    levels.append("Level "+str(i))

root = Tk()
root.title("Connect to level on Bandit OverTheWire.")
root.geometry('750x750')

lbl1 = Label(root, text="Выберите уровень: ")
lbl1.grid(column=0,row=0)
combo_lvl = Combobox(root) 
combo_lvl['values']=levels
combo_lvl.grid(column=1, row=0)
btn = Button(root,text="Подключится.",command=get_to_connect)
btn.grid(column=0,row=8)
root.mainloop()