# NetFixer | Reparador de Red en Windows

<img src="assets/logo/logo-png.png" width="200" alt="NetFixer Logo">

![Python Version](https://img.shields.io/badge/python-3.8+-blue.svg)
![License](https://img.shields.io/badge/license-MIT-green.svg)
![Platform](https://img.shields.io/badge/platform-Windows-lightgrey.svg)

NetFixer es una utilidad diseñada para diagnosticar y resetear configuraciones de red en sistemas Windows, resolviendo problemas comunes de conexion mediante comandos de sistema automatizados.

## Vista Previa

![Captura de pantalla](assets/images/screenshot.png)

## Caracteristicas Principales

- **Diagnostico de Problemas:** Identifica fallos comunes en la pila TCP/IP.
- **Restablecimiento Automático:** Ejecuta comandos de `netsh`, `ipconfig` y limpieza de DNS.
- **Modo Administrador:** Gestiona automaticamente la elevacion de privilegios necesaria.
- **Logs Detallados:** Muestra en tiempo real cada paso del proceso de reparacion.

## Requisitos

- Python 3.8 o superior.
- Sistema Operativo Windows.

## Instalacion

1. Clona el repositorio o descarga los archivos.
2. Abre una terminal en la carpeta del proyecto.
3. No requiere dependencias externas adicionales.

## Uso

1. Ejecuta la aplicacion (solicitara permisos de administrador):
   ```bash
   python main.py
   ```
2. Haz clic en "INICIAR REPARACION".
3. Espera a que el proceso finalice y revisa el log de acciones.
4. Reinicia el equipo si los cambios lo requieren.

## Estructura del Proyecto

```text
Red/
├── main.py                    # Punto de entrada (Maneja elevacion)
├── requirements.txt           # Informativo
├── assets/                    # Iconos
├── src/                       # Codigo fuente
│   ├── gui/                   # Interfaz NetFixer
│   ├── logic/                 # Scripts de reparacion de red
│   └── utils/                 # Helpers para privilegios y rutas
```

## Tecnologias Utilizadas

- [Python](https://www.python.org/)
- [Tkinter](https://docs.python.org/3/library/tkinter.html) - Interfaz grafica
- [Win32API](https://docs.microsoft.com/en-us/windows/win32/api/) - Interaccion con el sistema (via subprocess)

## Licencia

Este proyecto es de uso libre para propositos educativos y personales.

## Autor

- **Ricardo** - [GitHub](https://github.com/[tu-usuario])
