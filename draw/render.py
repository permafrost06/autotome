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
        input=yaml.safe_dump({"layers": data}, allow_unicode=True, sort_keys=False),
        text=True,
        check=True,
    )


overview = []
for i, (base, num, fn) in enumerate(zip(layers["DEF"], layers["NUM"], layers["FN"], strict=True)):
    key = dict(base) if isinstance(base, dict) else {"t": base}
    if key.get("h") in ("NUM", "FN"):
        layer = key["h"]
        key["type"] = layer.lower()
        for target in (layer, "SYS"):
            layers[target][i] = {"t": layer, "type": key["type"]}
    elif base == "SYM":
        key["type"] = "sym"
        layers["SYM"][i] = key.copy()
    elif "h" in key:
        key["type"] = "mod"
    elif i in (42, 43):
        key["type"] = "encoder"
    layers["DEF"][i] = key.copy()

    # Combine shared actions and show distinct NUM / FN actions in order.
    labels = [v for v in (num, fn) if isinstance(v, str)]
    if labels:
        key["s"] = " / ".join(dict.fromkeys(labels))
    overview.append(key)

draw("overview", {"Autotome": overview})
draw("layers", layers)
