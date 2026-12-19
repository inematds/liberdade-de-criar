# De la hoja de cálculo a una alerta que puedes verificar

**🇧🇷 [Português](PLAYBOOK.md) · 🇺🇸 [English](PLAYBOOK.en.md) · 🇪🇸 [Español](PLAYBOOK.es.md)**

El objetivo es comparar las decisiones de una rutina con casos ya conocidos y evitar que una reducción de avisos oculte un fallo. Usa un navegador y Python 3. Probado en Linux, sin servicios externos ni costes de ejecución en la nube.

```text
Ventas de ayer y hoy → mínimo → calendario → avisos
                                               ↓
Casos conocidos ────────────────────────→ comparación
```

## 1. Registra la referencia

En una carpeta vacía, crea la subcarpeta `laboratorio`. Guarda allí [vendas.csv](laboratorio/vendas.csv), codificado en UTF-8. Cada fila corresponde a un punto de venta distinto. Antes de ajustar el criterio, marca las caídas reales a partir de una revisión humana. En el ejemplo, el café y el arroz requieren un aviso. El pan corresponde a la tienda cerrada.

## 2. Reproduce la decisión

Guarda [alertas.py](laboratorio/alertas.py) junto a los datos. En la carpeta raíz, ejecuta `python3 laboratorio/alertas.py`. Si no se encuentra el archivo de ventas, comprueba que ambos archivos estén en la misma carpeta.

| Regla | Alertas | Falsas alarmas | Omisiones |
|---|---|---:|---:|
| Inicial | Café, pan y arroz | 1 | 0 |
| Mínimo de diez | Café y pan | 1 | 1 |
| “Calendário” (Calendario) | Café y arroz | 0 | 0 |

## 3. Busca el punto de fallo

Guarda [index.html](laboratorio/index.html) en la misma carpeta y ábrelo en el navegador. La página incluye los cuatro casos para funcionar sin conexión. Modificar el CSV solo afecta a la prueba de Python. Usa “Calendário” (Calendario) y compara los valores 4 y 5 con “Volume mínimo” (Volumen mínimo). Para volver al inicio, pulsa Regla inicial.

## 4. Haz un experimento independiente

Solicitud para un agente de programación

> Lee los cuatro casos y propón un quinto en el que una tienda abierta se haya quedado sin existencias. Distingue la falta de existencias de un error de lectura. Indica qué decisión requiere revisión humana y escribe una prueba que falle si la venta sin registrar se trata como cero. No envíes alertas reales.

Repite el ejercicio con una muestra aparte y registra el tiempo de revisión, las falsas alarmas y las omisiones. Antes de automatizar el envío, acuerda con el equipo quién puede interrumpirlo. Guarda los datos y la regla anterior para poder volver atrás. Este kit se ejecuta bajo demanda y no programa envíos.