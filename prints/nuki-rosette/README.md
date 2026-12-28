# Nuki rosette

A white disc that sits behind a Nuki Smart Lock Ultra. It hides the oversized hole in the door and the ring left by the old fitting.

![3D preview of the lock with the cover behind it](images/cover.jpg)

**[Open the guide](https://avishayil.github.io/3d-prints/prints/nuki-rosette/)** for a 3D before and after, the measuring guide and every step with pictures.

| | |
|---|---|
| Status | Printed. The fit on the door hasn't been recorded here yet. |
| Lock | Nuki Smart Lock Ultra with its Universal Cylinder |
| Size | 86 mm across, 6 mm thick |
| Position | centre 4.5 mm below the lock's centre |
| Slot | 20 × 36 mm, for a standard euro cylinder |
| Filament | white PLA, about 16 g (plus 6 g for the gauge) |
| Printer | Bambu Lab X2D |

It was sized for one door. Measure yours before printing.

## Files

| File | What it is |
|---|---|
| [`files/fit_gauge.3mf`](files/fit_gauge.3mf) | A 1 mm version that checks the size and position. Print this first. |
| [`files/nuki_cover.3mf`](files/nuki_cover.3mf) | The cover. |
| [`files/stl`](files/stl), [`files/step`](files/step) | The same parts in other formats. |
| [`source/nuki_cover.py`](source/nuki_cover.py) | The CAD source. |
| [`archive/v1`](archive/v1) | Version 1, rebuilt afterwards from its code. |

## Suggested print settings

0.2 mm layers, 3 wall loops, 15% infill and no supports. Print both parts as they open, with the visible side down and "UP" facing up. A textured plate suits a textured door. The weights are slicer estimates.

## Measurements

![What to measure](images/steps/measure.jpg)

| | What | This door (approximate) |
|---|---|---|
| A | Door to the back of the lock | 7 to 9 mm, uneven |
| B | Old mark, height and width | about 70 mm |
| C | Lock edge to mark edge | 3 mm top, 11 to 13 mm bottom, 10 to 11 mm sides |
| D | Lock to handle plate | 34 to 35 mm |

- **Thickness, 6 mm:** the smallest gap (7), minus 0.5 for tape and 0.5 for clearance.
- **Position, 4.5 mm lower:** half the difference between the bottom (about 12) and the top (3).
- **Diameter, 86 mm:** hides the mark on every side and leaves about 24 mm to the handle plate.

The side measurements suggest a mark nearer 78 mm wide than 70, so the larger figure was used.

## Fitting

Keep the door open the whole time, with a key in your pocket.

| | |
|---|---|
| ![Parts pulled apart](images/steps/stack.jpg) | **1. Take the lock off:** the lock, the yellow adapter, the mounting screw, then the metal plate. Hold the extension pieces so they don't fall into the door. |
| ![Trying the gauge](images/steps/gauge.jpg) | **2. Try the gauge,** with "UP" at the top and facing the door. |
| ![Side view](images/steps/side.jpg) | **3. Try the cover without tape** and refit the lock. The lock mustn't press on the cover. |
| ![Testing the lock](images/steps/done.jpg) | **4. Test it** several times with the app and the key. Check that the black mounting button moves freely. |
| ![Tape on the back](images/steps/tape.jpg) | **5. Tape it on** with thin double-sided tape (up to 0.5 mm), refit everything and test again. |

For the lock itself, follow [Nuki's instructions](https://help.nuki.io/hc/en-001/articles/24621439712785-Smart-Lock-Ultra-Mounting-and-Installation). This isn't an official Nuki product.

## How it got here

| Before | |
|---|---|
| ![Lock from the front](images/photos/1_before_front.jpg) | The old ring mark showed around the lock. |
| ![Gap from the side](images/photos/2_before_side.jpg) | The lock stands off the door, so the hole was visible. |
| ![The open hole](images/photos/3_open_hole.jpg) | The hole is off centre and flat at the bottom. |

| | Version 1 | Version 2 (final) | Why |
|---|---|---|---|
| Cover thickness | 10 mm | 6 mm | The measured gap was only 7 to 9 mm |
| Lower than the lock | 4 mm | 4.5 mm | To match the measured mark |
| Gauge thickness | 1.2 mm | 1 mm | So it can also be used as a shim |

### Lessons for next time

- Measure, don't estimate. The first thickness came from photos and was 4 mm too much.
- Print a thin gauge before the full part.
- Read the lock's manual early. The metal plate has to come off too, which the first instructions missed.

## Change the size

The sizes are at the top of [`source/nuki_cover.py`](source/nuki_cover.py). It uses build123d through the text-to-cad tool (0.11.30):

```bash
cad run nuki_cover.py
cad model export <id> nuki_cover.3mf --tolerance 0.02    # use the id that the first command prints
```

It checks that the cover hides the mark and clears the handle. Those checks use this door's measurements, so update them for yours. If you don't use text-to-cad, edit the STEP files in any CAD program.

`source/export_web.py` rebuilds the web preview, and `source/illustrations/render.js` redraws the pictures.
