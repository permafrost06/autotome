# Autotome

Autotome is a custom wireless split mechanical keyboard. The layout is ortholinear columnar stagger. The default layout is 56 keys (similar to lily58/sofle) but the top row is breakable which turns it into a 44 key layout (similar to corne). It also has two push-button rotary encoders. The case is 3d printed. It runs ZMK on a pair of nice!nano v2 controllers.

<!-- Add a photo of the assembled keyboard here. -->

[Build the keyboard](#build-the-keyboard) · [Flash and pair](#flash-and-pair) · [Keymap](#keymap) · [Build firmware locally](#build-firmware-locally)

## Build the keyboard

### PCB and case

- **Order PCBs** using the [panelized Gerbers](pcb/production/autotome-panel.zip).
- **Print the case** using the 3MF files in the [case folder](case/). [Open the 3D model in Onshape](https://cad.onshape.com/documents/d3ea01aea4113cc07a8a19b2/w/0d3c0945c58b468cdf1b4241/e/b135d95a6af311ff310d1711?renderMode=0&uiState=6b2eb7abc0f1807ef87e83ef).

### JLCPCB settings for the panel

| JLCPCB setting | Original order | Reason |
| --- | --- | --- |
| Delivery Format | Panel by Customer | The Gerbers already include the panel and breakaway tabs. |
| Different Design | 2 | The left and right halves have different layouts. |
| PCB Color | Black | Optional. Choose any solder mask color you prefer. |

### Parts for one keyboard

The same PCB supports **soldered and hot-swap MX switches**. For a soldered build, solder the switches directly to the PCB. For a hot-swap build, the only extra parts are **Kailh MX hot-swap sockets**, one per switch (56 for the full layout or 44 with the top row removed).

#### Barebones kit (56 keys)

| Item | Quantity |
| --- | ---: |
| PCB set (left and right halves) | 1 |
| 1N4148 through-hole diodes (including two for the encoder buttons) | 58 |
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

1. Download the firmware from the [latest Autotome release](https://github.com/permafrost06/autotome/releases/latest). If it’s packaged as a ZIP file, extract it to access the UF2 files.
2. Connect one controller over USB with a data cable. Enter its UF2 bootloader by double tapping the reset button.
3. Copy the matching UF2 file (`autotome_left` or `autotome_right`) to the bootloader drive. Repeat steps 2 and 3 for the other half.

The keyboard is ready to use over USB or Bluetooth. If the right side is unresponsive at this stage, flash `settings_reset` to both halves and redo steps 2 and 3.

To build your own firmware, fork this repository and run **Build ZMK firmware (nix)** from the Actions tab. See [ZMK’s GitHub Actions guide](https://zmk.dev/docs/user-setup) or follow the [local build instructions](#build-firmware-locally).

## Keymap

<img src="draw/overview.svg" alt="Autotome 56-key QWERTY layout with home-row modifiers, FN shortcuts above the keys and SYS shortcuts below" width="100%">

[View each layer separately](draw/layers.svg) · [Keymap source](config/autotome.keymap) · Drawn with [keymap-drawer](https://github.com/caksoylar/keymap-drawer)

### Layers at a glance

| Layer | How to access it | What it does |
| --- | --- | --- |
| **DEF** | Default | QWERTY with a number row and home-row mods |
| **FN** | Hold either green thumb key | Function keys, arrows, navigation, brackets and Caps Word |
| **SYS** | Hold the purple key to the left of **Z** | Bluetooth profiles, ZMK Studio unlock, bootloader and reset |

Read the center of each key for the default action, the top for **FN**, and the purple label at the bottom for **SYS**. The orange labels show home-row modifiers.

### Home-row mods

Many of Autotome’s mods come directly from [urob’s ZMK config](https://github.com/urob/zmk-config/), including the approach behind [“timeless” home-row mods](https://github.com/urob/zmk-config/#timeless-homerow-mods).

Tap a home-row key to type its letter or punctuation. Hold it while pressing a key with the opposite hand or a thumb to use its modifier. For example, hold **J** and tap **C** for **Ctrl+C**. The mirrored modifiers let you use either hand for shortcuts.

### Encoders and shortcuts

Turn the left encoder for volume and press it to mute. Turn the right encoder for brightness and press it for **F13**. These controls work on all three layers.

<details>
<summary>Thumb keys, modifiers and shortcuts in text</summary>

Thumb keys are listed from left to right as you look down at the keyboard.

| Half | Thumb keys | Turn encoder | Press encoder |
| --- | --- | --- | --- |
| Left | Shift · Delete · FN · Space | Volume | Mute |
| Right | Enter · FN · Backspace · Right GUI | Brightness | F13 |

Tap the home row to type. Hold **A S D F** for GUI, Alt, Shift, Ctrl, or **J K L ;** for Ctrl, Shift, Alt, GUI. These modifiers are designed for shortcuts with the opposite hand or a thumb key.

| Hold | Tap | Action |
| --- | --- | --- |
| Either FN | 1 through 0 | F1 through F10 |
| FN | Z / X | F11 / F12 |
| FN | H / J / K / L | Left / Down / Up / Right |
| FN | N / M / , / . | Home / Page Up / Page Down / End |
| FN | U / I / O / P | `{` / `}` / `[` / `]` |
| FN | D / F | Caps Word / Mute |
| FN | ; / Slash | Print Screen / Insert |
| SYS | 1 through 4 | Select Bluetooth profile 1 through 4 |
| SYS | 5 | Clear the selected Bluetooth pairing |
| SYS | T | Unlock ZMK Studio |
| SYS | G / H | Enter bootloader on left / right |
| SYS | B / N | Reboot left / right |

</details>

### Customize the keymap

To remap keys over USB, connect the left half, open [ZMK Studio](https://zmk.studio/), connect to the keyboard, and press **SYS + T**. To change the compiled defaults, edit [autotome.keymap](config/autotome.keymap). The [shield files](boards/shields/autotome/) define the physical layout, matrix wiring, and encoders.

To refresh the diagrams after editing the keymap, run `uv run draw/render.py` from the repository root.

## Build firmware locally

With Git and Nix (flakes enabled), run the following in a terminal:

```sh
git clone https://github.com/permafrost06/autotome.git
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
