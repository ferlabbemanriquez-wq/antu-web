#!/usr/bin/env python3
"""Iconos de la web (pestaña, celular y manifest) a partir del logo de Antü.

Saca solo la flor dorada del logo (los píxeles dorados; el texto gris queda fuera)
y la pone sobre un cuadrado violeta de la marca, donde el dorado se ve bien chico.

Uso: python3 favicon.py <logo de Antü en jpg o png>   (marca-03.jpg de la carpeta MARCA7X7)
Deja en generador/iconos/: favicon.ico (16, 32 y 48), favicon-32.png, apple-touch-icon.png (180),
icono-192.png, icono-512.png e icono-maskable-512.png.
"""
import os
import sys

from PIL import Image, ImageChops, ImageDraw, ImageFilter

AQUI = os.path.dirname(os.path.abspath(__file__))
SALIDA = os.path.join(AQUI, "iconos")  # generar.py los copia a docs/
VIOLETA = (46, 39, 71)


def flor(origen):
    """La flor dorada recortada, con fondo transparente."""
    im = Image.open(origen).convert("RGB")
    r, g, b = im.split()
    # Dorado = rojo mucho más alto que azul; el gris y el blanco quedan en 0.
    alfa = ImageChops.subtract(r, b).point(lambda v: 0 if v < 25 else min(255, int((v - 25) * 255 / 70)))
    caja = alfa.getbbox()
    rgba = im.convert("RGBA")
    rgba.putalpha(alfa)
    rgba = rgba.crop(caja)
    lado = max(rgba.size)
    cuadro = Image.new("RGBA", (lado, lado), (0, 0, 0, 0))
    cuadro.paste(rgba, ((lado - rgba.width) // 2, (lado - rgba.height) // 2))
    return cuadro


def icono(fl, tam, margen, redondeo, engrosar=0):
    """Cuadrado violeta de tam px con la flor al centro."""
    escala = 4
    T = tam * escala
    fondo = Image.new("RGBA", (T, T), (0, 0, 0, 0))
    ImageDraw.Draw(fondo).rounded_rectangle((0, 0, T - 1, T - 1), radius=int(T * redondeo), fill=VIOLETA + (255,))
    adentro = int(T * (1 - 2 * margen))
    f = fl.resize((adentro, adentro), Image.LANCZOS)
    if engrosar:  # en 16 y 32 px el trazo fino se pierde: se engruesa un poco
        a = f.getchannel("A").filter(ImageFilter.MaxFilter(engrosar))
        f.putalpha(a)
    fondo.alpha_composite(f, ((T - adentro) // 2, (T - adentro) // 2))
    return fondo.resize((tam, tam), Image.LANCZOS)


def guardar(im, nombre):
    """PNG con paleta de 256 colores: mismo aspecto, ~4 veces más liviano."""
    im.quantize(256, method=Image.Quantize.FASTOCTREE, dither=Image.Dither.NONE).save(os.path.join(SALIDA, nombre), optimize=True)


def main():
    fl = flor(sys.argv[1])
    os.makedirs(SALIDA, exist_ok=True)
    chicos = {16: icono(fl, 16, .08, .18, 9), 32: icono(fl, 32, .08, .18, 7), 48: icono(fl, 48, .09, .18, 5)}
    chicos[48].save(os.path.join(SALIDA, "favicon.ico"), sizes=[(16, 16), (32, 32), (48, 48)], append_images=[chicos[16], chicos[32]])
    guardar(chicos[32], "favicon-32.png")
    # iPhone pone sus propias esquinas y no acepta transparencia: cuadrado lleno.
    guardar(icono(fl, 180, .14, 0).convert("RGB").convert("RGBA"), "apple-touch-icon.png")
    guardar(icono(fl, 192, .12, .2), "icono-192.png")
    guardar(icono(fl, 512, .12, .2), "icono-512.png")
    # Android recorta el icono «maskable» en círculo: flor dentro del 60 % del centro.
    guardar(icono(fl, 512, .2, 0), "icono-maskable-512.png")
    print("iconos en", SALIDA)


if __name__ == "__main__":
    main()
