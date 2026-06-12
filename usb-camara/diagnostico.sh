#!/usr/bin/env bash
# -----------------------------------------------------------------------------
# diagnostico.sh
# Identifica el artefacto USB (camara + microfono) en Linux y muestra que
# capacidades expone. EJECUTAR EN TU PROPIA MAQUINA, no en la nube.
# -----------------------------------------------------------------------------
set -u

linea() { printf '%s\n' "------------------------------------------------------------"; }

echo "### 1. Dispositivos USB conectados (lsusb)"
linea
if command -v lsusb >/dev/null 2>&1; then
    lsusb
else
    echo "  'lsusb' no instalado.  ->  sudo apt install usbutils"
fi
echo

echo "### 2. Camaras de video detectadas (V4L2)"
linea
if command -v v4l2-ctl >/dev/null 2>&1; then
    v4l2-ctl --list-devices 2>/dev/null || echo "  No se detectaron camaras V4L2."
else
    echo "  'v4l2-ctl' no instalado.  ->  sudo apt install v4l-utils"
    echo "  Nodos /dev/video* presentes:"
    ls -l /dev/video* 2>/dev/null || echo "    (ninguno)"
fi
echo

echo "### 3. Formatos y resoluciones de cada camara"
linea
if command -v v4l2-ctl >/dev/null 2>&1; then
    for dev in /dev/video*; do
        [ -e "$dev" ] || continue
        echo ">> $dev"
        v4l2-ctl -d "$dev" --list-formats-ext 2>/dev/null | sed 's/^/    /'
        echo
    done
else
    echo "  (instala v4l-utils para ver esto)"
fi
echo

echo "### 4. Controles ajustables de cada camara (brillo, foco, zoom...)"
linea
if command -v v4l2-ctl >/dev/null 2>&1; then
    for dev in /dev/video*; do
        [ -e "$dev" ] || continue
        echo ">> $dev"
        v4l2-ctl -d "$dev" --list-ctrls-menus 2>/dev/null | sed 's/^/    /'
        echo
    done
fi
echo

echo "### 5. Dispositivos de captura de AUDIO (microfonos)"
linea
if command -v arecord >/dev/null 2>&1; then
    arecord -l 2>/dev/null || echo "  No se detectaron capturadores de audio."
else
    echo "  'arecord' no instalado.  ->  sudo apt install alsa-utils"
fi
echo

echo "### 6. Mensajes recientes del kernel al conectar USB (dmesg)"
linea
if command -v dmesg >/dev/null 2>&1; then
    (sudo dmesg 2>/dev/null || dmesg 2>/dev/null) | grep -iE "usb|video|uvc|audio|snd" | tail -n 20 \
        || echo "  Sin permisos para dmesg (prueba con sudo)."
else
    echo "  dmesg no disponible."
fi
echo
linea
echo "Diagnostico terminado. Copiame esta salida si algo no aparece como camara."
