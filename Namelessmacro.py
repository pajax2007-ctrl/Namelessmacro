import tkinter as tk
import keyboard
from tkinter import ttk
import time
import threading
import pyautogui
from tkinter import filedialog
import customtkinter as ctk
from tkinter import messagebox
from tktooltip import ToolTip
from pathlib import Path
from tkinter import font
import pydirectinput


folder = Path(__file__).resolve().parent







tab = []
delaytab = []
old_delay = []
Stop = True
delaytime = 1
holdtime = 0
num = 1
mode = 0
startwait = 0.5
klawisze = []
zatrzymaj = []



def konwersja(n):
    if n == "Return":
        return "enter"
    if n == "Button-1":
        return "lmb"
    if n == "Double-Button-1":
        return "double lmb"
    if n == "Button-2":
        return "scroll"
    if n == "Button-3":
        return "rmb"
    if n == "Double-Button-3":
        return "double rmb"
    return n

def konwersja_odwrotna(n):
    if n.lower() == "ctrl":
        return "Control"
    if n.lower() == "enter":
        return "Return"
    if n.lower() == "lmb":
        return "button-1"
    if n.lower() == "double lmb":
        return "Double-Button-1"
    if n.lower() == "scroll":
        return "Button-2"
    if n.lower() == "rmb":
        return "Button-3"
    if n.lower() == "double rmb":
        return "Double-Button-3double rmb"
    return n



def keybinds():
    with open(folder / "keybinds.txt", "r") as plik:
        for line in plik:
            klawisze.append(line.strip())

keybinds()
print(klawisze)


k1 = klawisze[0]
k2 = klawisze[1]
k3 = klawisze[2]


def zapisz_keybinds():
    with open(folder / "keybinds.txt", "w") as plik:
        plik.write("\n".join(klawisze))

def bind_klawisze():
    global k1, k2, k3, zatrzymaj
    try:
        if k1 is not None:
            keyboard.remove_hotkey(k1)
    except:
        pass
    try:
        if k2 is not None:
            keyboard.remove_hotkey(k2)
    except:
        pass
    try:
        if k3 is not None:
            keyboard.remove_hotkey(k3)
    except:
        pass
    k1 = klawisze[0]
    k2 = klawisze[1]
    zatrzymaj = [klaw for klaw in k2.split("+")]
    k3 = klawisze[2]
    nasluchuj_skrotow()
    k4 = konwersja_odwrotna(klawisze[3])
    k5 = konwersja_odwrotna(klawisze[4])
    k6 = konwersja_odwrotna(klawisze[5])
    okno.bind(f"<{k4}>",dodaj_klik)
    okno.bind(f"<{k5}>",dodaj_mysz_bind)
    delay.bind(f"<{k6}>", confirmdelay_Enter)

def utwórz_plik():
    sciezka = filedialog.asksaveasfilename(
        defaultextension=".txt",
        filetypes=[("Pliki tekstowe", "*.txt")],
        title="Zapisz plik txt"
    )

    if sciezka:
        with open(sciezka,"w") as plik:
            for i in range(len(tab)):
                plik.write(f"{delaytab[i]}\n")
                plik.write(f"{tab[i]}\n")

def wczytaj():
    global num 
    wczytaj = filedialog.askopenfilename(
        title="wybierz plik do wczytania",
        filetypes=[("Pliki tekstowe", "*.txt"), ("Wszystkie pliki", "*.*")]
    )
    if wczytaj:
        try:
            with open(wczytaj,'r') as plik:
                tab.clear()
                delaytab.clear()
                wyczysc_liste()
                for index,line in enumerate(plik):
                    if index % 2 == 0:
                        delaytab.append(line.strip())
                        listbox.insert(tk.END,f"Wait: {line.strip()}")
                    else:
                        tab.append(line.strip())
                        listbox.insert(tk.END,f"{num}. {line.strip()}")
                        num += 1
        except:
            print("Nie wybrano pliku")
        print(tab)
        print(delaytab)

def wyczysc_liste():
    global num
    listbox.delete(0, tk.END)
    listbox.insert(0,f"Startwait: {startwait}")
    tab.clear()
    delaytab.clear()
    num = 1

def nasluchuj_skrotow():
    keyboard.add_hotkey(k1, start)
    keyboard.add_hotkey(k2, Stopme)
    keyboard.add_hotkey(k3, on_move)

def zamknij(event):
    okno.destroy()


def dodaj_wiersz():
    global num
    klawisz = label.cget("text")
    if klawisz != "none":
        if zmiana.get() == False:
            tab.append(klawisz)
            listbox.insert(tk.END,(f"Wait: {delaytime}").center(16).strip())
            listbox.insert(tk.END,(f"{num}. {klawisz}").center(16).strip())
            delaytab.append(float(delaytime))
        else:
            tab.append(f"{klawisz}ㅤ{holdtime}")
            listbox.insert(tk.END,(f"Wait: {delaytime}").center(16).strip())
            listbox.insert(tk.END,(f"{num}. {klawisz}ㅤ{holdtime}").center(16).strip())
            delaytab.append(float(delaytime))
        num += 1

def dodaj_mysz():
    global num
    kursor = labeladd.cget("text")
    if kursor != "none":
        if not zmiana.get() and klik.get():
            tab.append(kursor)
            listbox.insert(tk.END,(f"Wait: {delaytime}").center(16).strip())
            listbox.insert(tk.END,(f"{num}. {kursor}").center(16).strip())
            delaytab.append(int(delaytime))
        elif not klik.get():
            tab.append(f"{kursor}-move")
            listbox.insert(tk.END,(f"Wait: {delaytime}").center(16).strip())
            listbox.insert(tk.END,(f"{num}. {kursor}-move").center(16).strip())
            delaytab.append(int(delaytime))
        else:
            tab.append(f"{kursor}ㅤ{holdtime}")
            listbox.insert(tk.END,(f"Wait: {delaytime}").center(16).strip())
            listbox.insert(tk.END,(f"{num}. {kursor}ㅤ{holdtime}").center(16).strip())
            delaytab.append(float(delaytime))
        num += 1
    

def dodaj_klik(event):
    dodaj_wiersz()

def dodaj_mysz_bind(event):
    dodaj_mysz()

def wyświetl_klawisz(event):
    if isinstance(event.widget, tk.Entry):
        return
    label.config(text=f"{event.keysym}")


def przerywalny_sleep(czas):
    global Stop, zatrzymaj
    starttime = time.monotonic()
    while time.monotonic() - starttime < float(czas):
        if Stop:
            return False
        time.sleep(0.01)
        if Stop == False:
            if all(keyboard.is_pressed(klaw) for klaw in zatrzymaj):
                Stop = True
                print("zatrzymano podczas trzymania")
    return not Stop



def petla_makro():  
    global Stop
    while not Stop:
        for i in range(len(tab)):
            if not przerywalny_sleep(delaytab[i]):
                break
            if " " in tab[i] and "ㅤ" in tab[i]:
                l, p = tab[i].split()
                p, clickdelay = p.split("ㅤ")
                pyautogui.mouseDown(int(l), int(p))
                try:
                    przerywalny_sleep(clickdelay)
                finally:
                    pyautogui.mouseUp(int(l), int(p))
            elif " " in tab[i] and "-" in tab[i]:
                l, p = tab[i].split()
                p, clickdelay = p.split("-")
                pyautogui.moveTo(int(l),int(p))
            elif " " in tab[i]:
                l, p = tab[i].split()
                pyautogui.click(int(l),int(p))
            elif "ㅤ" in tab[i]:
                klawisz, holdtime = tab[i].split("ㅤ")
                pydirectinput.keyDown(klawisz)
                try:
                    przerywalny_sleep(holdtime)
                finally:
                    pydirectinput.keyUp(klawisz)
            else:
                keyboard.press_and_release(tab[i])
            if Stop:
                break


uruchamianie = False
watek = None

def start():
    global Stop, uruchamianie, watek


    if not tab:
        return
    if uruchamianie or (watek is not None and watek.is_alive()):
        return


    uruchamianie = True
    Stop = False


    def uruchom():
        global uruchamianie, watek
        try:
            print("Oczekiwanie na start...")
            if not przerywalny_sleep(startwait):
                print("Start anulowany")
                return

            if Stop:
                return

            print("Makro uruchomione")
            watek = threading.Thread(target=petla_makro, daemon=True)
            watek.start()

        finally:
            uruchamianie = False

    threading.Thread(target=uruchom, daemon=True).start()

def klikniecie_poza_entry(event):
    if not isinstance(event.widget, tk.Entry):
        okno.focus_set()
        
def confirmdelay():
    global delaytime
    global holdtime
    if zmiana.get() == False:
        wartość = delay.get()
        try:
            liczba = float(wartość)
            delaytext3.config(text=wartość)
            if liczba >= 0:
                try: 
                    int(delay.get())
                    delaytime = int(delay.get())
                except:
                    delaytime = float(delay.get())
            else:
                print("wartość mniejsza od 0")
        except:
            print("error")
        delay.delete(0, tk.END)
    else:
        wartość = delay.get()
        try:
            liczba = float(wartość)
            checkboxtext.config(text=wartość)
            if liczba >= 0:
                holdtime = delay.get()
            else:
                print("wartość mniejsza od 0")
        except:
            print("error")
        delay.delete(0, tk.END)


def confirmdelay_Enter(event):
    okno.focus_set()
    confirmdelay()

def zmien_button(okno):
    for widget in okno.winfo_children():
        if isinstance(widget, ctk.CTkButton):
            widget.configure(
                corner_radius=25,
                border_width=4,
                width=80,
                height=40,
                fg_color="#424242",
                bg_color="transparent",
                hover_color="#303030",
                border_color="#2a2a2a",
                text_color="#DADADA",
                font=("Helvetica",30,"bold"))
        if widget.winfo_children():
            zmien_button(widget)
entry = None

def edytuj(event):
    global entry
    wybor = listbox.curselection()
    if not wybor:
        return
    
    index = wybor[0]
    print(index)
    tekst = listbox.get(index)
    number, treść = tekst.split(" ",1)
    if entry is not None and entry.winfo_exists():
        entry.destroy()
    entry = tk.Entry(prawa,font=("Arial",16),width=10,bg="#2a2a2a",fg="#DADADA",bd=0)
    entry.insert(0, treść)
    entry.grid(column="0",row="0")

    def confirm_edit(event):
        global startwait
        try:
            nowy_tekst = int(entry.get())
        except:
            try:
                nowy_tekst = float(entry.get())
            except:
                nowy_tekst = entry.get()
        entry.destroy()
        tabindex = index-1
        if number == "Startwait:":
            if type(nowy_tekst) == float or type(nowy_tekst) == int:
                listbox.delete(index)
                listbox.insert(index,f"{number} {nowy_tekst}")
                startwait = nowy_tekst
            else:
                starterror = tk.messagebox.askretrycancel(icon="warning",title="Invalid start time",message="You need to input a non-negative number\nuse . for decimals")
                if starterror:
                    edytuj(event)
                    entry.focus_set()
        elif number == "Wait:":
            print(delaytab)
            if type(nowy_tekst) == float or type(nowy_tekst) == int:
                listbox.delete(index)
                listbox.insert(index,f"{number} {nowy_tekst}")
                delaytab.pop(tabindex//2)
                delaytab.insert(tabindex//2,nowy_tekst)
                print(delaytab)
            else:
                numbererror = tk.messagebox.askretrycancel(icon="warning",title="Invalid delay time",message="You need to input a non-negative number\nuse . for decimals")
                if numbererror:
                    edytuj(event)
                    entry.focus_set()
        elif "." in number and "ㅤ" in nowy_tekst and " " in nowy_tekst.split("ㅤ")[0]:
            p, b = nowy_tekst.split("ㅤ")
            n1, n2 = p.split()
            if b.isdigit() and n1.isdigit() and n2.isdigit():
                listbox.delete(index)
                listbox.insert(index,f"{number} {p}ㅤ{b}")
                print(tab)
                tab.pop(tabindex//2)
                tab.insert((tabindex//2),f"{p}ㅤ{b}")
            else:
                mouseposholderror = tk.messagebox.askretrycancel(icon="warning",title="Invalid mousepos with hold",message="You need to input two numbers 0-monitor height and 0-monitor width and a non-negative number")
                if mouseposholderror:
                    edytuj(event)
                    entry.focus_set()
        elif "." in number and "-" in nowy_tekst and " " in nowy_tekst:
            p, b = nowy_tekst.split("-")
            n1, n2 = p.split()
            if n1.isdigit() and n2.isdigit() and b == "move":
                listbox.delete(index)
                listbox.insert(index,f"{number} {p}-{b}")
                tab.pop(tabindex//2)
                tab.insert((tabindex//2),f"{p}-{b}")
                print(tab)
            else:
                mouseposmoveerror = tk.messagebox.askretrycancel(icon="warning",title="Invalid mousepos with hold",message="You need to input two numbers 0-monitor height and 0-monitor width and it should end with -move without space")
                if mouseposmoveerror:
                    edytuj(event)
                    entry.focus_set()
        elif "." in number and "ㅤ" in nowy_tekst:
            p, b = nowy_tekst.split("ㅤ")
            piaskowniaca = tk.Frame(okno)
            try: 
                piaskowniaca.bind(f"<KeyPress-{p}>", lambda e: None)
                if b.isdigit():
                    listbox.delete(index)
                    listbox.insert(index,f"{number} {p}ㅤ{b}")
                    print(tab)
                    tab.pop(tabindex//2)
                    tab.insert((tabindex//2),f"{p}ㅤ{b}")
                else:
                    holdkeyerror = tk.messagebox.askretrycancel(icon="warning",title="Invalid key with hold",message="Your hold time is invalid, please input a non negative number")
                    if holdkeyerror:
                        edytuj(event)
                        entry.focus_set()
            except:
                print("Nie ma takiego klawisza")
                holdkeyerror = tk.messagebox.askretrycancel(icon="warning",title="Invalid key with hold",message="You need to input a valid key\nEnter -> Return\nControl -> Control")
                if holdkeyerror:
                    edytuj(event)
                    entry.focus_set()
            finally:
                piaskowniaca.destroy()
        elif " " in nowy_tekst:
            p, b = nowy_tekst.split(" ")
            if b.isdigit() and p.isdigit():
                listbox.delete(index)
                listbox.insert(index,f"{number} {nowy_tekst}")
                print(tab)
                tab.pop(tabindex//2)
                tab.insert((tabindex//2),f"{nowy_tekst}")
            else:
                holdkeyerror = tk.messagebox.askretrycancel(icon="warning",title="Invalid mousepos",message="You need to input two numbers 0-monitor height and 0-monitor width\n\nif you are trying to make a hold line use Hangul Filler instead of space")
                if holdkeyerror:
                    edytuj(event)
                    entry.focus_set()
        elif "." in number:
            piaskowniaca = tk.Frame(okno)
            try: 
                piaskowniaca.bind(f"<KeyPress-{nowy_tekst}>", lambda e: None)
                listbox.delete(index)
                listbox.insert(index,f"{number} {nowy_tekst}")
                print(tab)
                tab.pop(tabindex//2)
                tab.insert((tabindex//2),nowy_tekst)
            except:
                print("Nie ma takiego klawisza")
                keyerror = tk.messagebox.askretrycancel(icon="warning",title="Invalid key with hold",message="You need to input a valid key\nEnter -> Return\nControl -> Control")
                if keyerror:
                    edytuj(event)
                    entry.focus_set()
            finally:
                piaskowniaca.destroy()

    def cancel_edit(event):
        if entry.winfo_exists():
            entry.destroy()
    entry.bind("<FocusOut>",cancel_edit)
    entry.bind("<Return>", confirm_edit,add="+")
    entry.after_idle(entry.focus_set)


def hold_delay_label():
    if zmiana.get():
        checkbox2.config(text="mousehold")
    else:
        checkbox2.config(text="mouseclick")
    if zmiana.get() and not klik.get():
            klik.set(True)


    if zmiana.get():
        delaytext.config(text="Holdtime")
        checkboxtext.grid()
    else:
        delaytext.config(text="Delay")
        checkboxtext.grid_remove()

def sprawdz_klik():
    if not klik.get():
        checkbox2.config(text="mouseclick")
        zmiana.set(False)




def Stopme():
    global Stop

    if not Stop:
        Stop = True
        print("STOP")

okno = ctk.CTk()
okno.title("Macro")
okno.geometry("790x470")
okno.bind("<Key>",wyświetl_klawisz)
okno.bind("<Button-1>",klikniecie_poza_entry, add="+")
okno.resizable(False,False)
okno.configure(bg="lightgrey")
okno.iconbitmap(folder / "ikona.ico")

def on_move():
    okno.after(100)
    labeladd.config(text=f"{okno.winfo_pointerx()} {okno.winfo_pointery()}")


def help(event):
    global mode, entry
    if entry is not None and entry.winfo_exists():
        entry.destroy()
    if mode == 0:
        for widget in lewa.winfo_children():
            widget.grid_remove()
        mode=1
        helptitle.place(relx=0.5,rely=0.2,anchor="center")
        helplabel6.place(relx=0.2,rely=0.83,anchor="center")
        helplabel5.place(relx=0.2,rely=0.735,anchor="center")
        helplabel4.place(relx=0.2,rely=0.635,anchor="center")
        helplabel3.place(relx=0.2,rely=0.535,anchor="center")
        helplabel2.place(relx=0.2,rely=0.435,anchor="center")
        helplabel1.place(relx=0.2,rely=0.335,anchor="center")
        helplabelopis.place(relx=0.7,rely=0.58,anchor="center")
    else:
        for widget in lewa.winfo_children():
            widget.grid()
        helplabel1.grid_remove()
        helplabel2.grid_remove()
        helplabel3.grid_remove()
        helplabel4.grid_remove()
        helplabel5.grid_remove()
        helplabel6.grid_remove()
        helplabelopis.grid_remove()
        helptitle.grid_remove()
        mode=0


def edit2(event):
    global entry
    pole = event.widget
    if entry is not None and entry.winfo_exists():
        entry.destroy()
    entry = tk.Entry(lewa,font=("Arial",16),bg="#2a2a2a",fg="#DADADA",bd=0)
    entry.insert(0,event.widget.cget("text"))
    entry.place(relx=0.27,rely=0.2)
    entry.after(10, entry.focus_set)
    index_key = int(str(event.widget)[-1])-2


    def confirm_edit2(event):
        modyfikatory = {
        "ctrl": "Control_L",
        "control": "Control_L",
        "shift": "Shift_L",
        "alt": "Alt_L" }
        if entry.get() in klawisze:
            keybinderror = tk.messagebox.askretrycancel(icon="warning",title="There can only be one",message=f"This keybind is already assigned to something else")
            if keybinderror:
                entry.focus_set()
            else:
                entry.destroy()
            return
        piaskowniaca = tk.Frame(okno)
        for i in entry.get().split("+"):
            n = konwersja_odwrotna(i)
            if n.lower() in modyfikatory:
                n = modyfikatory[n.lower()]
            try: 
                piaskowniaca.bind(f"<KeyPress-{n}>", lambda e: None)
            except:
                print("Nie ma klawisza",n)
                keybinderror = tk.messagebox.askretrycancel(icon="warning",title="Invalid key",message=f"There is no such key as {n}")
                if keybinderror:
                    entry.focus_set()
                else:
                    entry.destroy()
                return
        piaskowniaca.destroy()
        pole.config(text=entry.get())
        klawisze[index_key] = entry.get()
        zapisz_keybinds()
        entry.destroy()
        bind_klawisze()
    entry.bind("<Return>",confirm_edit2)


def podkreśl(event):
    czcionka = font.Font(family="Arial",size=22,underline=True)
    event.widget.config(font=czcionka)
    event.widget.lift()

def zejdź(event):
    czcionka = font.Font(family="Arial",size=20)
    event.widget.config(font=czcionka)


lewa = tk.Frame(okno,bg="#424242",borderwidth=3,relief="solid",padx=10,pady=13)
lewa.grid(row=0,column=0, sticky="nw",padx=10,pady=70)

prawa = tk.Frame(okno,borderwidth=3,relief="solid",bg="#424242",padx=5,pady=10)
prawa.grid(row=0,column=1, sticky="nw",padx=10,pady=10)

listbox = tk.Listbox(prawa,width=16,height=18,bd=0,highlightthickness=0,bg="#424242",fg="#DADADA",font=("Consolas",12))
listbox.grid(row=0,column=0)

listbox.insert(0,f"Startwait: {startwait}")

listbox.bind("<Double-Button-1>", edytuj)

czcionka = font.Font(family="Arial",size=20)
helptitle = tk.Label(lewa,background="#424242",text="KEYBINDS\n\n",fg="#DADADA",font=("Arial",20,"bold"))

helplabel1 = tk.Label(lewa,background="#424242",text=konwersja(klawisze[0]),fg="#DADADA",font=czcionka)
helplabel2 = tk.Label(lewa,background="#424242",text=konwersja(klawisze[1]),fg="#DADADA",font=czcionka)
helplabel3 = tk.Label(lewa,background="#424242",text=konwersja(klawisze[2]),fg="#DADADA",font=czcionka)
helplabel4 = tk.Label(lewa,background="#424242",text=konwersja(klawisze[3]),fg="#DADADA",font=czcionka)
helplabel5 = tk.Label(lewa,background="#424242",text=konwersja(klawisze[4]),fg="#DADADA",font=czcionka)
helplabel6 = tk.Label(lewa,background="#424242",text=konwersja(klawisze[5]),fg="#DADADA",font=czcionka)

lbl = [helplabel1,helplabel2,helplabel3,helplabel4,helplabel5,helplabel6]

for i in lbl:
    i.bind("<Enter>",podkreśl)
    i.bind("<Leave>",zejdź)
    i.bind("<Double-Button-1>",edit2)
    


helplabelopis = tk.Label(lewa,background="#424242",text="start\nstop\nadd mouse position\nadd new key\nadd new mousepos\nconfirm delay/holdtime",fg="#DADADA",font=("Arial",20),justify="left")

label1 = tk.Label(lewa, text="Key",width="6",bg="#424242",fg="#A59999",font=("Arial",20))
label1.grid(row="0",column="2")

label = tk.Label(lewa, text="none",width="10",bg="#424242",fg="#E6E6E6",font=("Consolas",26))
label.grid(row="1",column="2")

delaytext = tk.Label(lewa,text="Delay",width="6",bg="#424242",fg="#A59999",font=("Arial",20))
delaytext.grid(row="0",column="1")

delaytext2 = tk.Label(lewa,text="current delay",width="12",bg="#424242",fg="#A59999",font=("Arial",20))
delaytext2.grid(row="3",column="1")

delaytext3 = tk.Label(lewa,text=f"{delaytime}",width="6",bg="#424242",fg="#E6E6E6",font=("Consolas",32))
delaytext3.grid(row="4",column="1")

klik = tk.BooleanVar(value=True)
checkbox2 = tk.Checkbutton(lewa,cursor="hand2",variable=klik,text='mouseclick',bg="#424242",fg="#E6E6E6",font=("Consolas",16),selectcolor="#424242",padx=10,pady=10,activebackground="#424242",activeforeground="#E6E6E6",command=sprawdz_klik)
checkbox2.grid(row="5",column="1")

delay = tk.Entry(lewa,font=("Arial",16),width=5,bg="#2a2a2a",fg="#DADADA",bd=0)
delay.grid(row="1",column="1")

bind_klawisze()
 
button = ctk.CTkButton(lewa, text="ADD", command=dodaj_wiersz)
button.grid(row="2",column="2")

label1add = tk.Label(lewa, text="Mouse",width="6",bg="#424242",fg="#A59999",font=("Arial",20))
label1add.grid(row="3",column="2",pady=10)

labeladd = tk.Label(lewa, text="none",width="10",bg="#424242",fg="#E6E6E6",font=("Consolas",26))
labeladd.grid(row="4",column="2")

buttonadd2 = ctk.CTkButton(lewa, text="ADD", command=dodaj_mysz)
buttonadd2.grid(row="5",column="2")

button2 = ctk.CTkButton(lewa, text="START", command=start)
button2.grid(row="0",column="0",pady=5)

button3 = ctk.CTkButton(lewa, text="CONFIRM", command=confirmdelay)
button3.grid(row="2",column="1")

zmiana = tk.BooleanVar(value=False)

checkbox = tk.Checkbutton(lewa,cursor="hand2",variable=zmiana,text='holdtime',bg="#424242",fg="#E6E6E6",font=("Consolas",16),selectcolor="#424242",padx=10,pady=10,activebackground="#424242",activeforeground="#E6E6E6",command=hold_delay_label)
checkbox.grid(row="2",column="0")

checkboxtext = tk.Label(lewa,text="0",width="6",bg="#424242",fg="#E6E6E6",font=("Consolas",32))
checkboxtext.grid(row="3",column="0")
checkboxtext.grid_remove()

button4 = ctk.CTkButton(lewa, text="STOP", command=Stopme)
button4.grid(row="1",column="0")

button5 = ctk.CTkButton(prawa, text="CLEAR", command=wyczysc_liste)
button5.grid(row="1",column="0",pady=10)

button6 = ctk.CTkButton(lewa, text="SAVE", command=utwórz_plik)
button6.grid(row="4",column="0")

button7 = ctk.CTkButton(lewa, text="LOAD", command=wczytaj)
button7.grid(row="5",column="0")

Help = tk.Label(text="?",font=("Helvetica",30,"bold"),fg="#E6E6E6",background="#242424",cursor="hand2")
Help.bind("<Button-1>",help)
Help.place(x=10,y=10)

zmien_button(okno)

okno.focus_set()    
okno.mainloop()