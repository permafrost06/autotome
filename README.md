# Autotome

Autotome is a custom wireless split mechanical keyboard. The layout is ortholinear columnar stagger. The default layout is 56 keys (similar to lily58/sofle) but the top row is breakable which turns it into a 44 key layout (similar to corne). It also has two push-button rotary encoders. The case is 3d printed. It runs ZMK on a pair of nice!nano v2 controllers.

<!-- Add a photo of the assembled keyboard here. -->

[Build the keyboard](#build-the-keyboard) · [Flash and pair](#flash-and-pair) · [Keymap](#keymap) · [Build firmware locally](#build-firmware-locally)

## Build the keyboard

### PCB and case

- **Order PCBs** using either the [standard Gerbers](pcb/production/autotome.zip) or the [panelized Gerbers](pcb/production/autotome-panel.zip). Both designs include the left and right halves. Check the board outline in your manufacturer's viewer before ordering.
- **Inspect the board** using the [front](pcb/autotome%20front.png) and [back](pcb/autotome%20back.png) renders. To edit the design, open the [KiCad 10 project](pcb/autotome.kicad_pro). The [panel project](pcb/autotome-panel.kicad_pro) is separate.
- **Print the case** using the [3MF files and Onshape model](case/README.md). Preview the bottom and plate together in your slicer and check the encoder opening and screw alignment for each hand before printing.

### JLCPCB settings for the panel

Upload the [panelized Gerbers](pcb/production/autotome-panel.zip) and check that the preview shows a **277.5 × 128.5 mm** panel with one left half and one right half.

| JLCPCB setting | Original order | Why |
| --- | --- | --- |
| Delivery Format | Panel by Customer | The Gerbers already include the panel and breakaway tabs. |
| Different Design | 2 | The left and right halves have different layouts. |
| PCB Color | Black | Optional. Choose any solder mask color you prefer. |
| Confirm Production File | Yes | Optional. [Review and approve the production files](https://jlcpcb.com/help/article/how-to-confirm-the-production-file) before fabrication. |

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

For either build, supply your own MX switches and keycaps (one of each per key) and [print the case](case/README.md).

The [PCB bill of materials](pcb/production/bom.csv) lists footprints and reference designators. Check battery clearance in the case and verify connector polarity against the [schematic](pcb/autotome.kicad_sch).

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

Find the UF2 files in `firmware/`. Flash the files starting with `autotome_left-` and `autotome_right-` to the corresponding halves. The `settings_reset-` image erases saved settings and pairings. See [Flash and pair](#flash-and-pair).

### Rebuild after changes

From the repository root, enter `nix develop` again in each new shell if you use Nix.

- After editing the keymap, run `just build all` or build one half with `just build autotome_left` or `just build autotome_right`.
- After changes to [config/west.yml](config/west.yml), run `just update` followed by `just build all -p always` to rebuild from scratch.
- If you previously used a separate West workspace, open a fresh shell without the old `ZEPHYR_BASE` override. Run `just init` if the repository has no `.west/` directory, or `just update` and `west zephyr-export` if it does. Then run `just build all -p always`.

## License

Autotome’s original firmware configuration and build scripts use [MIT](LICENSES/MIT.txt), the PCB and case designs use [CERN-OHL-P-2.0](LICENSES/CERN-OHL-P-2.0.txt), and the documentation uses [CC BY 4.0](LICENSES/CC-BY-4.0.txt). See the [licensing guide](LICENSE.md) for attribution and third-party exclusions.
