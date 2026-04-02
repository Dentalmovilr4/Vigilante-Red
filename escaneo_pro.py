import socket
import subprocess

BRAND = "DENTALMOVILR4 - SILENT SCAN V11"

def auditar_v11():
    # Obtener tu IP
    s = socket.socket(socket.AF_INET, socket.SOCK_DGRAM)
    s.connect(("8.8.8.8", 80))
    mi_ip = s.getsockname()[0]
    base_ip = mi_ip.rsplit('.', 1)[0]
    s.close()

    print(f"\n>>> {BRAND} <<<")
    print(f"Buscando dispositivos activos en: {base_ip}.x\n")
    print(f"[!] Nota: Android bloquea la MAC por seguridad.")
    print("-" * 40)

    for i in range(1, 20): # Escaneamos los primeros 20
        ip_test = f"{base_ip}.{i}"
        # Ping de 1 segundo
        res = subprocess.call(['ping', '-c', '1', '-W', '1', ip_test], 
                               stdout=subprocess.DEVNULL, stderr=subprocess.DEVNULL)
        
        if res == 0:
            status = "[TU EQUIPO]" if ip_test == mi_ip else "[DISPOSITIVO ACTIVO]"
            print(f"-> IP: {ip_test:15} | ESTADO: {status}")

    print("-" * 40)
    print("[OK] Escaneo finalizado. Revisa el Router para ver las MACs.")

if __name__ == "__main__":
    auditar_v11()
