# Changelog

Todos los cambios notables de este fork. El formato sigue a [Keep a Changelog](https://keepachangelog.com/es-ES/).

## [DipStick Lite ES 0.18] — rama `es-0.18` — 2026-12-23

Interfaz en español para el **NanoVNA-H (2.8")**, sobre la base DipStick **0.18** + LTO.
Firmware: **93.336 B** (quedan 4,8 KB libres de los 96 KB de código). Sim: **100/101**.

### Añadido — medidas nuevas
- **S21 / Filtros**: traza S21 en LOGMAG (canal CH1) con marcador, para medir pasabandas
  SAW o de cavidad conectando el filtro entre CH0 y CH1. Lee `measured[1]` directamente
  (`dt_s21_logmag_pt`), sin depender del bloque de análisis clásico.
- **Calibración de 2 puertos**: la calibración pasa de 3 a 5 pasos
  (ABIERTO / CORTO / CARGA / **SIN NADA**=ISOLN / **PUENTE**=THRU). `cal_done()` calcula los
  términos de error S21 (Et/EX) y el barrido corrige `measured[1]` → S21 exacto.
- **Doble marcador**: un toque en la gráfica coloca el marcador 2 (el jog mueve el 1);
  lectura Δ de frecuencia y Δ de dB. Útil para el ancho de banda a −3 dB de un filtro.
- **Multibanda**: tabla del mejor SWR por banda (`l_hf_best`) sobre el rango calibrado ancho
  (HF ALL o VHF/UHF), con desplazamiento.
- **Profi-lite**: traza S11 en **LOGMAG** (pérdidas de retorno) y en **FASE**
  (`vna_atan2f_deg`), con conmutación de formato y marcador.
- **Medidor LC (v1)**: L o C aproximado desde la reactancia S11 en el marcador
  (auto-detección: X>0 → L, X<0 → C). Componente en CH0; calibrar antes (OSL).
- **Temas de color**: tres paletas — Noche (ámbar), Clásico (verde), Día — en
  Ajustes > Tema, persistidas en `L_CFG_FLAGS`.

### Técnico
- Port de la interfaz española a la base 0.18 (merge de tres bandas en `dtl_ui.c`/`dtl_sim.c`).
- **LTO** activado por defecto (ahorra ~1,8 KB medidos).
- Fuentes con tildes: subconjunto espartano regenerado (`tools/dtlfont.py`, rango + acentos).
- `l_curve_db` parametrizado con lector (`rd`) para reutilizar la curva dB en S21 y Profi.

### Notas
- **TDR**: no incluido. La maquinaria iFFT (`fft`, `transform_domain`) existe en el clásico,
  pero `transform_domain` no compila en Lite y un TDR completo (barrido ancho + distancia +
  vista) no cabe de forma segura en los 4,8 KB libres sin una palanca de espacio arriesgada.
- La **exactitud de la calibración S21 y la corrección CH1** sólo se verifica en banco
  (el simulador no modela el CH1 ni patrones RF reales).
- El término «dummy load» se mantiene tal cual; la ROE se denomina **ROE** en la interfaz.
