import tkinter as tk
from db.db_repo import DBRepository


class App(tk.Tk):
    def __init__(self):
        super().__init__(self)
        db_m = DBRepository()