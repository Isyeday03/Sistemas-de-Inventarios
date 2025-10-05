from gui.interfaz import Interfaz
import tkinter as tk

def main():
    root = tk.Tk()
    app = Interfaz(root)
    root.mainloop()  # Cambia app.run() por root.mainloop()

if __name__ == "__main__":
    main()