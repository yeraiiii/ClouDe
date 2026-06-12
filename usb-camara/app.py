#!/usr/bin/env python3
# -----------------------------------------------------------------------------
# app.py  -  Panel de control web para una camara/microfono USB en Linux.
#
# Que hace:
#   * Retransmite el video de la camara al navegador (MJPEG).
#   * Lista y modifica EN CALIENTE los controles V4L2 que el aparato exponga
#     (brillo, contraste, foco, zoom, exposicion, etc.).
#   * Permite cambiar resolucion.
#   * Captura fotos (PNG) y graba audio del microfono (WAV via arecord).
#
# EJECUTAR EN TU PROPIA MAQUINA Linux, donde esta enchufado el USB.
#   pip install -r requirements.txt
#   python3 app.py            # autodetecta /dev/video0
#   python3 app.py --device /dev/video2 --audio plughw:1,0
# Luego abre http://localhost:8000
# -----------------------------------------------------------------------------
import argparse
import datetime as dt
import os
import re
import shutil
import subprocess
import threading
import time

import cv2
from flask import Flask, Response, jsonify, render_template, request, send_from_directory

app = Flask(__name__)

# Estado global de captura -----------------------------------------------------
class Camara:
    def __init__(self, device):
        self.device = device
        self.cap = None
        self.lock = threading.Lock()
        self.ultimo_frame = None

    def numero(self):
        # /dev/video2 -> 2  (OpenCV abre por indice en Linux)
        m = re.search(r"(\d+)$", self.device)
        return int(m.group(1)) if m else 0

    def abrir(self):
        with self.lock:
            if self.cap is not None:
                self.cap.release()
            self.cap = cv2.VideoCapture(self.numero(), cv2.CAP_V4L2)
            # MJPG suele dar mas fps en webcams USB
            self.cap.set(cv2.CAP_PROP_FOURCC, cv2.VideoWriter_fourcc(*"MJPG"))
            return self.cap.isOpened()

    def set_resolucion(self, w, h):
        with self.lock:
            if self.cap:
                self.cap.set(cv2.CAP_PROP_FRAME_WIDTH, w)
                self.cap.set(cv2.CAP_PROP_FRAME_HEIGHT, h)

    def leer(self):
        with self.lock:
            if self.cap is None or not self.cap.isOpened():
                return None
            ok, frame = self.cap.read()
            if not ok:
                return None
            self.ultimo_frame = frame
            return frame


cam = None
CAPTURAS_DIR = os.path.join(os.path.dirname(os.path.abspath(__file__)), "capturas")
os.makedirs(CAPTURAS_DIR, exist_ok=True)


# Utilidades V4L2 (via v4l2-ctl) ----------------------------------------------
def tiene_v4l2():
    return shutil.which("v4l2-ctl") is not None


def listar_controles():
    """Devuelve lista de dicts con los controles ajustables de la camara."""
    if not tiene_v4l2():
        return []
    try:
        out = subprocess.run(
            ["v4l2-ctl", "-d", cam.device, "--list-ctrls"],
            capture_output=True, text=True, timeout=5,
        ).stdout
    except Exception:
        return []
    controles = []
    # Ej:  brightness 0x00980900 (int): min=-64 max=64 step=1 default=0 value=0
    patron = re.compile(
        r"^\s*(\w+)\s+0x[0-9a-f]+\s+\((\w+)\):\s*(.*)$")
    for linea in out.splitlines():
        m = patron.match(linea)
        if not m:
            continue
        nombre, tipo, resto = m.groups()
        c = {"nombre": nombre, "tipo": tipo}
        for clave in ("min", "max", "step", "default", "value"):
            mm = re.search(rf"{clave}=(-?\d+)", resto)
            if mm:
                c[clave] = int(mm.group(1))
        if "flags=inactive" in resto:
            c["inactivo"] = True
        controles.append(c)
    return controles


def fijar_control(nombre, valor):
    if not tiene_v4l2():
        return False, "v4l2-ctl no instalado (sudo apt install v4l-utils)"
    try:
        r = subprocess.run(
            ["v4l2-ctl", "-d", cam.device, "--set-ctrl", f"{nombre}={valor}"],
            capture_output=True, text=True, timeout=5,
        )
        if r.returncode != 0:
            return False, r.stderr.strip() or "error"
        return True, "ok"
    except Exception as e:
        return False, str(e)


# Rutas web -------------------------------------------------------------------
def generar_mjpeg():
    while True:
        frame = cam.leer()
        if frame is None:
            time.sleep(0.1)
            continue
        ok, jpg = cv2.imencode(".jpg", frame, [cv2.IMWRITE_JPEG_QUALITY, 80])
        if not ok:
            continue
        yield (b"--frame\r\nContent-Type: image/jpeg\r\n\r\n" + jpg.tobytes() + b"\r\n")


@app.route("/")
def index():
    return render_template("index.html", device=cam.device)


@app.route("/video")
def video():
    return Response(generar_mjpeg(),
                    mimetype="multipart/x-mixed-replace; boundary=frame")


@app.route("/api/controles")
def api_controles():
    return jsonify({"v4l2": tiene_v4l2(), "controles": listar_controles()})


@app.route("/api/control", methods=["POST"])
def api_control():
    d = request.get_json(force=True)
    ok, msg = fijar_control(d["nombre"], d["valor"])
    return jsonify({"ok": ok, "msg": msg})


@app.route("/api/resolucion", methods=["POST"])
def api_resolucion():
    d = request.get_json(force=True)
    cam.set_resolucion(int(d["w"]), int(d["h"]))
    return jsonify({"ok": True})


@app.route("/api/foto", methods=["POST"])
def api_foto():
    frame = cam.ultimo_frame
    if frame is None:
        return jsonify({"ok": False, "msg": "sin imagen todavia"})
    nombre = f"foto_{dt.datetime.now():%Y%m%d_%H%M%S}.png"
    cv2.imwrite(os.path.join(CAPTURAS_DIR, nombre), frame)
    return jsonify({"ok": True, "archivo": nombre})


# Audio (microfono) via arecord -----------------------------------------------
audio_proc = None
audio_archivo = None


@app.route("/api/audio/start", methods=["POST"])
def audio_start():
    global audio_proc, audio_archivo
    if shutil.which("arecord") is None:
        return jsonify({"ok": False, "msg": "arecord no instalado (sudo apt install alsa-utils)"})
    if audio_proc and audio_proc.poll() is None:
        return jsonify({"ok": False, "msg": "ya se esta grabando"})
    audio_archivo = f"audio_{dt.datetime.now():%Y%m%d_%H%M%S}.wav"
    ruta = os.path.join(CAPTURAS_DIR, audio_archivo)
    cmd = ["arecord", "-f", "cd"]
    if app.config.get("AUDIO_DEV"):
        cmd += ["-D", app.config["AUDIO_DEV"]]
    cmd += [ruta]
    audio_proc = subprocess.Popen(cmd, stderr=subprocess.DEVNULL)
    return jsonify({"ok": True, "archivo": audio_archivo})


@app.route("/api/audio/stop", methods=["POST"])
def audio_stop():
    global audio_proc
    if audio_proc and audio_proc.poll() is None:
        audio_proc.terminate()
        audio_proc.wait(timeout=3)
        return jsonify({"ok": True, "archivo": audio_archivo})
    return jsonify({"ok": False, "msg": "no se estaba grabando"})


@app.route("/capturas/<path:nombre>")
def descargar(nombre):
    return send_from_directory(CAPTURAS_DIR, nombre, as_attachment=True)


# Arranque --------------------------------------------------------------------
def autodetectar():
    for n in range(0, 10):
        p = f"/dev/video{n}"
        if os.path.exists(p):
            return p
    return "/dev/video0"


def main():
    global cam
    ap = argparse.ArgumentParser(description="Panel web para camara/micro USB")
    ap.add_argument("--device", help="Nodo de la camara, ej /dev/video0")
    ap.add_argument("--audio", help="Dispositivo ALSA del micro, ej plughw:1,0")
    ap.add_argument("--host", default="0.0.0.0")
    ap.add_argument("--port", type=int, default=8000)
    args = ap.parse_args()

    device = args.device or autodetectar()
    cam = Camara(device)
    app.config["AUDIO_DEV"] = args.audio

    print(f"[*] Camara: {device}")
    if not cam.abrir():
        print(f"[!] No se pudo abrir {device}. Revisa el diagnostico:")
        print("    bash diagnostico.sh")
    print(f"[*] Abre en el navegador:  http://localhost:{args.port}")
    app.run(host=args.host, port=args.port, threaded=True)


if __name__ == "__main__":
    main()
