import socket
import subprocess

def escanear_vecinos():
    print("--- BUSCANDO DISPOSITIVOS EN TU RED ---")
    # Obtener tu base de IP (ej: 192.168.1)
    s = socket.socket(socket.AF_INET, socket.SOCK_DGRAM)
    s.connect(("8.8.8.8", 80))
    mi_ip = s.getsockname()[0]
    base_ip = mi_ip.rsplit('.', 1)[0]
    s.close()

    print(f"Tu IP: {mi_ip} | Escaneando rango: {base_ip}.1 a {base_ip}.254\n")

    for i in range(1, 255):
        ip_probar = f"{base_ip}.{i}"
        # El comando 'ping' suele estar permitido en Android
        # Enviamos 1 solo paquete con un tiempo de espera de 200ms
        proceso = subprocess.Popen(['ping', '-c', '1', '-W', '1', ip_probar], 
                                   stdout=subprocess.PIPE, stderr=subprocess.PIPE)
        out, error = proceso.communicate()
        
        if proceso.returncode == 0:
            print(f"[+] DISPOSITIVO ENCONTRADO: {ip_probar}")

if __name__ == "__main__":
    escanear_vecinos()
