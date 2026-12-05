# импортируем модуль
from customtkinter import *
from CTkScrollableDropdown import CTkScrollableDropdown
from PIL import Image, ImageTk
import subprocess
import pyautogui
import time

global passwords
passwords = []
#Добавление новой записи в списке паролей.

#Переопределение метода (Я не знаю как уже менять эту иконку...)
def custom_set_titlebar_icon(self):
    # Ваш код установки иконки
    try:
        pil_image = Image.open("img/icon.png")
        tk_icon = ImageTk.PhotoImage(pil_image)
        self.iconphoto(True, tk_icon)
        self._icon_ref = tk_icon  # Сохраняем ссылку!
    except Exception:
        # Если что-то пошло не так, можно вызвать оригинальный метод
        # или просто проигнорировать
        pass

# Подменяем метод в классе CTk (и CTkToplevel, если нужно)
if sys.platform.startswith("win"):
    CTk._windows_set_titlebar_icon = custom_set_titlebar_icon
    # Для дочерних окон тоже можно применить:
    CTkToplevel._windows_set_titlebar_icon = custom_set_titlebar_icon

def add_and_update(lvl,new_pas,okno):
    with open("docs/passwords.txt", "a",encoding="utf-8") as f:
        f.write(f"\n{lvl}:{new_pas}")
    passwords.clear()
    with open("docs/passwords.txt", "r",encoding="utf-8") as f:
        for line in f:
            if ":" in line :
                key, value = line.split(":",1)
                passwords[int(key.strip())] = value.strip()
    okno.destroy()

#Получение нужных данных для открытия SSH.
def get_to_connect():
    lvl = level_menu.get()
    i = int(lvl.replace("Level ",""))
    host="bandit"+str(i)+"@bandit.labs.overthewire.org"
    pas = ""
    if (i in passwords):
        pas = passwords[i]
    else: #Всплывающее окно, дял добавления пароля.
        enter_pass = CTkToplevel(root)
        enter_pass.grab_set() #Фокус на окно
        enter_pass.transient(root) #Поверх отображать
        enter_pass.title("Enter password for current level.")
        enter_pass.geometry("1150x350")
        
        enter_pass.resizable(False,False)
        enter_pass.grid_columnconfigure(0, weight=1)
        image_bg_np = CTkImage(Image.open("img/new_pas.png"),size=(1150,350))
        bg_image_np = CTkLabel(enter_pass,text="", image=image_bg_np)
        bg_image_np.place(x=0, y=0, relwidth=1, relheight=1)

        lbl_pas1 = CTkLabel(enter_pass,
                            text="The password for this level is not present in the current database.",
                            text_color="white",
                            fg_color="#00331C",
                            font=("Anta",36))
        lbl_pas1.place(x=575, y=15, anchor="n")

        lbl_pas2 = CTkLabel(enter_pass,
                            text="Enter password, to add in database and connect.",
                            text_color="white",
                            fg_color="#00331C",
                            font=("Anta",28))
        lbl_pas2.place(x=575, y=60, anchor="n")
        new_pas = CTkEntry(enter_pass,
                           font=("Anta",28),
                            fg_color="#DEB353",       # Темно-зеленый внутри (как фон картинки)
                            bg_color="#00331C",       # Закрашивает внешние уголки скругления в цвет фона
                            border_width=2,           # Толщина рамки
                            border_color="#735209",      # Цвет самой рамки
                            corner_radius=15,
                            text_color="#01401F",
                            width=750,
                            height=45,
                            placeholder_text="Enter password.",
                            justify="left")        
        new_pas.place(x=575,y=175,anchor="n")

        btn_np = CTkButton(
            enter_pass, 
            text="+", 
            font=("Anta",28), 
            text_color="#01401F",
            bg_color="#00331C",
            fg_color="#DEB353",  
            height=45,
            width=45,
            border_color="#735209",
            corner_radius=15,
            border_width=2,  
            hover_color="#DEB353",
            command=lambda:[add_and_update(i,new_pas.get(),enter_pass)]
            )
        btn_np.place(x=990, y=175, anchor="n")
        root.wait_window(enter_pass)
        pas = passwords[i]
    port=2220
    connect(host,pas,port)

#Вызов Powershell в отдельном окне.
#Открытие ssh подключения.
def connect(host,pas,port):
    subprocess.Popen(["powershell","-NoExit","-Command",f'plink -ssh {host} -P {port} -pw "{pas}" -no-antispoof'],creationflags=subprocess.CREATE_NEW_CONSOLE)


size = 34
levels = []
passwords = {}

#Чтение файла с паролями и заполнение занчений уровней.
with open("docs/passwords.txt", "r",encoding="utf-8") as f:
    for line in f:
        if ":" in line :
            key, value = line.split(":",1)
            passwords[int(key.strip())] = value.strip()
for i in range(size+1):
    levels.append("Level "+str(i))

#Стартовый экран.
FontManager.load_font("font/Anta-Regular.ttf")

root = CTk()
root.title("HiSSH")
root.geometry("750x750") #!!! Пока под вопрососм. Может сделаю адаптив.
root.resizable(False,False)
root.grid_columnconfigure(0, weight=1)
image_bg = CTkImage(Image.open("img/bg.png"),size=(750,750))
bg_image = CTkLabel(root,text="", image=image_bg)
bg_image.place(x=0, y=0, relwidth=1, relheight=1)

l1 = CTkLabel(root,text="Choose a level",text_color="white",fg_color="#00331C",font=("Anta",26))
l1.place(x=172,y=240)

menu_border = CTkFrame(
    root,
    fg_color="#00331c",       # Темно-зеленый внутри (как фон картинки)
    bg_color="#00331C",       # Закрашивает внешние уголки скругления в цвет фона
    border_width=2,           # Толщина рамки
    border_color="#DEB353",      # Цвет самой рамки
    corner_radius=15
)
menu_border.place(x=374.5, y=302, anchor="center")

# 2. Внутрь помещаем сам CTkOptionMenu с отступом padx=2, pady=2 (это и будет толщина рамки)
level_menu = CTkComboBox(
    menu_border,
    values=levels,
    width=395,
    height=52,
    corner_radius=0,
    border_width=0,               # Чтобы не было внутренней рамки
    fg_color="#00331C",
    button_color="#00331C",
    button_hover_color="#074d28",
    text_color="white",
    font=("Anta", 32),
    dropdown_fg_color="#002913",
    dropdown_hover_color="#DEB353",
    dropdown_text_color="white",
    dropdown_font=("Anta", 20),
    state="readonly"                 # Выравнивание текста "Level 0" по левому краю
)
level_menu.set("Level 0")
level_menu.pack(padx=8, pady=5)

CTkScrollableDropdown(
    level_menu,
    values=levels,
    command=level_menu.set,
    height=240,             # максимальная высота раскрытого списка
    button_height=32,       # высота одного пункта
    justify="left",
    font=("Anta", 20),
    fg_color="#002913",
    button_color="#002913",
    hover_color="#DEB353",
    frame_border_color="#DEB353",
    text_color="white",
    width=level_menu.cget("width"),
)

btn_border = CTkFrame(
    root,
    fg_color="#DEB353",       # Темно-зеленый внутри (как фон картинки)
    bg_color="#00331C",       # Закрашивает внешние уголки скругления в цвет фона
    border_width=2,           # Толщина рамки
    border_color="#735209",      # Цвет самой рамки
    corner_radius=15
)

btn_border.place(x=374.5, y=575, anchor="center")
btn = CTkButton(
    btn_border, 
    text="Connect", 
    command=get_to_connect, 
    font=("Anta",48), 
    text_color="#01401F",
    fg_color="#DEB353",  
    width=405,
    height=60,
    corner_radius=15,
    border_width=0,  
    bg_color="#DEB353",
    hover_color="#DEB353"
    )
btn.pack(padx=8, pady=5)
root.mainloop()