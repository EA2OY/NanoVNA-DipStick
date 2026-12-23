<div align="center">

<img src="assets/banner.gif" alt="DipStick Lite ES: tu NanoVNA-H, en español. Pantallas del medidor de antenas, filtros S21, gráfica de ROE, carta de Smith, multibanda y medidor LC" width="100%">

# DipStick Lite ES · firmware para el NanoVNA-H

**Tu NanoVNA-H de 2,8", en español y con medida de filtros, multibanda y medidor LC.**

Elige una banda, lee la ROE en grande y mira si toca alargar o acortar.

[![Descargar la ES 0.18](https://img.shields.io/badge/ES%200.18-Descargar-ffb000?style=for-the-badge&logo=github&logoColor=white)](https://github.com/EA2OY/NanoVNA-DipStick/releases/tag/lite-es-0.18)
[![Manual de usuario](https://img.shields.io/badge/Manual-PDF-1e5aa0?style=for-the-badge&logo=readthedocs&logoColor=white)](docs/manual-es.pdf)
[![Ko-fi](https://img.shields.io/badge/Ko--fi-Invítame%20a%20un%20café-ff5e5b?style=for-the-badge&logo=kofi&logoColor=white)](https://ko-fi.com/ea2oy)

[![Base: DipStick Lite 0.18](https://img.shields.io/badge/base-DipStick%20Lite%200.18-2ea44f)](https://github.com/HamRadioDude/NanoVNA-DipStick/releases/tag/lite-0.18)
[![Equipo: NanoVNA-H 2,8"](https://img.shields.io/badge/equipo-NanoVNA--H%202%2C8%22%20·%20STM32F072-555)](#-es-para-mi-aparato)
[![Licencia GPL v3](https://img.shields.io/badge/licencia-GPL%20v3-blue)](LICENSE)

[Pantallas](#-así-se-ve) · [Qué añade](#-qué-añade) · [¿Es para mi aparato?](#-es-para-mi-aparato) · [Instalar](#-instalar) · [Primera medida](#-tu-primera-medida) · [Manuales](#-manuales) · [English](#-english)

</div>

> [!WARNING]
> **Solo para el NanoVNA-H de 2,8".** No lo grabes en un H4 ni en un F V2.
> Esta versión ya funciona en mi NanoVNA-H, pero la precisión de las medidas nuevas (S21 y LC) **está sin contrastar con otro instrumento**. Y **nunca transmitas hacia el NanoVNA**: conéctalo solo a antenas, cables y filtros sin potencia.

[DipStick](https://github.com/HamRadioDude/NanoVNA-DipStick), de Dude Tested, convierte un NanoVNA en un analizador de antenas de mano: puertos arriba, letra grande y calibración guiada. Este fork parte de su versión **Lite 0.18** para el NanoVNA-H, la pasa al español y aprovecha el segundo puerto, que en Lite se quedaba sin usar.

## 📺 Así se ve

<table>
<tr>
<td width="25%" valign="top"><img src="assets/es-medidor-antenas.png" alt="Medidor de antenas con ROE 1.10" width="100%"><br><b>Medidor de antenas</b><br>ROE en grande, nota de cinco estrellas y si toca alargar o acortar.</td>
<td width="25%" valign="top"><img src="assets/es-filtros-s21.png" alt="Curva de un filtro pasabanda" width="100%"><br><b>Filtros S21</b> 🆕<br>La curva de un filtro entre los dos puertos, con doble marcador.</td>
<td width="25%" valign="top"><img src="assets/es-multibanda.png" alt="Tabla de ROE por banda" width="100%"><br><b>Multibanda</b> 🆕<br>La mejor ROE de cada banda, en una sola tabla.</td>
<td width="25%" valign="top"><img src="assets/es-lc.png" alt="Medidor LC marcando 0,14 microhenrios" width="100%"><br><b>Medidor LC</b> 🆕<br>Valor aproximado de una bobina o un condensador.</td>
</tr>
<tr>
<td valign="top"><img src="assets/es-grafica-roe.png" alt="Gráfica de ROE" width="100%"><br><b>Gráfica ROE</b><br>La curva de la banda y la distancia entre dos marcadores.</td>
<td valign="top"><img src="assets/es-smith.png" alt="Carta de Smith" width="100%"><br><b>Carta de Smith</b><br>Con ROE e impedancia en el marcador.</td>
<td valign="top"><img src="assets/es-modo-ajuste.png" alt="Modo ajuste" width="100%"><br><b>Modo ajuste</b><br>Una frecuencia en vivo, para mover un acoplador o una vertical.</td>
<td valign="top"><img src="assets/es-test-coax.png" alt="Test de coax con 50 ohmios" width="100%"><br><b>Test de coax</b><br>Impedancia de un cable sin marcas y, si sabes su longitud, el factor de velocidad.</td>
</tr>
</table>

<details>
<summary><b>Más pantallas</b></summary>

<br>

<table>
<tr>
<td width="25%" align="center"><img src="assets/es-menu.png" alt="Menú principal" width="100%"><br>Menú principal</td>
<td width="25%" align="center"><img src="assets/es-calibrar.png" alt="Calibración, paso 1 de 5" width="100%"><br>Calibración guiada</td>
<td width="25%" align="center"><img src="assets/es-pieza-equivocada.png" alt="Aviso de pieza equivocada" width="100%"><br>Avisa si pones otra pieza</td>
<td width="25%" align="center"><img src="assets/es-resumen-hf.png" alt="Resumen HF" width="100%"><br>Resumen de HF</td>
</tr>
<tr>
<td align="center"><img src="assets/es-profi-logmag.png" alt="S11 en dB" width="100%"><br>Profi S11: dB</td>
<td align="center"><img src="assets/es-profi-fase.png" alt="S11 en fase" width="100%"><br>Profi S11: fase</td>
<td align="center"><img src="assets/es-cables.png" alt="Medidor de cables" width="100%"><br>Medidor de cables</td>
<td align="center"><img src="assets/es-acortar.png" alt="Consejo de acortar la antena" width="100%"><br>Consejo de ajuste</td>
</tr>
</table>

**Tres temas:** Noche, Clásico y Día.

<img src="assets/temas.png" alt="Los temas Noche, Clásico y Día" width="75%">

</details>

<sub>Imágenes sacadas en el PC con el mismo código de pantalla que lleva el firmware. Las antenas, los filtros y las medidas son de ejemplo.</sub>

## ✨ Qué añade

Todo esto es de este fork; no está en DipStick Lite 0.18:

| | |
| :--- | :--- |
| 🇪🇸 **En español** | Menús, avisos y ayudas, con sus tildes y sus eñes. Queda algún mensaje suelto en inglés. |
| 📶 **Filtros S21** | Pon el filtro entre CH0 y CH1 y mira su curva en dB. Sirve para pasabandas SAW o de cavidad. |
| 🎯 **Calibración de 2 puertos** | Cinco pasos guiados que corrigen también la medida entre puertos. |
| 📏 **Doble marcador** | Un toque coloca el segundo. Te da la diferencia en frecuencia y, en filtros, en dB: a −3 dB tienes el ancho de banda. |
| 📊 **Multibanda** | La mejor ROE de cada banda sobre todo el rango calibrado. |
| 📈 **Profi S11** | Pérdidas de retorno en dB y fase. |
| 🧲 **Medidor LC** | Bobinas y condensadores a partir de su reactancia. Es orientativo. |
| 🎨 **Temas** | Noche (ámbar), Clásico (verde) y Día para el sol. |

De DipStick Lite vienen el medidor de antenas, el modo ajuste, la gráfica de ROE, la carta de Smith, el resumen HF, el medidor de cables y el test de coax. Trae bandas de **160 m a 23 cm**, CB, LoRa, banda aérea, marina y ADS-B, y puedes definir un rango propio.

Los detalles técnicos están en el [CHANGELOG](CHANGELOG.md).

## 🔎 ¿Es para mi aparato?

| Aparato | ¿Sirve? |
| :--- | :--- |
| ✅ **NanoVNA-H de 2,8"** (STM32F072) | Sí, es para este |
| ⛔ **NanoVNA-H4 de 4"** | No. Usa el [DipStick original](https://github.com/HamRadioDude/NanoVNA-DipStick/releases) |
| ⛔ **NanoVNA-F, F V2, F V3 y otros** | No. El [proyecto original](https://github.com/HamRadioDude/NanoVNA-DipStick) tiene versiones para varios |

> [!NOTE]
> Esta versión lleva la carta de Smith y **no usa la tarjeta SD**: en el chip del H no caben las dos cosas.

## 🚀 Instalar

**1. Descarga** [`NanoVNA-H_DipStick-Lite-ES-0.18.bin`](https://github.com/EA2OY/NanoVNA-DipStick/releases/download/lite-es-0.18/NanoVNA-H_DipStick-Lite-ES-0.18.bin) e instala [`dfu-util`](https://dfu-util.sourceforge.net/). Los comandos de abajo se ejecutan en la carpeta donde esté el `.bin`.

**2. Entra en modo DFU.** Apaga el NanoVNA, mantén pulsado el jog y enciéndelo. La pantalla se queda oscura: es lo normal. Conéctalo por USB con un cable de datos.

**3. Haz la copia de seguridad.** No te la saltes: guarda tu firmware y tus calibraciones.

```
dfu-util -d 0483:df11 -a 0 -s 0x08000000:131072 -U h-backup.bin
```

**4. Graba.**

```
dfu-util -d 0483:df11 -a 0 -s 0x08000000:leave -D NanoVNA-H_DipStick-Lite-ES-0.18.bin
```

Si algo sale mal, vuelve al modo DFU y graba `h-backup.bin` con el mismo comando del paso 4.

<details>
<summary><b>Problemas típicos</b></summary>

<br>

| Qué pasa | Qué hacer |
| :--- | :--- |
| Windows no ve el aparato | Instala el controlador **WinUSB** para «STM32 BOOTLOADER» con [Zadig](https://zadig.akeo.ie/). |
| Linux da error de permisos | Pon `sudo` delante del comando. |
| STM32CubeProgrammer dice 64 KB y no graba | Es habitual en el H. Usa `dfu-util`. |
| Avisa de `Invalid DFU suffix signature` | No es un error. Sigue adelante. |
| No sabes si el cable es de datos | Con el NanoVNA encendido con normalidad, tiene que aparecer un puerto serie nuevo. |

**No toques nunca los Option Bytes** (`alt 1`): pueden bloquear el chip.

La [guía paso a paso del original](INSTALL-Lite.md) (en inglés) lo explica con más calma. Cambia su `.bin` por el de esta versión.

</details>

<details>
<summary><b>Compilarlo tú</b></summary>

<br>

Necesitas `git`, `make` y `arm-none-eabi-gcc` (probado con la 13.2):

```
git clone https://github.com/EA2OY/NanoVNA-DipStick.git
cd NanoVNA-DipStick
make TARGET=F072 SMITH=1
```

Sale `build/H.bin`, de unos 93 KB. **No quites `SMITH=1`**: sin él, el firmware no cabe en el chip.

</details>

## 📡 Tu primera medida

1. **Calibra.** Menú → **Calibrar** → **HF ALL** y sigue los cinco pasos:

   | Paso | Qué conectas |
   | :--- | :--- |
   | 1. ABIERTO | La pieza abierta, en CH0 |
   | 2. CORTO | El corto, en CH0 |
   | 3. CARGA | La carga de 50 Ω, en CH0 |
   | 4. SIN NADA | Nada en CH0 ni en CH1 |
   | 5. PUENTE | Un cable de CH0 a CH1 |

2. **Conecta la antena a CH0** y abre **Medidor de antenas**. Con **BANDAS** eliges la tuya.
3. **Mira la ROE y el consejo.** `ALARGAR` o `ACORTAR` te dice hacia dónde ir; `EN OBJETIVO`, que ya está.

**Para un filtro:** calibra el rango donde trabaja, ponlo entre CH0 y CH1 y abre **Filtros S21**.

Cada rango se calibra una vez y se guarda: **HF** (1,5–31 MHz), **VHF/UHF** (45–475), **LoRa/33 cm** (800–1000), **ADS-B/23 cm** (940–1300) y uno **personalizado**. Repite la calibración si cambias de cables o adaptadores.

## 📚 Manuales

| | |
| :--- | :--- |
| 📕 [Manual de usuario](docs/manual-es.pdf) | Calibración, antenas, filtros, LC y cables |
| 📗 [User manual](docs/manual-en.pdf) | El mismo, en inglés |
| 📝 [CHANGELOG](CHANGELOG.md) | Qué cambia frente al original |
| 🗂️ [README original, en español](docs/README-original-es.md) | H4, F V2, mapa del código y simulador |

## ☕ Apoyo voluntario

DipStick Lite ES es gratis y de código abierto. Si te ha ahorrado un viaje al tejado, puedes invitarme a un café:

[![Ko-fi](https://img.shields.io/badge/Ko--fi-ko--fi.com%2Fea2oy-ff5e5b?style=for-the-badge&logo=kofi&logoColor=white)](https://ko-fi.com/ea2oy)

El mérito de la base es de **Dude Tested**: también puedes [apoyar al autor original](https://buymeacoffee.com/hamradiodude).

## 🙏 Créditos y licencia

- **[DipStick](https://github.com/HamRadioDude/NanoVNA-DipStick)**, de Dude Tested and Friends, y [todos sus colaboradores](docs/README-original-es.md#colaboradores).
- **[NanoVNA-D](https://github.com/DiSlord/NanoVNA-D)**, de DiSlord, y el **[NanoVNA](https://github.com/ttrftech/NanoVNA)** original de edy555.
- Letra **Atkinson Hyperlegible**, del Braille Institute ([licencias](vna_modules/FONTS-LICENSE.md)).

**[GPL v3](LICENSE)**, sin garantía. Es una adaptación no oficial: si algo falla en esta versión, no es cosa del proyecto original.

## 🌍 English

**DipStick Lite ES** is a Spanish-language fork of [DipStick Lite 0.18](https://github.com/HamRadioDude/NanoVNA-DipStick) for the **2.8" NanoVNA-H only** (not the H4). It adds:

- **S21 filter view** in dB, with the filter between CH0 and CH1
- **Two-port calibration** in five guided steps
- **Second marker** with frequency and dB difference
- **Multi-band table** with the best SWR per band
- **S11 return loss and phase** traces
- **Approximate L/C meter**
- **Three colour themes**

It runs on my own NanoVNA-H, but the accuracy of the S21 and L/C readings has not been checked against another instrument. [Download the `.bin`](https://github.com/EA2OY/NanoVNA-DipStick/releases/tag/lite-es-0.18), back up your unit, then flash it with `dfu-util` as shown in [Instalar](#-instalar).

[User manual (PDF)](docs/manual-en.pdf) · [Original README](docs/README-original-en.md) · [Original project](https://github.com/HamRadioDude/NanoVNA-DipStick)

<div align="center">

**73 de EA2OY**

</div>
