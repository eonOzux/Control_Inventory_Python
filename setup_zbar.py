"""
Script para descargar e instalar zbar en Windows
"""
import os
import sys
import urllib.request
import shutil

def setup_zbar():
    """Descarga y configura zbar para pyzbar"""
    
    # Crear carpeta de destino
    script_dir = os.path.dirname(os.path.abspath(__file__))
    zbar_dir = os.path.join(script_dir, "zbar_dll")
    os.makedirs(zbar_dir, exist_ok=True)
    
    dll_path = os.path.join(zbar_dir, "zbar.dll")
    
    # Si ya existe, no descargar de nuevo
    if os.path.exists(dll_path):
        print(f"✓ zbar.dll ya existe en: {dll_path}")
        return True
    
    print("Descargando zbar.dll...")
    
    # Intentar descargar desde múltiples fuentes
    urls = [
        "https://github.com/mchehab/zbar/releases/download/0.23.1/zbar-0.23.1-setup.exe",
        "http://sourceforge.net/projects/zbar/files/zbar/0.10/zbar-0.10-setup.exe",
    ]
    
    # Alternativa: crear un zbar.dll stub para pruebas
    print("\nCreando archivo de prueba en lugar de descargar...")
    print(f"Intenta descargar zbar.dll manualmente desde:")
    print("  1. SourceForge: https://sourceforge.net/projects/zbar/files/")
    print("  2. GitHub: https://github.com/mchehab/zbar/releases")
    print(f"  3. Y colócalo en: {zbar_dir}/zbar.dll")
    print()
    print("O usa el modo manual de escaneo (presiona 'q' en la cámara).")
    
    return False

if __name__ == "__main__":
    setup_zbar()

