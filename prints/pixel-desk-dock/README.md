# Pixel desk dock

A drop-on USB-C dock that charges a phone and earbuds with their cases on. It's made for a Pixel 10 Pro and Pixel Buds Pro 2 in a rugged Spigen case, and takes almost any USB-C phone.

![3D preview of the dock with a phone and earbuds on it](images/cover.jpg)

**[Open the build guide](https://avishayil.github.io/3d-prints/prints/pixel-desk-dock/)** for a 3D model you can turn, a parts checklist and every step with pictures.

| | |
|---|---|
| Status | Finished and charging both devices |
| Size | 166 × 118 mm, 123 mm tall |
| Largest cased phone | 86 mm wide, 17 mm thick |
| Largest cased buds, at the base | 56 × 32 mm |
| Filament | about 165 g blue PLA and 15 g white PLA |
| Printer | Bambu Lab X2D with AMS 2 Pro, 0.4 mm nozzle |

## Files

| File | What it is |
|---|---|
| [`files/A_small_parts.3mf`](files/A_small_parts.3mf) | Two plug holders (blue) and the buds ring (white). Print this first. |
| [`files/B_dock.3mf`](files/B_dock.3mf) | The dock with its map inlay, in two colours. |
| [`files/stl`](files/stl), [`files/step`](files/step) | Each part on its own. |
| [`source`](source) | The CAD model and the scripts that make everything else. |
| [`archive`](archive) | Earlier parts, kept for reference. |

## Print settings

Both plates use the 0.20 mm Standard profile, 15% infill and a Textured PEI plate.

| | A: small parts | B: dock |
|---|---|---|
| Supports | Off | Tree (auto), 30°, on build plate only |
| Wall loops | 4 | 3 |
| Weight | about 20 g | about 160 g with supports |
| Time | | a little under 4 hours |

Print the holders with their collars facing up, as they are placed. Don't use TPU for the dock, because the backrest would bend.

## Parts

- 4 × M3 × 10 mm screws, to fix the holders under the dock
- 2 × M3 × 8 mm screws, to clamp the plugs
- 4 × double-sided pads, 10 mm round and 1.5 to 2 mm thick
- 2 × USB-C cables with straight plugs. The grip can be up to 12.5 mm wide and 7 mm thick, and should be about 17 mm long.
- 1 × USB-C charger with two ports
- Superglue, for the ring

If you can't find short M3 screws, cut longer ones to length or use 2.9 × 9.5 mm self-tapping screws.

## Assembly

First [take the supports out](https://avishayil.github.io/3d-prints/prints/pixel-desk-dock/#supports).

| | |
|---|---|
| ![Setting the plug height](images/steps/step1.jpg) | **1. Set each plug's height.** Put the plug through its holder from below and push it all the way into the cased device. Slide the holder up until its collar touches the case, then tighten the side screw. |
| ![Holders going into the dock](images/steps/step2.jpg) | **2. Screw the holders under the dock.** The leaning collar goes on the phone side. Leave the screws slightly loose. |
| ![Cables in their channels](images/steps/step3.jpg) | **3. Lay the cables in their channels.** |
| ![Ring going into its pocket](images/steps/step4.jpg) | **4. Drop in the white ring.** It stays loose until step 8. |
| ![Side view through the phone plug](images/steps/step5.jpg) | **5. Check both collars.** The phone collar ends level with the seat, and the buds collar about 1 mm above the pocket floor. |
| ![Devices on, screws to tighten](images/steps/step6.jpg) | **6. Line everything up, then tighten.** Put both devices on, lay the dock on its side and tighten the four screws. |
| ![Pads going into the recesses](images/steps/step7.jpg) | **7. Stick the dock down** with the four pads. |
| ![Glue on the ring](images/steps/step8.jpg) | **8. Glue the ring in,** once everything charges. Unplug the charger first and use four tiny drops at the wide ends. |

## How it got here

| | |
|---|---|
| ![First rings and holders](images/photos/1_first_test_parts.jpg) | **1. First test parts.** The rings were about 15 mm too long, because the case's dimensions had been swapped. |
| ![Buds in the new ring](images/photos/2_new_ring.jpg) | **2. A ring that fits.** Sized from photos of the case. It has a little play, so it gets glued in. |
| ![The printed dock](images/photos/3_printed_dock.jpg) | **3. The dock.** Printed in one piece. |
| ![Plug sitting too low](images/photos/4_plug_too_low.jpg) | **4. Plugs too low.** With the cases on, the phone didn't connect and the buds connected too lightly to charge. |
| ![Cable at charging height](images/photos/5_charging_height.jpg) | **5. Finding the right height.** Plugging the cable in by hand showed how much of the grip has to go inside the case. |

**6. New holders.** They clamp the plug higher, and a raised collar sets the height against the case. Only these two parts were reprinted.

### Lessons for next time

- Measure devices with their cases on, and test the real cables in the real cases before printing the big part.
- Print small test parts first. They cost about 20 g and caught the ring mistake before the dock was printed.
- The sound groove in the phone seat is wider than it should be and leaves only a narrow ledge. The phone holder's collar now supports the phone there.
- Let the device set a height instead of measuring it.

## Change the design

The model is written in Python with [CadQuery](https://cadquery.readthedocs.io). Sizes are in millimetres. For another buds case, change the `collar(57,33.4,16.2)` line in [`source/dock.py`](source/dock.py): opening width, opening depth, corner radius.

```bash
pip install cadquery trimesh shapely numpy
cd source
python dock.py      # CAD model to source/build
python export.py    # print files and the web preview
cd illustrations && npm i playwright && node render.js    # guide pictures
```

The coastline comes from [Natural Earth](https://www.naturalearthdata.com) (public domain), through the [world-atlas](https://github.com/topojson/world-atlas) package.
