# Autotome

Autotome is a wireless split keyboard with 56 hot-swappable MX switches, two push-button rotary encoders, and a 3D-printed case. It runs ZMK on a pair of nice!nano v2 controllers. The left half connects to your computer over USB or Bluetooth. The right half connects wirelessly to the left.

<!-- Add a photo of the assembled keyboard here. -->

[Build the keyboard](#build-the-keyboard) · [Flash and pair](#flash-and-pair) · [Keymap](#keymap) · [Build firmware locally](#build-firmware-locally)

## Build the keyboard

### PCB and case

- **Order PCBs** using either the [standard Gerbers](pcb/production/autotome.zip) or the [panelized Gerbers](pcb/production/autotome-panel.zip). Both designs include the left and right halves. Check the board outline in your manufacturer's viewer before ordering.
- **Inspect the board** using the [front](pcb/autotome%20front.png) and [back](pcb/autotome%20back.png) renders. To edit the design, open the [KiCad 10 project](pcb/autotome.kicad_pro). The [panel project](pcb/autotome-panel.kicad_pro) is separate.
- **Print the case** using the [3MF files and Onshape model](case/README.md). Preview the bottom and plate together in your slicer and check the encoder opening and screw alignment for each hand before printing.

### Parts for one keyboard

| Quantity | Part |
| ---: | --- |
| 2 | nice!nano v2 controllers, one per half |
| 56 each | Kailh MX hot-swap sockets, MX switches, and keycaps |
| 58 | 1N4148 through-hole diodes, including one per encoder button |
| 2 | EC11E rotary encoders with push switches |
| 2 | SPDT slide switches, C&K OS102011MS2Q footprint |
| 2 | JST XH 2-pin battery connectors, 2.50 mm pitch |

The [PCB bill of materials](pcb/production/bom.csv) lists footprints and reference designators. Also plan for controller headers or sockets, batteries for wireless use, encoder knobs, and case hardware. Check battery clearance and connector polarity against the case and [schematic](pcb/autotome.kicad_sch). Battery dimensions and screw lengths are unspecified.

## Flash and pair

1. Open [Build ZMK firmware (nix)](https://github.com/permafrost06/autotome/actions/workflows/build-nix.yml). Download and extract the **firmware** artifact from a successful run. If no artifact is available, run the workflow in your fork or [build locally](#build-firmware-locally).
2. Connect one controller over USB with a data cable. Enter its UF2 bootloader using the controller's reset procedure. On an already running Autotome, use **SYS + G** for the left half or **SYS + H** for the right.
3. Copy the UF2 matching that half to the bootloader drive. It will reboot. Repeat with the other half. **Skip `settings_reset` during normal installation.** It erases saved settings and pairings.
4. Power on both halves. Test keys on both sides with the left half connected over USB.
5. For Bluetooth, disconnect USB with both halves on battery power. Hold **SYS** (immediately left of **Z**) and tap **1**. Select **autotome** in your device's Bluetooth settings. Use **SYS + 2**, **SYS + 3**, or **SYS + 4** to select another profile and pair a different device.

To replace a paired device, select its profile, press **SYS + 5** to clear it, and forget **autotome** on the old host before pairing again.

## Keymap

The default layer uses QWERTY with a number row. The thumb keys below read from left to right as you look down at the keyboard.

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

To remap keys over USB, connect the left half, open [ZMK Studio](https://zmk.studio/), connect to the keyboard, and press **SYS + T**. To change the compiled defaults, edit [autotome.keymap](config/autotome.keymap). The [shield files](boards/shields/autotome/) define the physical layout, matrix wiring, and encoders.

## Build firmware locally

Start in the repository root with a ZMK development environment including West, the Zephyr ARM toolchain, and Protocol Buffers. If you use Nix with flakes enabled, run `nix develop` first.

Use a separate West workspace so the Zephyr checkout has its own directory. This repository's [zephyr/module.yml](zephyr/module.yml) registers the keyboard shield.

```sh
# One-time setup in a new sibling directory
repo="$PWD"
mkdir ../autotome-west
cd ../autotome-west
mkdir config
cp "$repo/config/west.yml" config/
west init -l config
west update
```

Run these commands from the same West workspace. In a new shell, set `repo` to the absolute path of the Autotome repository again.

```sh
export ZEPHYR_BASE="$PWD/zephyr"

west build -s zmk/app -d build/left -b nice_nano@2.0.0//zmk \
  -S studio-rpc-usb-uart -- -DZMK_CONFIG="$repo/config" \
  -DZMK_EXTRA_MODULES="$repo" -DSHIELD=autotome_left -DCONFIG_ZMK_STUDIO=y

west build -s zmk/app -d build/right -b nice_nano@2.0.0//zmk -- \
  -DZMK_CONFIG="$repo/config" -DZMK_EXTRA_MODULES="$repo" \
  -DSHIELD=autotome_right -DCONFIG_ZMK_STUDIO=y
```

Flash `build/left/zephyr/zmk.uf2` and `build/right/zephyr/zmk.uf2` to their respective halves. Both files have the same name, so keep them in separate directories.

The builds read your keymap directly from the repository. If [west.yml](config/west.yml) changes, copy it into the West workspace's `config/` directory again and run `west update`. See [build.yaml](build.yaml) for all targets, including the settings reset image.

## License

Autotome’s original firmware configuration and build scripts use [MIT](LICENSES/MIT.txt), the PCB and case designs use [CERN-OHL-P-2.0](LICENSES/CERN-OHL-P-2.0.txt), and the documentation uses [CC BY 4.0](LICENSES/CC-BY-4.0.txt). See the [licensing guide](LICENSE.md) for attribution and third-party exclusions.
