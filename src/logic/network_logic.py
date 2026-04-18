import subprocess
import time
from ..config import NETWORK_SERVICES

class NetworkRepairLogic:
    def __init__(self, log_callback):
        self.log_callback = log_callback

    def run_command(self, command, description):
        """Executes a shell command and reports output via callback."""
        self.log_callback(f"--- {description} ---")
        self.log_callback(f"> {command}")
        
        try:
            # CREATE_NO_WINDOW
            creationflags = 0x08000000
            process = subprocess.Popen(
                command, 
                shell=True, 
                stdout=subprocess.PIPE, 
                stderr=subprocess.PIPE,
                creationflags=creationflags,
                text=True
            )
            stdout, stderr = process.communicate()
            
            if stdout:
                self.log_callback(stdout.strip())
            if stderr:
                self.log_callback(f"Error: {stderr.strip()}")
                
        except Exception as e:
            self.log_callback(f"Excepción al ejecutar comando: {e}")
        
        self.log_callback("")
        time.sleep(0.5)

    def execute_repair(self):
        """Main repair sequence."""
        self.log_callback("INICIANDO PROCESO DE RESETEO DE RED Y SERVICIOS...\n")
        
        # Stop services
        self.log_callback("Deteniendo servicios de red...")
        for service in NETWORK_SERVICES:
            self.run_command(f'net stop "{service}" /y', f"Deteniendo {service}")

        # Winsock and IP reset
        self.run_command("netsh winsock reset", "Restableciendo Winsock")
        self.run_command("netsh int ip reset c:\\resetlog.txt", "Restableciendo TCP/IP")

        # DNS
        self.run_command("ipconfig /flushdns", "Limpiando cache DNS")
        self.run_command("ipconfig /registerdns", "Registrando DNS")

        # IP Release/Renew
        self.run_command("ipconfig /release", "Liberando IP")
        time.sleep(2)
        self.run_command("ipconfig /renew", "Renovando IP")

        # Restart services
        self.log_callback("Reiniciando servicios de red...")
        for service in NETWORK_SERVICES:
            self.run_command(f'net start "{service}"', f"Iniciando {service}")

        # Reset adapters
        self.log_callback("Reiniciando adaptadores de red (Wi-Fi y Ethernet)...")
        self.reset_adapter("Wi-Fi")
        self.reset_adapter("Ethernet")

        self.log_callback("\nEL PROCESO HA TERMINADO CON ÉXITO.")
        self.log_callback("SE RECOMIENDA REINICIAR LA COMPUTADORA.")

    def reset_adapter(self, adapter_name):
        self.run_command(f'netsh interface set interface name="{adapter_name}" admin=disabled', f"Deshabilitando {adapter_name}")
        self.run_command(f'netsh interface set interface name="{adapter_name}" admin=enabled', f"Habilitando {adapter_name}")
