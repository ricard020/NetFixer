import sys
import tkinter as tk
from src.utils.helpers import is_admin, elevate_privileges
from src.gui.app import NetFixerApp

def main():
    if not is_admin():
        try:
            # Attempt to relaunch with admin rights
            elevate_privileges()
        except Exception as e:
            print(f"Error elevating: {e}")
        finally:
            sys.exit() # Exit the current non-admin instance

    # If we are admin, start the application
    root = tk.Tk()
    app = NetFixerApp(root)
    root.mainloop()

if __name__ == "__main__":
    main()
