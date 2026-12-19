# PiLPR V5 Air enclosure

[Polska instrukcja](../README.md) · [Fusion-compatible STEP](LPR_V5.step) · [Assembly diagram](V5_Montaz_en.png)

V5 Air is the default PiLPR enclosure for Raspberry Pi 5, a Waveshare 3.5″ DSI LCD (H) touchscreen, an AI HAT+ 2 with heatsink and an HLK-LD2415H radar. The display faces the driver. The antenna faces the windscreen. The IMX708 uses a [separate camera mount](../mocowanie_kamery_imx708.3mf).

![V5 Air enclosure and camera ribbon opening](V5_Widok_en.png)

## Print list

| Part | Quantity | Layer height | ASA estimate |
|---|---:|---:|---:|
| [01 Body](01_Korpus.3mf) | 1 | 0.16 mm | 39.34 g |
| [02 Carrier](02_Plyta.3mf) | 1 | 0.20 mm | 9.14 g |
| [03 Rear cover](03_Pokrywa.3mf) | 1 | 0.20 mm | 16.43 g |
| [04 Radar spacers](04_Tuleje_x4.3mf) | 1 set of four | 0.16 mm | 0.56 g |

Print at 100% in the supplied orientation. These 3MF files contain geometry. Select your printer and material profile. Bambu Studio estimated 4 h 02 min and 65.47 g across four jobs on an X1 Carbon with a 0.4 mm nozzle, ASA, four walls, five top and bottom layers, 15% gyroid, no brim and no supports.

**Build status** · V5 Air has passed CAD and slicing checks. A physical fit test is still pending.

## Cooling

Keep the Raspberry Pi Active Cooler connected to the FAN header. Leave clearance around the vents beside USB-A and below the body. The opposite side has 13 extra slots at heatsink height. Keep the camera ribbon clear of the vents. Cooling performance still needs to be measured with the printed case.

![USB-side inlets and the vents facing the cooler fins](V5_Air_en.png)

## Fasteners

| Part | Screws | Heat-set inserts | Insert hole |
| ---|---|---|--- |
| Cover | 4 × M3 × 12 mm | 4 × M3, 5–6 mm long | Ø4.1 × 7 mm in body |
| Radar | 4 × M2 × 12 mm | 4 × M2, 4 mm long | Ø3.15 × 4.6 mm in carrier |

## Check the upper compartment

The case measures 100 × 80 × 57.6 mm. The upper compartment has 10.9 mm of clearance. The layout assumes a separate speaker and a shortened amplifier board from an Adafruit STEMMA Speaker 3885. Check the fit before printing, especially if your board is intact. Allow for solder joints, plugs, wires and mounting tape. Optional test pieces cover the [upper compartment](Proby/Kieszen.3mf) and [ribbon opening](Proby/Przepust.3mf).

| Component | Assumed width × depth × height |
|---|---|
| Voltage converter | 39.4 × 19.5 × 9 mm |
| Speaker | 30 × 20 × 5 mm |
| Shortened amplifier | 30.5 × 15 × 7 mm |
| RTC battery | Ø20 × 4 mm |

![Top view of the converter, speaker, RTC battery and amplifier](V5_Kieszen_en.png)

The display is at the bottom of the diagram, with USB-A on the left. The converter and speaker sit closest to the screen, with the RTC battery and amplifier behind them. The ¼″-20 suction mount thread is printed directly in the plastic.

## Assembly

![Rear cover, radar, carrier, AI HAT+ 2 with heatsink, Raspberry Pi 5, DSI touchscreen and body](V5_Montaz_en.png)
The windscreen side is on the left. The Hailo-10H sits under the heatsink on the AI HAT+ 2. The PCIe ribbon connects the HAT to the Raspberry Pi 5, and the DSI ribbon connects the touchscreen to the Pi. Cables are omitted for clarity.

1. Disconnect power. Fit four M3 heat-set inserts, 5–6 mm long, into the rear corners of the body (Ø4.1 × 7 mm holes). Fit four M2 inserts, 4 mm long, into the short hollow bosses on the HAT side of the carrier (Ø3.15 × 4.6 mm). Leave the solid posts and carrier corner holes clear.
2. Fit the top modules and route the wiring. Connect the display, Pi and HAT with the original 18 mm HAT standoffs. USB-C faces down. Lay the 16 mm camera ribbon in the open 23 × 6 mm notch beside USB-A. Leave a gentle bend and keep the cable clear of the seam.
3. Insert four M2 × 12 mm screws from the antenna side through the radar PCB and spacers into the carrier. Connect J4 at the top. Check that the carrier clears the heatsink.
4. Align the eight locating tabs with the carrier slots. Check that the cover seats without force. Tighten four M3 × 12 mm screws diagonally. Check the camera, radar, mounting and temperatures under load before use.
