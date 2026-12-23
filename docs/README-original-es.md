> Traducción al español del README de [HamRadioDude/NanoVNA-DipStick](https://github.com/HamRadioDude/NanoVNA-DipStick), de la época de DT-1.16 y Lite 0.16. Cubre el H4, el F V2 y otros equipos. Para lo último, mira el proyecto original. El README de este fork está [aquí](../README.md).

# Firmware «Dude Tested and Friends» para el NanoVNA-H4

Convierte un NanoVNA-H4 en un analizador de antenas de mano, fácil de usar: sujetaelo con los puertos arriba, elige una banda y lee la ROE. La calibración te lo va paso a paso con una flecha que señala el conector correcto.

Basado en [NanoVNA-D](https://github.com/DiSlord/NanoVNA-D) de DiSlord, que a su vez se basa en el [NanoVNA](https://github.com/ttrftech/NanoVNA) original de edy555.

**Reportes de fallos y peticiones de funciones: por favor, usa
[GitHub Issues](https://github.com/HamRadioDude/NanoVNA-DipStick/issues)**,
no los comentarios de YouTube ni el correo. Todo queda en un mismo sitio, nada
se olvida, y los demás pueden ver qué ya está reportado o previsto.
Desde DT-1.0 todas las pantallas son propias de DipStick; para las pantallas
completas del NanoVNA-D de serie, flashea el NanoVNA-D de serie.

**Versión actual: [DT-1.16](https://github.com/HamRadioDude/NanoVNA-DipStick/releases/tag/DT-1.16)** (probada en un H4 real, hardware 4.3_MS). Las versiones de prueba están en la página de Releases como pre-releases; las notas de cada una indican hasta dónde se ha probado, y [RELEASING.md](../RELEASING.md) explica cómo reportar que funciona. Las novedades de cada versión están en [CHANGELOG-DT.md](../CHANGELOG-DT.md).

**Estado del proyecto:** las funciones nuevas están en pausa una o dos semanas mientras se reformulan el almacenamiento de calibraciones y la memoria. Se agradecen correcciones de fallos y reportes de pruebas. Detalles: [issue #147](https://github.com/HamRadioDude/NanoVNA-DipStick/issues/147).

**Problema conocido en el H4:** instalar DT-1.16 encima del firmware de fábrica borra la calibración de fábrica ([issue #127](https://github.com/HamRadioDude/NanoVNA-DipStick/issues/127)). Haz primero la copia de seguridad de los pasos de instalación. Hay una corrección en pruebas para DT-1.17.

**Manual de usuario:** [DipStick User Manual (PDF)](../doc/DipStick-User-Manual.pdf), con fotos anotadas de cada pantalla.

**Respuestas rápidas:** las [FAQ](../FAQ.md) cubren qué unidad lleva qué archivo, cómo volver al firmware de fábrica, las calibraciones y las preguntas más frecuentes.

| Menú principal | Calibrar | Medidor de antenas | Barrido multibanda |
|---|---|---|---|
| ![Menú principal](../doc/dt/main-menu.png) | ![Calibrar](../doc/dt/calibrate-open.png) | ![Medidor de antenas](../doc/dt/antenna-check.png) | ![Barrido multibanda](../doc/dt/multi-band-scan.png) |

| Gráfica ROE | Carta de Smith | Medidor de cables | Test de coax |
|---|---|---|---|
| ![Gráfica ROE](../doc/dt/chart-swr.png) | ![Carta de Smith](../doc/dt/chart-smith.png) | ![Medidor de cables](../doc/dt/cable-check.png) | ![Test de coax](../doc/dt/coax-test.png) |

## DipStick Lite para el NanoVNA-H de 2,8"

¿Te has quedado con el **NanoVNA-H de 2,8"** en vez del H4? **DipStick Lite** lleva las herramientas de antena de DipStick a esa unidad: Medidor de antenas, Modo ajuste, Gráfica ROE, Medidor de cables, Test de coax y el asistente de calibración, en vertical con los puertos arriba y con las fuentes suaves de DipStick.

**Versión actual: [Lite 0.16](https://github.com/HamRadioDude/NanoVNA-DipStick/releases/tag/lite-0.16).** Cuatro unidades reales de 2,8" pasaron todas las comprobaciones en la última versión de prueba, y los archivos del lanzamiento son esos mismos archivos, byte a byte. Novedades en 0.16: MENU y BACK son la última tecla de abajo a la derecha, ADS-B 978 y 1090, las listas largas avisan cuando hay más, se corrigió el bloqueo al encender y Medidor de cables lee mejor los cables cortos.

**Dos archivos. Instala uno u otro:**

| Archivo | Carta de Smith | Soporte de tarjeta SD |
|---|---|---|
| `NanoVNA-H_DipStick-Lite-0.16.bin` | No | Sí |
| `NanoVNA-H_DipStick-Lite-0.16-smith.bin` | Sí | No |

El chip no da para los dos. El soporte de tarjeta SD en Lite significa los comandos de consola `sd_list`, `sd_read` y `sd_delete`, y ejecutar un `config.ini` desde una tarjeta al encender. Las pantallas de Lite nunca usan la tarjeta, así que a menos que uses esos comandos, el archivo con Smith no te quita nada. Si tu H tiene ranura para tarjeta, sácala para usar el archivo con Smith. Puedes alternar entre los dos archivos sin perder las calibraciones.

<img src="../doc/dt-lite/smith-chart.png" width="240" alt="Carta de Smith en DipStick Lite">

**Manual de usuario:** [DipStick Lite User Manual (PDF)](../doc/DipStick-Lite-User-Manual.pdf).

| Menú | Medidor de antenas | Modo ajuste | Gráfica ROE | Medidor de cables | Test de coax | Calibrar |
|---|---|---|---|---|---|---|
| ![Menú](../doc/dt-lite/menu.png) | ![Medidor de antenas](../doc/dt-lite/antenna-check.png) | ![Modo ajuste](../doc/dt-lite/tune.png) | ![Gráfica ROE](../doc/dt-lite/swr-chart.png) | ![Medidor de cables](../doc/dt-lite/cable-check.png) | ![Test de coax](../doc/dt-lite/coax-test.png) | ![Calibrar](../doc/dt-lite/calibrate.png) |

**Test de coax** (Lite 0.6+ y DT-1.06+): mide un cable con el extremo abierto y luego en corto, y calcula la impedancia (Z0) del cable, sin necesidad de longitud ni VF. Si introduces primero la longitud real, también calcula el factor de velocidad. Útil para líneas de alimentación raras o caseras.

- **Instalación:** ¿nuevo en esto? Sigue la [guía paso a paso](../INSTALL-Lite.md). En resumen, igual que en el H4 (abajo), con `NanoVNA-H_DipStick-Lite-x.y.bin`.
  Desde el firmware de fábrica, el modo de actualización (DFU) está en CONFIG → EXPERT SETTINGS → DFU.
  **Usa dfu-util en el H.** Muchos H muestran *NVM size 64 KB* en
  STM32CubeProgrammer aunque tienen los 128 KB completos, y
  STM32CubeProgrammer no escribe un archivo mayor que el tamaño que muestra. dfu-util
  no comprueba, y Lite se instala y conserva sus calibraciones en estas unidades
  ([issue #89](https://github.com/HamRadioDude/NanoVNA-DipStick/issues/89)). Si STM32CubeProgrammer muestra 128 KB puedes usarlo igualmente: haz copia de 128 KB (tamaño `0x20000`). Los dos comandos dfu-util para el H son:
  ```
  dfu-util -d 0483:df11 -a 0 -s 0x08000000:131072 -U h-backup.bin
  dfu-util -d 0483:df11 -a 0 -s 0x08000000:leave -D NanoVNA-H_DipStick-Lite-x.y.bin
  ```
  Nunca flashees el archivo del H4 en un H, ni el de Lite en un H4.
- **Modo de actualización**: Menú → Ajustes → Firmware (púlsalo dos veces), o mantén pulsado el jog al encender.
- **Calibraciones** ya guardadas en tu H no se borran. DipStick Lite usa las ranuras de calibración 0 (HF ALL, 1,5 a 31 MHz), 1 (VHF/UHF) y 2 (LoRa/33cm); calibra cada rango que uses antes de fiarte de una lectura.
- **Pantalla** y **Jog** en Ajustes giran la imagen al revés o invierten el jog, si tu H está montado de otro modo.
- **Puntos de barrido:** 101 por barrido (Medidor de antenas, Gráfica ROE, Medidor de cables, Test de coax, calibración), lo mismo que el firmware de fábrica en el H; la versión del H4 usa 201. Modo ajuste mide una frecuencia una y otra vez.
- **Funciones:** DipStick Lite está prácticamente completo en funciones. El chip del H se queda casi lleno (quedan unos 6 KB de sus 96 KB), así que de aquí en adelante Lite recibe correcciones de fallos y retoques menores. Las funciones nuevas van primero a la versión del H4 y llegan a Lite solo si caben. El H4 aún tiene margen.

## Otro hardware: NanoVNA-F V2 (experimental)

¿Tienes un **NanoVNA-F V2** de SYSJOINT (pantalla de 4,3", hasta 3 GHz)? Hay un puerto en marcha en [`NANOVNA_F_V2/`](../NANOVNA_F_V2/): DipStick como firmware propio para esa placa, instalado a través de su propia unidad de actualización. La versión experimental actual, **V0.17**, es una pre-release en la página de Releases. Hay dos archivos: las placas Rev.D llevan `NanoVNA-FV2_DipStick-V0.17.bin` y las Rev.C llevan `NanoVNA-FV2-RevC_DipStick-V0.17.bin` (la pantalla About del firmware de fábrica muestra cuál tienes en su línea Hardware). Renombra el archivo a `update.bin` y cópialo a la unidad de actualización. Las unidades F V2 se fabrican con varios paneles LCD distintos: comprueba la nota del ID de pantalla en su README antes de instalar. Su README tiene los pasos completos de instalación, cómo volver al firmware de fábrica y lo que se sabe del hardware.

**Manual de usuario:** [DipStick for NanoVNA-F V2 User Manual (PDF)](../doc/DipStick-FV2-User-Manual.pdf).

**NanoVNA-F V3:** existe una versión experimental para él, `NanoVNA-FV3_DipStick-V0.2.bin`, como pre-release. Nadie del proyecto tiene un V3: se escribió a partir de lo que el firmware de fábrica del V3 envía a sus chips y se comprobó contra ese firmware en un emulador. La primera versión, V0.1, ha funcionado en un V3 real (placa Rev.B con sintetizadores tipo MAX, ID de pantalla 008000, probado por anribeson): la pantalla y el táctil funcionan, calibra, leyó antenas conocidas y una carga de 50 ohm correctamente, y volver al firmware de fábrica funcionó. La V0.2 también ha funcionado en una placa Rev.D con sintetizadores tipo LMX (probado por DirtyOptics): calibración, Medidor de antenas, Barrido multibanda y Medidor de cables funcionaron. Si tienes un V3 y quieres probar, lee primero [la sección V3 del README del puerto](../NANOVNA_F_V2/README.md#nanovna-f-v3-experimental-build).

El F V2 se vende con firmware cerrado. Lo más probable es que desde el principio debiera haber sido de código abierto: el NanoVNA-F anterior llevaba una versión FreeRTOS del firmware NanoVNA de edy555, GPL, y ese código [se publicó](https://github.com/flyoob/NanoVNA-F). En cualquier caso, ahora tiene firmware abierto: este puerto, junto con todo lo que hemos aprendido sobre la placa.

## Otro hardware: el NanoVNA-F original (experimental)

¿Tienes el **NanoVNA-F original** (la unidad de 4,3" de BH5HNU / Deepelec, también vendida como **DeepVNA 101**)? Tiene su propia versión de DipStick, **V0.1**, una pre-release en la página de [Releases](https://github.com/HamRadioDude/NanoVNA-DipStick/releases): `NanoVNA-F_DipStick-V0.1.bin`. Tiene las mismas pantallas que la versión del F V2 y cubre de 50 kHz a 1,3 GHz. **No** es para el NanoVNA-F V2 ni el V3.

Nadie del proyecto tiene ninguno, así que se creó a partir del código fuente publicado por el fabricante ([flyoob/NanoVNA-F](https://github.com/flyoob/NanoVNA-F), GPL v3) y lo probaron sus dueños. El primer día funcionó en seis unidades, hardware 2.3, 3.1 y 3.2: calibración, una carga de 50 ohm y antenas comparadas contra un RigExpert, otro NanoVNA y el firmware de fábrica (probado por bazatheman0, rioent, R1ch1e-Lee, N7SIX, Flying-Pit y dylanmc, issue #52). El hardware 2.2 no se ha probado. Aún no hay enlace USB con programas de PC.

Instálalo igual que la versión del F V2: renombra el archivo a `update.bin`, mantén pulsada la tecla del centro al encender y cópialo a la unidad que aparezca. Detalles y cómo volver al firmware de fábrica: [NANOVNA_F/README.md](../NANOVNA_F/README.md).

## Otro hardware: NanoVNA V2_2 (puerto no oficial)

¿Tienes un **NanoVNA V2_2** (por ejemplo el Zeenko SAA-2N, pantalla de 4", hasta 3 GHz)? **ukbodypilot** ha portado DipStick a él, funcionando sobre el firmware NanoVNA V2 abierto: [ukbodypilot/NanoVNA-V2-DipStick](https://github.com/ukbodypilot/NanoVNA-V2-DipStick). Usa las mismas pantallas de DipStick mediante la opción de compilación `DT_V2` de este repositorio, así que sigue las versiones de DipStick. Es un puerto no oficial: descárgalo y reporta sus fallos allí, no aquí.

## Funciones

- **Vertical, puertos arriba**, como un analizador de mano. Texto grande y suave (Atkinson Hyperlegible), fácil de leer a la distancia de un brazo.
- **Asistente de calibración**: una flecha señala PORT 1, luego ABIERTO, CORTO, CARGA. Si conectas la pieza equivocada te lo avisa («Eso se lee como un ABIERTO»). Las calibraciones se guardan por rango: HF todas las bandas, VHF/UHF, LoRa/33cm, o una banda.
- **Medidor de antenas**: ROE grande en tu frecuencia objetivo con valoración de cinco estrellas, la mejor ROE y dónde está (avisa si la resonancia se pasa del borde del barrido), impedancia en el objetivo, ancho de banda 2:1, ROE en los dos extremos de la banda y una pista de **alargar / acortar**. **MODO** (tócalo o pulsas el jog) mueve el objetivo a la parte CW, digital, SSB, AM o FM del plan de bandas de tu región UI (Ajustes → Región UI).
- **Presintonías de banda**: de 160m a 23cm, LoRa 433/868/915, Airband, MURS, Marítima, GMRS/FRS y CB. Cada una muestra qué calibración guardada la cubre.
- **Banda ▲ / ▼**: las flechas a cada lado de BANDA en el Medidor de antenas saltan a la siguiente banda (30m → 20m, 10m → 6m), sin menús.
- **Gráficas**: ROE, Smith (con el círculo 2:1) y R + jX a lo largo de la banda, con un marcador que mueves con el jog o un toque: frecuencia, ROE, impedancia y pérdida de retorno en el marcador.
- **Medidor de cables**: longitud de coaxial (pies o metros, a partir del factor de velocidad del tipo de coaxial: elige un cable de la lista o teclea el tuyo), pérdidas en la banda que estés usando, una tabla de pérdidas para cada banda de 160m a 70cm más LoRa 868 y 915 (con calibración LoRa), también por 100 ft / 100 m, y si el extremo está abierto o en corto, con la distancia hasta un corto.
- **Test de coax**: la impedancia (Z0) de un cable, medida con el extremo abierto y luego en corto (Z0 = raíz cuadrada de Z abierto × Z corto, así que no hacen falta longitud ni VF). Si introduces la longitud real, también calcula el factor de velocidad; USE VF la guarda como VF personalizado del Medidor de cables. Útil para coaxial sin marcas y líneas caseras.
- **Barrido multibanda**: mejor ROE y frecuencia en cada banda de un grupo, para antenas multibanda, cada una con valoración de hasta cinco estrellas.
- **Modo ajuste**: una frecuencia, en vivo. ROE grande con valoración de cinco estrellas, impedancia, L o C en serie, pérdida de retorno, |Z|, fase y Q, y un indicador de ROE con marca de la mejor lectura, para ajustar un acoplador, una vertical o una red de acoplamiento. El jog o las teclas - / + mueven la frecuencia, o pulsa FREQ para teclear una (p. ej. 14,074 MHz).
- **Copia de calibraciones en SD** (hardware H4 4.3 y posteriores): Ajustes > Back up to SD guarda cada calibración en la carpeta `DIPSTICK` de la tarjeta; Restore from SD las recupera. Sin nada calibrado, DipStick las carga desde la tarjeta en el primer arranque.
- **Resultados guardados**: SAVE una lectura en el Medidor de antenas (se conservan las 10 más recientes) y luego COMPARE la dibuja debajo de un barrido en vivo de la misma banda: antes y después de un ajuste, una tormenta o una línea de alimentación nueva.
- **Calibraciones de inicio integradas** (HF, VHF/UHF, LoRa/33cm), para que un H4 recién flasheado mida enseguida. Son aproximadas y dicen STARTER; calibrar un rango con tu propio equipo sustituye su calibración de inicio. (Antes de DT-1.03 tenían ABIERTO y CORTO intercambiados; mira el changelog. Haz siempre la tuya.)
- **Páginas de ayuda**: toca el título de una pantalla con un **?** para ver qué hace esa pantalla.
- **Referencia de 75 Ω** (Ajustes) para coaxial de TV y antenas de 75 Ω.
- Arranca en la **última banda que usaste**.
- **Cinco temas**: DT (negro y amarillo), rojo nocturno, luz del día, verde fósforo y apto para daltónicos. Además brillo, orientación de pantalla, dirección del jog, calibración táctil, chip generador y modo de actualización de firmware en Ajustes.
- Avisa cuando no hay nada conectado, cuando la respuesta es plana (dummy load o coaxial con pérdidas) y cuando no hay calibración.
- Un pequeño huevo de Pascua, escondido en la pantalla Acerca de.

## Instalación

Hardware: **NanoVNA-H4** (STM32F303, pantalla de 4"). Para el NanoVNA-H de 2,8", mira *DipStick Lite* arriba.

Flashear no puede dañar un H4: el modo de actualización (DFU) está integrado en el chip y no se puede borrar, así que un flasheo que sale mal siempre es recuperable (mira *Si no arranca* abajo). DipStick es una versión de prueba y, como cualquier firmware de terceros, lo instalas **bajo tu responsabilidad**.

**Antes de empezar**

1. Descarga `NanoVNA-H4_DT-x.y.bin` de [Releases](https://github.com/HamRadioDude/NanoVNA-DipStick/releases). Comprueba su SHA-256 contra el de la página del lanzamiento, y asegúrate de que es el archivo del **H4** (el archivo del NanoVNA-H deja un H4 con la pantalla en blanco).
2. Carga el H4 y usa un buen cable USB de datos. No lo desconectes mientras flasheas. ¿No sabes si el cable lleva datos? Conecta la unidad mientras funciona con normalidad y fíjate si aparece un puerto serie nuevo. Si no aparece nada, el cable es solo de carga.
   - Windows: un puerto COM nuevo en el Administrador de dispositivos → Puertos.
   - Mac: `ls /dev/cu.usbmodem*`
   - Linux: `ls /dev/ttyACM*`
3. Pon el H4 en modo de actualización (DFU). La pantalla se queda oscura.
   - Desde DipStick: Ajustes → Firmware update (púlsalo dos veces).
   - Desde el firmware de fábrica, para una primera instalación: CONFIG → EXPERT SETTINGS →
     DFU → RESET AND ENTER DFU.
   - O mantén pulsado el jog al encender.
   - O, con la unidad conectada y en marcha, abre su puerto serie en un programa de terminal (por ejemplo `screen /dev/cu.usbmodem*` en un Mac) y escribe `reset dfu`, luego Enter. Esto funciona desde el NanoVNA-D de serie y desde DipStick.

**Elige una herramienta de flasheo**

| | dfu-util | STM32CubeProgrammer |
|---|---|---|
| Funciona en | Linux, Mac, Windows | Windows, Mac, Linux |
| Sirve para | todo H4 | solo los H4 que muestran **256 KB** (paso 2) |
| Cómo | tres comandos | hacer clic |

¿Dudas? Usa dfu-util: funciona en todo H4, y no hace falta saber si el tuyo es de 128 KB o 256 KB.

**dfu-util**

1. Instálalo:
   - **Linux**: `sudo apt install dfu-util` (Debian, Ubuntu, Raspberry Pi OS),
     `sudo dnf install dfu-util` (Fedora) o `sudo pacman -S dfu-util` (Arch).
   - **Mac**: `brew install dfu-util`.
   - **Windows**: descomprime los [binarios de dfu-util](https://dfu-util.sourceforge.net/releases/dfu-util-0.11-binaries.tar.xz)
     (7-Zip abre `.tar.xz`) y ejecuta los comandos de abajo en su carpeta `win64`.
2. Con el H4 en modo de actualización, comprueba que dfu-util lo ve:
   ```
   dfu-util -l
   ```
   Debería listar un dispositivo `[0483:df11]`. Si no:
   - **Linux**: si lo lista pero no puede abrirlo (`LIBUSB_ERROR_ACCESS`
     o un error de permisos), pon `sudo` delante de este comando y de los dos
     siguientes.
   - **Windows**: instala el controlador WinUSB para «STM32 BOOTLOADER» con
     [Zadig](https://zadig.akeo.ie/) y vuelve a intentarlo.
   - **Cualquier sistema**: comprueba que el cable lleva datos y que la pantalla está oscura
     (modo de actualización).
3. Haz copia de seguridad (firmware, ajustes y calibraciones):
   ```
   dfu-util -d 0483:df11 -a 0 -s 0x08000000:262144 -U h4-backup.bin
   ```
4. Flashea:
   ```
   dfu-util -d 0483:df11 -a 0 -s 0x08000000:leave -D NanoVNA-H4_DT-x.y.bin
   ```
   En un Mac, dfu-util puede quedarse en `Transitioning to dfuMANIFEST state` y no
   volver. Si muestra `File downloaded successfully` y la pantalla se ha
   encendido, el flasheo está hecho: pulsa Ctrl-C.

**STM32CubeProgrammer** (gratis de ST)

1. Elige **USB** y luego **Connect**.
2. Mira **Target information → NVM size**:
   - **256 KB**: continúa abajo.
   - **128 KB**: para aquí y usa dfu-util. CubeProgrammer no escribe
     DipStick en estas unidades (*«Operation exceeds memory limits»*), y puede que tampoco copie
     tus calibraciones. Mira *Unidades de 128 KB* abajo.
3. **Copia de seguridad**: en la pestaña Device memory, dirección `0x08000000`, tamaño `0x40000`
   (256 KB), **Read**, luego **Save as** `h4-backup.bin`.
4. **Erasing & Programming**: el `.bin`, dirección de inicio `0x08000000`,
   **Start Programming**. Deja «Full chip erase» sin marcar (borra tus
   calibraciones), y nunca toques los **Option bytes** (puede bloquear el chip).

**Después de flashear**: apágalo y enciéndelo. Comprueba que Ajustes → Generator chip coincide con el chip oscilador de tu H4; las actualizaciones pueden reiniciarlo. La mayoría de las unidades nuevas son MS5351; la versión de hardware **4.4_ZK** (en la etiqueta trasera) es **SWC5351**.

### Unidades de 128 KB

El chip del H4 viene en versión de 128 KB y de 256 KB hechas con el mismo silicio; ST solo garantiza los primeros 128 KB en la más barata. Toda compilación del H4, incluido el NanoVNA-D de serie, usa los 256 KB completos (los ajustes y las calibraciones viven al final), así que estas unidades ya dependen de esa memoria, y normalmente funcionan. STM32CubeProgrammer muestra cuál tienes, y es la única herramienta a la que le importa: dfu-util flashea ambos igual, así que con dfu-util no hace falta saberlo. DipStick se ha probado en unidades de 256 KB; en una unidad que reporte 128 KB es **bajo tu responsabilidad**. Se ha reportado que una unidad de 128 KB pierde sus calibraciones al apagarla (issue #34): DipStick comprueba cada guardado y te lo dice en la pantalla Calibrado cuando el flash no lo ha conservado. Si a ti te pasa, añade tu versión de hardware a ese issue.

### Si no arranca

Mantén pulsado el jog al encenderlo: la pantalla se queda oscura y el H4 está en modo de actualización. Flashea tu copia (`h4-backup.bin`, igual que flasheaste DipStick), DipStick otra vez, o el archivo del H4 de los [lanzamientos de NanoVNA-D](https://github.com/DiSlord/NanoVNA-D/releases).

### ¿Hace falta cargar calibraciones?

No: puedes medir enseguida. Con lo que empiezas depende de lo que ya hubiera:

| Tu H4 antes de instalar | Qué hace DipStick al primer arranque | Se muestra como |
|---|---|---|
| Ya lleva DipStick 0.8 o posterior | Conserva tus calibraciones | tus rangos |
| Firmware de fábrica o DipStick 0.6, con una calibración guardada (la mayoría de los H4 nuevos vienen con una) | La importa una vez | **IMPORTED** |
| Una tarjeta SD con una carpeta `DIPSTICK` de archivos `.CAL` | Los carga, si no encontró otra cosa | **FROM SD** |
| Algún rango sin calibración (HF, VHF/UHF, LoRa/33cm) | Usa la calibración de inicio integrada para él | **STARTER** |

Las bandas fuera de esos rangos (23cm) muestran **SIN CAL** hasta que las calibres: es normal, no es un fallo. Pulsa **CAL** en la banda (o Menú principal → Calibrar) y sigue la flecha: ABIERTO, CORTO, CARGA con el kit que venía con el H4. Un minuto por rango, y después todas las bandas del rango están listas.

Las calibraciones STARTER, IMPORTED y FROM SD vienen de otra unidad (o de la de rango completo de fábrica): funcionan, pero son aproximadas. Para las mejores lecturas, calibra cada rango que uses con tu propio equipo y cables. Después **Ajustes → Back up to SD** guarda una copia en la tarjeta.

Conserva tus calibraciones al flashear: usa el comando `dfu-util` de arriba tal cual, o no marques «Full chip erase» en STM32CubeProgrammer.

Para volver al firmware de fábrica, flashea tu copia o el archivo del H4 de los [lanzamientos de NanoVNA-D](https://github.com/DiSlord/NanoVNA-D/releases).

**Qué cambia respecto al firmware de serie en la compilación del H4:** desde DT-1.0 no hay Modo clásico: las pantallas, menús y teclados del NanoVNA-D no están compilados, y DipStick dibuja todo (eso liberó unos 30 KB para las funciones de arriba). Los barridos llegan hasta 201 puntos en vez de 401 (de sobra para antenas; el Barrido multibanda usa 51 por banda, Modo ajuste una frecuencia), y la consola serie en los pines de la cabecera interna está desactivada. USB no cambia, así que programas de PC como NanoVNA-Saver y NanoVNA-App se conectan como siempre y pueden seguir manejando barridos completos. Para las pantallas de serie o trabajo de laboratorio de 401 puntos, flashea el NanoVNA-D de serie.

## Inicio rápido

1. **Menú principal → Calibrar → HF todas las bandas.** Sigue la flecha: ABIERTO, CORTO,
   CARGA en PORT 1 (arriba a la derecha con los puertos mirando hacia arriba). Un minuto, una vez.
   (Te puedes saltarlo al principio: la calibración STARTER da lecturas aproximadas.)
2. **Medidor de antenas → BANDA → HF → 20m.** Lee el número grande. Las teclas ▲ / ▼
   a cada lado de BANDA saltan a la siguiente banda.
3. Gira el jog para mover la frecuencia objetivo, sigue la pista de ACORTAR / ALARGAR, barre otra vez.

Calibra en el punto donde se conecta tu antena (el final de tu cable o adaptador). Repítela cuando cambies cables o adaptadores.

## Controles

| | Jog arriba / abajo | Pulsar jog | Jog mantenido |
|---|---|---|---|
| Listas | mover selección | abrir | atrás |
| Medidor de antenas | mover frecuencia objetivo | menú principal | menú principal |
| Modo ajuste | mover frecuencia | tamaño de paso siguiente | menú principal |
| Teclado de frecuencia | | introducir en MHz | volver a Modo ajuste |
| Gráficas | mover marcador | gráfica siguiente | menú principal |
| Medidor de cables | tipo de coaxial | medir | menú principal |
| Páginas de ayuda | | atrás | atrás |

Mantén el jog hacia arriba o abajo para seguir moviéndote; cuanto más lo mantienes, más rápido va. Las teclas blandas de la parte inferior y las filas de la lista también funcionan por toque. En el Medidor de antenas, toca la fila OBJETIVO para poner el objetivo de nuevo en el centro de la banda; en una gráfica, toca para poner el marcador allí. Toca un título con un **?** para obtener ayuda. (Mantener el jog *pulsado* al encender entra en el modo DFU en el H4.)

## Compilación

```
git clone https://github.com/HamRadioDude/NanoVNA-DipStick.git
cd NanoVNA-DipStick
make TARGET=F303          # build/H4.bin  (DipStick, NanoVNA-H4)
make TARGET=F072          # build/H.bin   (DipStick Lite, NanoVNA-H de 2,8")
```
Necesita `arm-none-eabi-gcc` (probado con 13.2). Ejecuta `make clean` entre los dos objetivos.
Con la unidad en modo de actualización, `make TARGET=F303 flash` (o `TARGET=F072`) escribe la compilación con dfu-util.

### Mapa del código fuente

| Archivo | Qué hace |
|---|---|
| `vna_modules/dt_ui.c` | Interfaz vertical: navegación, entrada jog/táctil, asistente de calibración, barrido multibanda, Medidor de cables, ayuda |
| `vna_modules/dt_screens.c` | Dibuja cada pantalla a partir de un modelo de datos simple; temas |
| `vna_modules/dt_gfx.c` | Lista de display renderizada en tiras, texto con bordes suaves |
| `vna_modules/dt_analyzer.c` | Análisis de resonancia de ROE, longitud/pérdidas de cable, referencia de 75 Ω, presintonías de banda, búsqueda de calibración guardada |
| `vna_modules/dt_plot.c` | Lo que la compilación del H4 conserva de `plot.c` (DipStick dibuja cada pantalla) |
| `vna_modules/dt_starter.c` | Calibraciones de inicio integradas (datos generados) |
| `vna_modules/dt_fonts.c` | Mapas de bits de fuentes generados (mira `tools/dtfont.py`, `vna_modules/FONTS-LICENSE.md`) |
| `vna_modules/dtl_ui.c` | DipStick Lite (NanoVNA-H): todas las pantallas, dibujadas con las funciones de texto y relleno de texto del LCD de serie |
| `tools/sim/dt_sim.c` | Simulador de PC: ejecuta el código real de UI y analizador contra una antena simulada, piezas de calibración, jog, táctil y LCD |

### Pruebas en un PC

```
cd tools/sim
gcc -O1 -w -I../.. -I../../vna_modules -o dt_sim dt_sim.c ../../vna_modules/dt_screens.c \
    ../../vna_modules/dt_gfx.c ../../vna_modules/dt_fonts.c -lm
mkdir -p out && ./dt_sim
```
Recorre cada pantalla y camino (calibración con piezas equivocadas, bandas, barrido multibanda, gráficas, un coaxial simulado para el Medidor de cables, ajustes, ayuda) y guarda capturas en `out/`.

DipStick Lite tiene su propio simulador, que además comprueba que un barrido redibuja la pantalla en su sitio sin borrarla:
```
cd tools/sim
gcc -O1 -w -o dtl_sim dtl_sim.c -lm
mkdir -p out_lite && ./dtl_sim
```

## Gracias, RigExpert

RigExpert escribió una reseña cuidadosa de DipStick:
[Un análisis detenido del firmware DipStick](https://rigexpert.com/news/a-poor-mans-rigexpert-a-close-look-at-the-dipstick-firmware-for-nanovna-h4-december-11-2026-%C2%B7-rigexpert-ukraine-dipstick-makes-the-nanovna-h4-much-easier-to-use-but-it-does-not-turn-it-i/).
Gracias. Su idea principal es correcta: DipStick cambia la pantalla, no el instrumento. Este proyecto no está afiliado a RigExpert.

## Créditos y licencias

- Firmware: GPL v3 o posterior, igual que NanoVNA-D. Mira las cabeceras del código fuente.
- NanoVNA-D de DiSlord; NanoVNA original de edy555 (ttrftech).
- Banda al encender y presintonías CB / 23cm: ideas de
  [NanoAnalyzer](https://github.com/pcpackrat/NanoAnalyzer) de pcpackrat.

### Colaboradores

Gracias a todos los que han probado, reportado y compilado DipStick.

**Código y documentos**

- **whelgeson**: la lista de coaxiales y el factor de velocidad personalizado en Medidor de cables
  (PR #8), la corrección de dfu-util para «Operation exceeds memory limits» (issue #7), y
  los objetivos MODO del Medidor de antenas con planes de bandas de región UI (PR #12).
- **ukbodypilot**: el puerto de NanoVNA V2_2, la opción de compilación `DT_V2` (PR #14) y
  la foto del puerto propio de ese puerto (PR #21).
- **ruchirguitar**: en Lite, Resumen HF (PR #43), mantén el jog para seguir moviéndote
  (PR #41), el ajuste Al encender (PR #42) y la corrección del toque en filas ocultas (PR #39);
  y capturas USB que salían revueltas en vertical (PR #40).
- **raveofthewaves**: el desbordamiento de la pantalla de calibración, encontrado ejecutando
  los simuladores con sanitizers (PR #38); las herramientas de prueba y tamaño de Lite (PR #58),
  compilación más pequeña (PR #59) y dibujo de texto más rápido (PR #61); `touchcal` y
  `touchtest` por USB (PR #60); y los reportes del bloqueo de `capture` (issue #80).
- **olibob**: la compilación de NanoVNA-F V2 para unidades Rev.C (PR #47) y el indicativo
  en su menú principal (PR #55), ambos ejecutados en una unidad Rev.C.
- **tanganyika**: la asignación UK de 60m para la Región UI 1 (PR #78), la nota de Test de coax
  que faltaba en el menú principal (PR #75), y una sección dfu-util para cada
  sistema, con pasos de Linux (PR #81).
- **Specter242**: la corrección de los programas de PC que congelan el H4 (pull request #35),
  el nombre de placa que permite a NanoVNA-Saver barrer Lite hasta 1,5 GHz (PR #36), y el
  límite de tiempo para esperar a que el táctil se suelte (pull request #37).
- **pid1**: en Lite, el submenú Ajustes (PR #98) y teclas de lista que mueven una
  página cada vez (PR #96); encontrar, rastrear y probar el bloqueo de `touch` y
  `release` (issue #93); pruebas en hardware de Lite 0.13 y 0.14; y correcciones de
  instalación y compilación en este README (PRs #91, #92).
- **bazatheman0, rioent, R1ch1e-Lee, N7SIX, Flying-Pit, dylanmc**: ejecutaron la comprobación
  de hardware del NanoVNA-F original y la primera compilación de DipStick para él en sus propias unidades,
  en horas, con fotos y comparaciones (issue #52).
- **chevybowtie**: ADS-B 978 y 1090 en el Medidor de antenas, en la compilación del F V2 desde
  V0.17 (pull request #104).
- **qetuo**: pruebas y reportes de issues (flechas de banda hacia bandas sin calibrar,
  contornos de botones en los temas oscuros, ROE en el objetivo como lectura principal,
  comprobación de calibración de 23cm) e investigación del chip generador (PR #6).

**Pruebas y reportes**

- **NickLD**: encontró y midió el fallo de calibración LoRa/33cm en un H de 2,8",
  y confirmó la corrección (issue #72).
- **Damien0505**: encontró y rastrió el aviso del paso ABIERTO en unidades con señal
  en crudo pequeña (issue #45).
- **cbyrdmo**: ejecutó DT-1.14 y DT-1.15 en un H4 real (issue #73).
- **anribeson**: pidió el puerto de NanoVNA-F V3 y fue el primero en ejecutarlo en
  un V3 real (issues #50, #53). **DirtyOptics**: el primer reporte de V0.2, en una
  unidad Rev.D (issue #53).
- **sorensandvold-spec**, **SergiuEpure** y **M0MBN**: reportes de pantalla y de
  actualización del NanoVNA-F V2, y pruebas en unidades con otras pantallas y placas Rev.C
  (issues #30, #33, #49).
- **pelakuti**, **timborn** y **Steven80808**: reportes de funcionamiento de otras
  unidades (issues #85, #82, #46).
- **K7BUX**: NanoVNA-Saver fallando en el H4 (issue #29).
- **dtpoirot-git**: el fallo del toque de calibración táctil (issue #19) y reportes de
  instalación en macOS (issues #16 a #18, #57).
- **Diaz-762**: el porcentaje de batería en Lite (issue #15).
- **Mesh Dealer Dave** (MeshedUpMeshHead): reportar el problema de flasheo de 128 KB
  con un registro claro (issue #7).
- **k2ece** y **ensjens**: reportar la pantalla táctil al revés (issue #5).
- **Kalib-KN4V**: reportar la pantalla al revés en NanoVNA-H con ST7789 (issue #9).
- **coreymckay4433** (YouTube): la idea de Test de coax (impedancia y factor de
  velocidad de un cable).
- **superLost2**: comprobación de regresión del recorte de texto en el borde derecho de DipStick Lite (PR #87).

¿Quieres ayudar? Mira [CONTRIBUTING.md](../CONTRIBUTING.md).

### Supporters

DipStick es gratis. Gracias a todos los que apoyan el canal en
[Buy Me a Coffee](https://buymeacoffee.com/hamradiodude): ustedes mantienen proyectos
como este.

### Licencias y fuentes

- Texto: Atkinson Hyperlegible del Braille Institute (SIL Open Font
  License 1.1), convertido a mapas de bits; símbolo de ohm de DejaVu Sans. Mira
  `vna_modules/FONTS-LICENSE.md`.
- README original de NanoVNA-D: [doc/README-NanoVNA-D.md](../doc/README-NanoVNA-D.md).

Sin afiliación con RigExpert ni con ningún fabricante de analizadores. Úsalo bajo tu responsabilidad; el NanoVNA emite una señal de muy baja potencia y no es para potencia de transmisor.

**Dude Tested** · 73
