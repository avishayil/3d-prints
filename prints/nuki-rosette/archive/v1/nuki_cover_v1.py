"""Filler/cover disc between a door and a Nuki Smart Lock Ultra. White PLA, FDM.

Printed visible-face-down: z=0 is the face the Nuki sits against, +Z points to the door.
Origin = lock axis. +Y = up on the door. Seen from the room, right is -X.
Check: cad model dfm "$ID" --process printing --technology fdm --material pla
Sizes marked EST were estimated from photos and must be measured.
"""
import build123d as bd
from cad import model

THICKNESS = model.param("thickness", 10.0, min=2, max=25, unit="mm")        # EST: gap door-to-Nuki
DIAMETER = model.param("diameter", 86.0, min=70, max=120, unit="mm")        # EST: must hide old ring mark
DROP = model.param("drop", 4.0, min=0, max=15, unit="mm")                   # EST: disc centre below lock axis
SIDE = model.param("side", 0.0, min=-15, max=15, unit="mm")                 # + = right, seen from the room
SLOT_W = model.param("slot_width", 20.0, min=18, max=30, unit="mm")         # euro cylinder 17 wide
SLOT_TOP = model.param("slot_top", 10.0, min=9, max=15, unit="mm")          # euro cylinder 8.5 above axis
SLOT_BOTTOM = model.param("slot_bottom", 26.0, min=25, max=27, unit="mm")   # euro cylinder 24.5 below axis
CHAMFER = 1.5
NUKI_R = 28.5


def disc(thickness, chamfer):
    body = bd.Pos(-SIDE, -DROP, thickness / 2) * bd.Cylinder(DIAMETER / 2, thickness)
    if chamfer:
        body = bd.chamfer(body.edges().group_by(bd.Axis.Z)[0], chamfer)
    r = SLOT_W / 2
    hi, lo = SLOT_TOP - r, -(SLOT_BOTTOM - r)
    h = thickness * 3
    slot = bd.Pos(0, hi, 0) * bd.Cylinder(r, h) + bd.Pos(0, lo, 0) * bd.Cylinder(r, h)
    slot += bd.Pos(0, (hi + lo) / 2, 0) * bd.Box(SLOT_W, hi - lo, h)
    body = body - slot
    # door-side UP mark, 0.6 deep, hidden once fitted
    mark = bd.Pos(0, 24, thickness - 0.6) * bd.extrude(bd.Text("UP", 10, font_style=bd.FontStyle.BOLD), 2)
    body = body - mark
    # Nuki base must hide the slot, and the disc must reach past the Nuki all round
    assert SLOT_BOTTOM < NUKI_R and SLOT_TOP < NUKI_R
    assert DIAMETER / 2 - (DROP**2 + SIDE**2) ** 0.5 > NUKI_R + chamfer
    assert len(body.solids()) == 1
    body.color = "#f4f4f2"
    return body


@model
def nuki_cover():
    b = disc(THICKNESS, CHAMFER)
    b.label = "nuki_cover"
    return b


@model
def fit_gauge():
    b = disc(1.2, 0)
    b.label = "fit_gauge"
    return b


if __name__ == "__main__":
    nuki_cover()
    fit_gauge()
