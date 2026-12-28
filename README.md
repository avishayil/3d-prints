# 3D prints

Everything I've designed and printed, with the files, settings, pictures and lessons from each one.

**Website: [avishayil.github.io/3d-prints](https://avishayil.github.io/3d-prints/)**

<!-- prints:start -->
| | Print | Date | Material | Status |
|---|---|---|---|---|
| <a href="prints/pixel-desk-dock"><img src="prints/pixel-desk-dock/images/cover.jpg" width="200" alt=""></a> | **[Pixel desk dock](prints/pixel-desk-dock)**<br>A drop-on USB-C dock that charges a phone and earbuds with their cases on. Blue, with a world map inlaid in white. | December 2026 | PLA, 2 colours, 180 g | Finished |
| <a href="prints/nuki-rosette"><img src="prints/nuki-rosette/images/cover.jpg" width="200" alt=""></a> | **[Nuki rosette](prints/nuki-rosette)**<br>A white disc that hides the hole and old ring mark behind a Nuki Smart Lock Ultra. | December 2026 | PLA, white, about 16 g | Printed |
<!-- prints:end -->

## Add a print

1. Copy `prints/_template` to `prints/name-of-the-print`.
2. Add the files, a cover picture at `images/cover.jpg` and the details in `print.json` and `README.md`.
3. Run `python tools/build_index.py`. It updates the list above and the website's front page.
4. Commit and push. The website updates by itself.

A print can also have its own web page. Add an `index.html` to its folder and the website links to it. Without one, the website links to the README on GitHub.

This repo is public, so check photos for anything private and remove their location data first.
