# /// script
# dependencies = ["keymap-drawer==0.23.0", "pyyaml"]
# ///
"""Run 'uv run draw/render.py' from the repository root to redraw both diagrams."""

import subprocess

import yaml

drawer = ["keymap", "-c", "draw/config.yaml"]
layout = "boards/shields/autotome/autotome.dtsi"
parsed = subprocess.check_output([*drawer, "parse", "-z", "config/autotome.keymap"])
layers = yaml.safe_load(parsed)["layers"]


def draw(name, data):
    subprocess.run(
        [*drawer, "draw", "-d", layout, "-o", f"draw/{name}.svg", "-"],
        input=yaml.safe_dump({"layers": data}, allow_unicode=True),
        text=True,
        check=True,
    )


overview = []
for i, (base, fn, sys) in enumerate(zip(layers["DEF"], layers["FN"], layers["SYS"], strict=True)):
    key = dict(base) if isinstance(base, dict) else {"t": base}
    if base in ("FN", "SYS"):
        # Either thumb can activate FN. The parser marks only the first one.
        layers[base][i] = {"t": base, "type": base.lower()}
        key["type"] = base.lower()
    elif "h" in key:
        key["type"] = "mod"
    elif i in (42, 43):
        key["type"] = "encoder"
    layers["DEF"][i] = key.copy()

    if isinstance(fn, str):
        key["s"] = fn
    if isinstance(sys, str):
        key["h"] = sys
        key["type"] = "system"
    overview.append(key)

draw("overview", {"Autotome": overview})
draw("layers", layers)
