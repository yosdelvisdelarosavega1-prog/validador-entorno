import os
import logging

# Configuración de los mensajes de salida
logging.basicConfig(level=logging.INFO, format='%(levelname)s - %(message)s')

def validar_permisos_carpeta(directorio="./"):
    """
    Comprueba los permisos del directorio para aislar errores.
    Ideal para ejecutar antes de rutinas de subida de archivos o escritura.
    """
    if not os.path.exists(directorio):
        logging.error(f"El directorio no existe: {directorio}")
        return

    puede_escribir = os.access(directorio, os.W_OK)
    puede_leer = os.access(directorio, os.R_OK)
    
    if puede_escribir and puede_leer:
        logging.info("[ÉXITO] Permisos de lectura/escritura validados en la carpeta del proyecto.")
    else:
        logging.warning("[ALERTA] Problema de permisos detectado.")
        logging.warning("Revisa la configuración de la carpeta para evitar fallos al guardar archivos.")

if __name__ == "__main__":
    # Analiza la carpeta actual donde se ejecuta el script
    validar_permisos_carpeta()