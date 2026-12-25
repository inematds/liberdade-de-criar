# Libertad de crear

**🇧🇷 [Português](README.md) · 🇺🇸 [English](README.en.md) · 🇪🇸 [Español](README.es.md)**

[![Libertad de crear](guia/assets/banner-es.jpg)](https://inematds.github.io/liberdade-de-criar/guia/es/)

![La herramienta cambia. La libertad de crear permanece.](aguia.png)

## Qué es

¿Cómo saber si una automatización ha mejorado? Dos reglas emiten la misma cantidad de alertas de ventas, pero una de ellas pasa por alto la caída en las ventas de arroz. Este kit permite comparar las decisiones, cambiar el criterio y verificar el resultado con cuatro casos ficticios. El ejemplo acompaña la reflexión de Nei Maldaner sobre el futuro del trabajo.

Quieres usar la IA sin perder la capacidad de decidir cómo se hace el trabajo, comprobar el resultado y cambiar de herramienta. Este kit incluye dos lecturas en PDF (lo que dijo Bill Gates sobre la IA y el trabajo en la entrevista con Decoder y la visión de Nei Maldaner), un laboratorio en el navegador con cuatro tiendas ficticias y tres reglas de alerta, y un playbook para repetir la prueba con tu hoja de cálculo. Puedes leer y experimentar sin cuenta y sin costo.

## 📖 Guía de uso

Guía completa (página de presentación y pasos detallados): **https://inematds.github.io/liberdade-de-criar/guia/es/**

## Lecturas y video

- [Bill Gates y el futuro del trabajo · PDF, 3 páginas](pdf/Bill_Gates_IA_e_Trabalho.pdf) (en portugués) — plazos estimados, ingresos, control y propósito.
- [INEMA — Libertad de crear · PDF, 6 páginas](pdf/INEMA_Liberdade_de_Criar.pdf) (en portugués) — de la conversación con la IA a la creación de sistemas independientes.
- [Episodio 1 · Bill Gates y la IA · 3 min 25 s · audio en portugués](https://www.youtube.com/watch?v=eRKnCsWFVrc)
- [Episodio 2 · Cómo mantener tu independencia con la IA · 4 min 20 s · audio en portugués](https://www.youtube.com/watch?v=_gE0Xv9NQQU)
- [Playbook de implementación](PLAYBOOK.es.md)

Los plazos citados son estimaciones de Bill Gates en la entrevista con Nilay Patel en Decoder (The Verge). Los niveles de autonomía son una interpretación de INEMA. El AL6 es una hipótesis. La demostración compara reglas elegidas por una persona.

## Instalación y uso

Descarga el ZIP en **Code → Download ZIP**, extrae el contenido y abre [laboratorio/index.html](laboratorio/index.html) en el navegador. Funciona sin cuenta y sin conexión a internet. Para repetir la prueba en Python 3, usa la biblioteca estándar.

## Cuánto cuesta

La guía, el laboratorio, las lecturas y el playbook son gratuitos, y el kit no cobra por uso. Solo necesitas una suscripción de IA, de Claude o de Codex, si quieres pegar la instrucción lista. Consulta el precio en el sitio oficial.

- **🧠 IA:** Lee el kit, explica las reglas, ejecuta la prueba con tu aprobación, propone un quinto caso y escribe una prueba nueva. Esto consume el límite de tu plan.
- **⚙️ Programa, sin IA:** El laboratorio funciona en el navegador, y la prueba de las tres reglas se ejecuta en Python 3 en tu computadora. Ninguno de los dos consume IA.

## Qué incluye el kit

Este kit te ayuda a aprender a revisar una regla de alerta antes de delegar el trabajo a la IA, viendo en una prueba pequeña qué acierta cada decisión y qué pasa por alto. Para eso, recibes lo siguiente:

**Las piezas principales**

- **[Laboratorio de alertas (pantalla en portugués)](laboratorio/index.html)**: compara tres reglas en cuatro tiendas ficticias y muestra avisos, falsas alarmas y caídas que quedaron sin aviso.
- **[Lectura (en portugués): Bill Gates, la IA y el trabajo](pdf/Bill_Gates_IA_e_Trabalho.pdf)**: resume en 3 páginas la entrevista de Bill Gates: los plazos que estima, ingresos, control y propósito.
- **[Lectura (en portugués): Libertad de crear](pdf/INEMA_Liberdade_de_Criar.pdf)**: presenta en 6 páginas la visión de Nei Maldaner: por qué seguir creando y cómo pasar del chat a tus propios sistemas.
- **[Guía práctica de la prueba](PLAYBOOK.es.md)**: enseña a armar la prueba, encontrar el punto de falla y repetirla con otros casos antes de automatizar los avisos.

**Qué más incluye**

- **[Prueba de las tres reglas en Python](laboratorio/alertas.py)**: lee la hoja de cálculo de ventas y muestra, para cada regla, los productos con aviso, las falsas alarmas y las pérdidas.
- **[Hoja de cálculo de ejemplo](laboratorio/vendas.csv)**: reúne cuatro productos ficticios con las ventas de ayer y de hoy, tienda abierta o cerrada y si la caída es real.
- **[Instrucción lista para tu IA](PLAYBOOK.es.md)**: le pide a la IA un quinto caso, con existencias agotadas, y una prueba que falla si una venta ausente cuenta como cero.
- **[Guía práctica en inglés y español](PLAYBOOK.en.md)**: lleva el mismo paso a paso de la prueba a quienes leen en inglés o en español.
- **[Verificación de las lecturas](SHA256SUMS)**: guarda el código de verificación de cada PDF, que permite comprobar si el archivo descargado está íntegro.

## El proceso de principio a fin

1. 🧠 Lee los dos PDF. Elige una decisión que te gustaría revisar antes de delegarla.
2. 🧠 Abre el laboratorio. Compara **«Volume mínimo» (Volumen mínimo)** y **«Calendário» (Calendario)**. Identifica el error antes de leer la explicación.
3. ⚙️ Ejecuta `python3 laboratorio/alertas.py` para comprobar las tres reglas en el [CSV](laboratorio/vendas.csv).
4. 🧠 Con «Calendário» (Calendario) activado, sube el mínimo de cuatro a cinco y observa qué alerta se pierde. Deshaz el cambio y explica el resultado.
5. ⚙️ Comprueba la integridad de las lecturas desde el directorio raíz con `sha256sum -c SHA256SUMS`.

## Instalación técnica

- **Requisitos previos.** Un navegador y Python 3 (solo la biblioteca estándar) para la prueba en la línea de comandos.
- **Archivos.** `laboratorio/index.html` (laboratorio sin conexión con los cuatro casos incorporados), `laboratorio/vendas.csv` (datos ficticios), `laboratorio/alertas.py` (compara las tres reglas), `pdf/` (las dos lecturas originales, en portugués), `SHA256SUMS` (sumas de verificación de los PDF), `guia/` (página de la guía en PT, `en/` y `es/`).
- **Prueba.** `python3 laboratorio/alertas.py` debe imprimir `Original • Café, Pão, Arroz` (1 alerta falsa, 0 omitidas), `Volume mínimo • Café, Pão` (1 alerta falsa, 1 omitida) y `Com calendário • Café, Arroz` (0 alertas falsas, 0 omitidas). En la salida, «Volume mínimo» (Volumen mínimo) corresponde al botón del laboratorio. `sha256sum -c SHA256SUMS` verifica los PDF.