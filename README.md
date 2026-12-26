# Autotome

Corneish is my personal 40-key layout for the [Autotome split keyboard](https://github.com/permafrost06/autotome/tree/master). I leave off the number row and the two outermost thumb keys on each half. Both push-button rotary encoders stay in place.

![Full-size Autotome split keyboard](photos/autotome.jpg)

*The photo shows the 56-key build. See the [Corneish keymap](#keymap) for the 40-key layout.*

[Build the keyboard](#build-the-keyboard) · [Flash and pair](#flash-and-pair) · [Keymap](#keymap) · [Build firmware locally](#build-firmware-locally)

## Build the keyboard

### PCB and case

- **Order PCBs** using the [panelized Gerbers](pcb/production/autotome-panel.zip).
- **Check the case** before printing. The [3MF files](case/) are shared with the full-size build. [Open the 3D model in Onshape](https://cad.onshape.com/documents/d3ea01aea4113cc07a8a19b2/w/0d3c0945c58b468cdf1b4241/e/b135d95a6af311ff310d1711?renderMode=0&uiState=6b2eb7abc0f1807ef87e83ef).

### JLCPCB settings for the panel

| JLCPCB setting | Original order | Reason |
| --- | --- | --- |
| Delivery Format | Panel by Customer | The Gerbers already include the panel and breakaway tabs. |
| Different Design | 2 | The left and right halves have different layouts. |
| PCB Color | Black | Optional. Choose any solder mask color you prefer. |

### Parts for one keyboard

The same PCB supports **soldered and hot-swap MX switches**. For a soldered build, solder the switches directly to the PCB. For a hot-swap build, the only extra parts are **Kailh MX hot-swap sockets**, one for each of the 40 switches.

#### Barebones kit (40 keys)

| Item | Quantity |
| --- | ---: |
| PCB set (left and right halves) | 1 |
| 1N4148 through-hole diodes (including two for the encoder buttons) | 42 |
| SuperMini controllers | 2 |
| EC11E rotary encoders with push switches | 2 |
| SPDT slide switches (C&K OS102011MS2Q footprint) | 2 |
| Reset switches | 2 |
| Batteries | 2 |
| Male JST connectors | 2 |
| Female JST connectors | 2 |
| Female headers | 3 |
| Screw and nut pairs | 8 |

The [PCB bill of materials](pcb/production/bom.csv) lists footprints and reference designators.

## Flash and pair

1. Download and extract the **firmware** artifact from a successful [Corneish build](https://github.com/permafrost06/autotome/actions/workflows/build-nix.yml?query=branch%3Acorneish) or [build locally](#build-firmware-locally). Check that the run is for `corneish` because both branches use the same filenames.
2. Connect one controller over USB with a data cable. Enter its UF2 bootloader by double tapping the reset button.
3. Copy the matching UF2 file (`autotome_left` or `autotome_right`) to the bootloader drive. Repeat steps 2 and 3 for the other half.

The keyboard is ready to use over USB or Bluetooth. If the right side is unresponsive at this stage, flash `settings_reset` to both halves and redo steps 2 and 3.

To build your own firmware, fork this repository and run **Build ZMK firmware (nix)** from the Actions tab with `corneish` selected. See [ZMK’s GitHub Actions guide](https://zmk.dev/docs/user-setup) or follow the [local build instructions](#build-firmware-locally).

## Keymap

<img src="draw/overview.svg" alt="Corneish 40-key QWERTY layout with NUM on Delete and FN on Backspace" width="100%">

[View all five layers](draw/layers.svg) · [Keymap source](config/autotome.keymap) · Drawn with [keymap-drawer](https://github.com/caksoylar/keymap-drawer)

### Layers at a glance

| Layer | How to access it | What it does |
| --- | --- | --- |
| **DEF** | Default | QWERTY with home-row mods and four thumb keys |
| **NUM** | Hold **Delete** | Numbers, navigation, Caps Word and macros |
| **FN** | Hold **Backspace** | F1–F12, navigation, Caps Word, macros and media controls |
| **SYS** | Hold **Delete + Backspace** | Bluetooth, ZMK Studio unlock, bootloader and reset |
| **SYM** | Hold the key to the left of **Z** | Symbols and brackets |

The center label shows what you type. The orange label shows what happens when you hold the key. Teal labels show **NUM** and **FN** actions. For example, **NUM + Q** types **1** and **FN + Q** sends **F1**.

On **NUM** or **FN**, press **A** to start recording a macro, **S** to stop and **=** to play it back. Both layers use the same recording slot.

On **SYS**, use **Tab**, **Q**, **W** or **E** to select Bluetooth profiles 1–4, **R** to clear the selected profile and **T** to unlock ZMK Studio.

### Home-row mods

Many of Autotome’s mods come directly from [urob’s ZMK config](https://github.com/urob/zmk-config/), including the approach behind [“timeless” home-row mods](https://github.com/urob/zmk-config/#timeless-homerow-mods).

Tap a home-row key to type its letter or punctuation. Hold it while pressing a key with the opposite hand or a thumb to use its modifier. For example, hold **J** and tap **C** for **Ctrl+C**. The mirrored modifiers let you use either hand for shortcuts.

### Encoders and shortcuts

Turn the left encoder for volume and press it to mute. While holding **FN**, turn it to move the cursor left or right and press it to play or pause. Turn the right encoder for brightness and press it for **F13**.

You can bind **F13** to run a script. For example, I use it to switch between the Breeze Dark and Breeze Light color schemes in KDE Plasma.

```bash
[[ "$(kreadconfig6 --group General --key ColorScheme 2>/dev/null ||
     kreadconfig5 --group General --key ColorScheme)" == "BreezeDark" ]] &&
  plasma-apply-colorscheme BreezeLight ||
  plasma-apply-colorscheme BreezeDark
```

### Customize the keymap

Keys can be remapped using [ZMK Studio](https://zmk.studio/) (default unlock shortcut **SYS + T**) or by editing [autotome.keymap](config/autotome.keymap).

The layers in [autotome.keymap](config/autotome.keymap) are formatted with [zmk-keymap-spacer](https://github.com/permafrost06/zmk-keymap-spacer) using [autotome.layout](autotome.layout) as the layout file.

To refresh the diagrams after editing the keymap, run `uv run draw/render.py` from the repository root.

## Build firmware locally

With Git and Nix (flakes enabled), run the following in a terminal:

```sh
git clone --branch corneish https://github.com/permafrost06/autotome.git
cd autotome
nix develop
just init
just build all
```

If you already have a ZMK development environment, skip `nix develop`. You need West, the Zephyr ARM toolchain, Just, jq, Python yq, `protoc`, and the Python `protobuf` package.

Run `just init` once per checkout. It downloads the pinned dependencies into the repository root. West puts Zephyr in `zephyr-upstream/`, leaving [zephyr/module.yml](zephyr/module.yml) in place so ZMK can find the Autotome shield.

Find the UF2 files in `firmware/`. Flash the files starting with `autotome_left-` and `autotome_right-` to the corresponding halves. See [Flash and pair](#flash-and-pair).

### Rebuild after changes

From the repository root, enter `nix develop` again in each new shell if you use Nix.

- After editing the keymap, run `just build all` or build one half with `just build autotome_left` or `just build autotome_right`.
- After changes to [config/west.yml](config/west.yml), run `just update` followed by `just build all -p always` to rebuild from scratch.
- If you previously used a separate West workspace, open a fresh shell without the old `ZEPHYR_BASE` override. Run `just init` if the repository has no `.west/` directory, or `just update` and `west zephyr-export` if it does. Then run `just build all -p always`.

## License

Autotome’s original firmware configuration and build scripts use [MIT](LICENSES/MIT.txt), the PCB and case designs use [CERN-OHL-P-2.0](LICENSES/CERN-OHL-P-2.0.txt), and the documentation uses [CC BY 4.0](LICENSES/CC-BY-4.0.txt). See the [licensing guide](LICENSE.md) for attribution and third-party exclusions.
