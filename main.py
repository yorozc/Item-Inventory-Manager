import sys
from tui.interface import run_tui
from gui.app import App
from db.db_repo import DBRepository

# TODO: use sysargs to choose between gui and tui

if __name__ == "__main__":
    app = App()
    db_m = DBRepository()
    app.mainloop()