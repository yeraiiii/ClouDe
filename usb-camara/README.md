# Panel de control para camara + microfono USB (Linux)

Sistema para **conectar, ver y controlar** un dispositivo USB (camara + micro)
desde una pagina web que corre **en tu propia maquina Linux**.

> ⚠️ Esto se ejecuta en TU ordenador, donde esta enchufado el USB. No funciona
> desde un entorno en la nube porque alli no hay acceso fisico al hardware.

## Que incluye

| Archivo            | Para que sirve                                                       |
|--------------------|---------------------------------------------------------------------|
| `diagnostico.sh`   | Identifica el aparato y dice si Linux lo ve como camara/micro.       |
| `app.py`           | Servidor web: video en directo + controles + fotos + audio.         |
| `templates/`       | La interfaz web.                                                     |
| `requirements.txt` | Dependencias de Python.                                              |

---

## Paso 1 — Identificar el dispositivo

Con el USB enchufado:

```bash
cd usb-camara
bash diagnostico.sh
```

Esto te dira:
- Si aparece en `lsusb` (lo ve el sistema).
- Si Linux lo reconoce como **camara** (`/dev/videoN`) — necesario para ver imagen.
- Si reconoce el **microfono** (`arecord -l`).
- Que **controles** (foco, zoom, brillo…) permite ajustar.

Si NO aparece ningun `/dev/video*`, el aparato probablemente **no es una webcam
estandar (UVC)** y necesitara un driver del fabricante. Pasame la salida del
diagnostico y vemos el modelo concreto.

### Dependencias del sistema (una vez)

```bash
sudo apt update
sudo apt install -y v4l-utils alsa-utils usbutils python3-pip
```

---

## Paso 2 — Instalar y arrancar el panel

```bash
cd usb-camara
pip install -r requirements.txt        # o: pip install --break-system-packages -r requirements.txt
python3 app.py                         # autodetecta /dev/video0
```

Si tu camara es otra (lo ves en el diagnostico) o quieres elegir el micro:

```bash
python3 app.py --device /dev/video2 --audio plughw:1,0
```

Luego abre en el navegador:  **http://localhost:8000**

---

## Que puedes hacer desde la web

- **Ver la camara** en directo.
- **Ajustar controles** que el aparato exponga (brillo, contraste, foco, zoom,
  exposicion…), con sliders en tiempo real.
- **Cambiar la resolucion** (480p / 720p / 1080p).
- **Capturar fotos** (se guardan en `usb-camara/capturas/`).
- **Grabar audio** del microfono (WAV en la misma carpeta).

---

## Permisos

Si `app.py` no abre la camara por permisos:

```bash
sudo usermod -aG video $USER     # luego cierra sesion y vuelve a entrar
```

## Problemas frecuentes

- **"No se pudo abrir /dev/videoN"** → ejecuta `diagnostico.sh`; usa el `--device`
  correcto; comprueba que ningun otro programa (Zoom, navegador) esta usando la camara.
- **No hay controles en el panel** → falta `v4l-utils`, o el dispositivo no
  expone controles ajustables.
- **No graba audio** → falta `alsa-utils`, o el `--audio` no es el correcto
  (mira `arecord -l`).
