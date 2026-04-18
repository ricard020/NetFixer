import tkinter as tk
from tkinter import messagebox, scrolledtext
import threading
import os
from ..config import *
from ..logic.network_logic import NetworkRepairLogic
from ..utils.helpers import is_admin, elevate_privileges, get_resource_path

class NetFixerApp:
    def __init__(self, root):
        self.root = root
        self.setup_window()
        self.create_widgets()
        self.check_permissions()

    def setup_window(self):
        self.root.title(WINDOW_TITLE)
        
        # Center window
        screen_width = self.root.winfo_screenwidth()
        screen_height = self.root.winfo_screenheight()
        x_cordinate = int((screen_width/2) - (WINDOW_WIDTH/2))
        y_cordinate = int((screen_height/2) - (WINDOW_HEIGHT/2))
        
        self.root.geometry(f"{WINDOW_WIDTH}x{WINDOW_HEIGHT}+{x_cordinate}+{y_cordinate}")
        self.root.configure(bg=BG_COLOR)
        
        # Icon
        self.set_icon()

    def set_icon(self):
        try:
            # We assume assets are in 'assets/logo/' relative to execution root or bundled
            icon_ico = get_resource_path(os.path.join("assets", "logo", "logo-ico.ico"))
            icon_png = get_resource_path(os.path.join("assets", "logo", "logo-png.png"))
            
            if os.path.exists(icon_ico):
                self.root.iconbitmap(icon_ico)
            else:
                if os.path.exists(icon_png):
                    icon = tk.PhotoImage(file=icon_png)
                    self.root.iconphoto(False, icon)
        except Exception as e:
            print(f"Error cargando icono: {e}")

    def create_widgets(self):
        # Title
        self.label_title = tk.Label(
            self.root, 
            text="NetFixer", 
            font=TITLE_FONT, 
            bg=BG_COLOR, 
            fg=ACCENT_COLOR
        )
        self.label_title.pack(pady=20)

        # Description
        self.label_desc = tk.Label(
            self.root, 
            text="Utilidad para diagnosticar y restablecer conexiones de red en Windows.", 
            font=DESC_FONT, 
            bg=BG_COLOR, 
            fg=FG_COLOR
        )
        self.label_desc.pack(pady=(0, 20))

        # Action Button
        self.btn_repair = tk.Button(
            self.root, 
            text="INICIAR REPARACIÓN", 
            font=BUTTON_FONT, 
            bg=ACCENT_COLOR, 
            fg=BUTTON_TEXT_COLOR, 
            activebackground=BUTTON_HOVER,
            activeforeground=FG_COLOR,
            relief="flat",
            command=self.start_repair_thread,
            padx=20,
            pady=10,
            cursor="hand2"
        )
        self.btn_repair.pack(pady=10)

        # Log Area
        self.log_area = scrolledtext.ScrolledText(
            self.root, 
            width=70, 
            height=15, 
            font=LOG_FONT, 
            bg=LOG_BG_COLOR, 
            fg=LOG_FG_COLOR,
            state='disabled'
        )
        self.log_area.pack(pady=20, padx=20)

    def check_permissions(self):
        if not is_admin():
            self.append_log("ADVERTENCIA: El programa no se está ejecutando como administrador.")

    def append_log(self, message):
        """Thread-safe logging to the text area."""
        def _update():
            self.log_area.config(state='normal')
            self.log_area.insert(tk.END, message + "\n")
            self.log_area.see(tk.END)
            self.log_area.config(state='disabled')
        
        self.root.after(0, _update)

    def start_repair_thread(self):
        if not is_admin():
            try:
                elevate_privileges()
                self.root.quit() # Close current non-admin instance
            except Exception as e:
                messagebox.showerror("Error", f"No se pudo elevar privilegios: {e}")
            return

        self.btn_repair.config(state='disabled', text="Reparando...")
        self.log_area.config(state='normal')
        self.log_area.delete(1.0, tk.END)
        self.log_area.config(state='disabled')
        
        repair_thread = threading.Thread(target=self.run_repair_process)
        repair_thread.daemon = True
        repair_thread.start()

    def run_repair_process(self):
        logic = NetworkRepairLogic(self.append_log)
        logic.execute_repair()
        
        # Restore button state
        self.root.after(0, lambda: self.btn_repair.config(state='normal', text="INICIAR REPARACIÓN"))
        self.root.after(0, lambda: messagebox.showinfo("Completado", "El proceso de reparación ha finalizado.\nSe recomienda reiniciar el equipo."))
