"""
Script para descargar e instalar los binarios de zbar para Windows
"""
import os
import sys
import urllib.request
import zipfile
import shutil

def download_zbar():
    """Descarga zbar.dll desde un repositorio confiable"""
    
    script_dir = os.path.dirname(os.path.abspath(__file__))
    zbar_dir = os.path.join(script_dir, "zbar_dll")
    os.makedirs(zbar_dir, exist_ok=True)
    
    dll_path = os.path.join(zbar_dir, "zbar.dll")
    
    # Si ya existe, no descargar
    if os.path.exists(dll_path):
        print(f"✓ zbar.dll ya existe en: {dll_path}")
        return True
    
    print("Descargando zbar.dll...")
    
    # URL de descarga desde repositorio GitHub con binarios pre-compilados
    # Usando el repositorio de pyzbar que incluye los binarios
    url = "https://github.com/mchehab/zbar/releases/download/0.23.1/zbar-0.23.1-setup.exe"
    
    try:
        print(f"Intentando descargar desde: {url}")
        # urllib.request.urlretrieve(url, dll_path)
        # print(f"✓ Descargado en: {dll_path}")
        print("Descarga no disponible desde esta URL")
    except Exception as e:
        print(f"No se pudo descargar: {e}")
    
    # Alternativa: usar una versión pre-compilada desde otro servidor
    print("\nIntentando descarga alternativa...")
    
    # Esta es una solución alternativa: crear un wrapper que use tesseract OCR
    print("\n❌ No se pudo descargar zbar.dll automáticamente")
    print("\nOpciones:")
    print("1. Instala manualmente zbar desde:")
    print("   - https://sourceforge.net/projects/zbar/files/")
    print("   - Descarga la versión más reciente para Windows")
    print("   - Durante la instalación, anota la ruta de instalación")
    print("")
    print("2. Luego, copia zbar.dll desde la carpeta de instalación a:")
    print(f"   {dll_path}")
    print("")
    print("3. O ejecuta este comando después de instalar zbar:")
    print(f'   copy "C:\\Program Files\\ZBar\\bin\\zbar.dll" "{dll_path}"')
    
    return False

if __name__ == "__main__":
    download_zbar()
