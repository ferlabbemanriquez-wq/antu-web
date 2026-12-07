# Web oficial de Clínica Antü

Sitio estático de **clinicaantu.com**, hecho por Hooku. Se publica con GitHub Pages desde la carpeta `docs/`.

## Cómo se cambia

1. Edita los textos en `generador/contenido.py` (tratamientos, preguntas, horario) o el estilo en `generador/estilo.css`.
2. Pon las fotos originales en `generador/fuentes/` (doctora-1.jpg, doctora-3.jpg y los casos de lipopapada; no se suben al repositorio).
3. Corre `python3 generador/generar.py "<carpeta Tratamientos>"`. La carpeta Tratamientos tiene los fotogramas de los videos.
4. Revisa `docs/` y sube el cambio. GitHub Pages lo publica solo.

Los iconos (favicon, celular y manifest) salen del logo con `python3 generador/favicon.py <marca-03.jpg>` y quedan en `generador/iconos/`. La letra Rubik se sirve desde la propia web (`generador/fuente/`) y el CSS va dentro de cada página, para que nada frene la carga.

## Reglas

- Nunca la cifra de un tratamiento: solo el valor de la evaluación.
- Lo dental se evalúa solo presencial.
- El botón Agendar va a `panel-antu.hooku.pro/reserva?t=<id del tratamiento en la ficha>`.
- Un solo botón principal por sección, tres tamaños de letra, todo lo que se toca de al menos 44 px y contraste de al menos 4,5:1.
