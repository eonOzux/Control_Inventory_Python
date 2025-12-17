# Proyecto Inventario (demo)

Aplicación Python simple para gestionar inventario con interfaz gráfica, agregar/eliminar artículos y escaneo de códigos de barra con la cámara.

Requisitos

- Python 3.8+
- Windows: instala `zbar` para que `pyzbar` pueda decodificar códigos (por ejemplo con Chocolatey: `choco install zbar`), o instala el binario correspondiente para tu OS.
- Instala dependencias:

```powershell
python -m pip install -r requirements.txt
```

Uso

```powershell
python main.py
```

Cómo funciona

- La base de datos local es `inventory.db` (SQLite) y se crea automáticamente.
- La interfaz lista los artículos; puedes agregar manualmente o usar el boton`Escanear (cámara)` para capturar un código de barras y luego completar los datos.
- Para cancelar el escaneo de la cámara, presiona `q` en la ventana de la cámara.

Notas

- En Windows puede ser necesario instalar `zbar` por separado para que `pyzbar` funcione correctamente para escanear los codigos de barras con la camara.
- Esta es una implementación de arranque. Podemos después:
  - añadir búsqueda y filtros
  - conectar una base de datos remota
  - soportar múltiples formatos de códigos y lectura robusta en la UI
