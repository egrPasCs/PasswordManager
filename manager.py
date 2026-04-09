import symbols
import time
import random
from tkinter import *
from tkinter import messagebox as tkMessage
import tkinter

global password

def AddToBase():
    #СОЗДАНИЕ ОКНА
    win2 = Toplevel(win)
    win2.title('Сохранить в базу...')
    win2.resizable(False, False)

    screenwidth = win2.winfo_screenwidth()
    screenheight = win2.winfo_screenheight()
    windowwidth = 700
    windowheight = 300

    x = (screenwidth // 2) - (windowwidth // 2)
    y = (screenheight // 2) - (windowheight // 2)
    win2.geometry(f"{windowwidth}x{windowheight}+{x}+{y}")
    
    SaveButton = tkinter.Button(win2, text = 'Сохранить')
    SaveButton.configure(font = font3)
    SaveButton.configure(command = SaveAndClose)
    SaveButton.place(x = 10, y = 200, width = 680, height = 60)
    
    H2 = Label(win2, text = 'Сохранить в базу', font = font1)
    H2.place(x = 220, y = 10)

    P2 = Label(win2, text = password, font = font2)
    P2.place(x = 10, y = 60)

    Input3 = Entry(win2, width = 20)
    Input3.place(x = 15, y = 150)
    Input3.configure(font = font3)

    P3 = Label(win2, text = 'Имя сайта/сервиса для пароля', font = font3)
    P3.place(x = 250, y = 150)

def SaveAndClose():
    name = Input3.get()
    
    with open('base.txt', 'a', encoding='utf-8') as file:
        
        
        data = '' + name + ' - ' + password
        file.write(data)



def MakePassword(leng = 15):
    password = ''
    
    if leng > 25:
        try:
            #Input.delete(0, END)
            #Input.configure(fg = 'red')
            #Input.insert(0, "Кол-во символов пароля больше 25!")
            
            Input.delete(0, END)
            tkMessage.showwarning(title = 'Ошибка', message = "Количество символов пароля больше 25!")
        except:
            pass
        
    else:
        for i in range(leng):
            password += str(symbols.RandomSymbol())

        return password

def DisplayPassword():
    Input.delete(0, END)
    Input.configure(fg = 'black')
    
    try:
        Input.insert(0, MakePassword(int(Input2.get())))
    except ValueError:
        #Input.delete(0, END)
        #Input.configure(fg = 'red')
        #Input.insert(0, "Неккоректное кол-во символов")

        Input.delete(0, END)
        tkMessage.showwarning(title = 'Ошибка', message = "Неккоректное количество символов!")

def CheckEntry():
    if Input.get() == '':
        tkMessage.showwarning(title = 'Ошибка', message = "Невозможно добавить пустое поле в базу!")
    else:
        AddToBase()

def ClearEntry():
    Input.delete(0, END)

font1 = ('Arial Bold', 20, 'italic')
font2 = ('Arial', 30)
font3 = ('Arial', 15)
fontError = ()

#СОЗДАНИЕ ОКНА
win = Tk()
win.title('Создатель паролей')
win.resizable(False, False)

#ЦЕНТР
screenwidth = win.winfo_screenwidth()
screenheight = win.winfo_screenheight()
windowwidth = 700
windowheight = 300

x = (screenwidth // 2) - (windowwidth // 2)
y = (screenheight // 2) - (windowheight // 2)

win.geometry(f"{windowwidth}x{windowheight}+{x}+{y}")

#ТЕКСТ
H1 = Label(win, text = 'Создатель паролей', font = font1)
H1.place(x = 220, y = 10)

#КНОПКА (В БАЗУ)
BaseButton = Button(win, text = 'Добавить в базу')
BaseButton.configure(font = font3)
BaseButton.configure(command = CheckEntry)
BaseButton.place(x = 15, y = 200, width = 250, height = 60)

ClearButton = Button(win, text = '✕')
ClearButton.configure(font = font3)
ClearButton.configure(command = ClearEntry)
ClearButton.place(x = 640, y = 70, width = 50, height = 50)

#ТЕКСТОВОЕ ПОЛЕ (ПАРОЛЬ)
Input = Entry(win, width = 28)
Input.place(x = 15, y = 70)
Input.configure(font = font2)

#ТЕКСТОВОЕ ПОЛЕ (КОЛИЧЕСТВО СИМВОЛОВ)
Input2 = Entry(win, width = 2)
Input2.place(x = 15, y = 150)
Input2.configure(font = font3)

#ТЕКСТ
P1 = Label(win, text = 'Количество символов пароля (макс. 25)', font = font3)
P1.place(x = 60, y = 150)

#КНОПКА СОЗДАНИЯ
Button = Button(master = win, text = 'Создать!')
Button.configure(font = font3)
Button.configure(command = DisplayPassword)
Button.place(x = 450, y = 150, width = 225, height = 110)

win.mainloop()








