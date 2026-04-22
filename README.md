Hash Extractor Tool 

Este es un script de automatización en Python diseñado para realizar peticiones HTTP de forma iterativa y extraer hashes (MD5, SHA-1, SHA-256) mediante expresiones regulares. Es ideal para situaciones en las que se necesita recolectar información de múltiples endpoints (como en desafíos de CTF o auditorías controladas).
🚀 Características

    Iteración automática: Escanea un rango de IDs del 1 al 55.

    Regex Engine: Detecta patrones hexadecimales de entre 32 y 64 caracteres.

    Persistencia: Guarda automáticamente los resultados en un archivo de texto plano (hashes_extraidos.txt).

    Soporte de Sesión: Permite configurar cookies para acceder a páginas que requieren autenticación.

📋 Requisitos

Para ejecutar este script, necesitas tener instalado Python 3 y la librería requests.
Bash

pip install requests

🛠️ Configuración

Antes de ejecutar el script, asegúrate de editar las siguientes variables en el código fuente:

    url_base: La dirección IP o dominio del objetivo.

    cookies: Inserta tu cookie de sesión si el sitio lo requiere.

Python

url_base = "http://10.10.X.X/perfil?id=" # Ejemplo
cookies = {'session': 'tu_token_aqui'}

🖥️ Uso

Simplemente ejecuta el script desde tu terminal:
Bash

python3 extractor.py

El script mostrará en tiempo real los IDs donde se capturó un hash con éxito.
📁 Estructura de Salida

Al finalizar, se generará un archivo llamado hashes_extraidos.txt con el siguiente formato:
Plaintext

ID 1:5f4dcc3b5aa765d61d8327deb882cf99
ID 2:9a0364b9e99bb480dd25e1f0284c8555
...

⚠️ Disclaimer

Este proyecto fue creado con fines educativos y para su uso en entornos controlados (Laboratorios de Pentesting, CTFs). El autor no se hace responsable del mal uso de esta herramienta. Siempre obtén autorización previa antes de realizar pruebas en sistemas ajenos.

Desarrollado por: GloryBoyz777