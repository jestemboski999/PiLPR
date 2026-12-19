# PiLPR · Obudowa V5

[English assembly guide](V5/README.md) · [Instrukcja po polsku](V5/Instrukcja.txt) · [Model STEP](V5/LPR_V5.step) · [Czasy druku](V5/Czasy_druku.txt)

**V5 to domyślna obudowa PiLPR.** Mieści Raspberry Pi 5 z ekranem Waveshare 3,5″ DSI LCD (H), AI HAT+ 2 z radiatorem i radar HLK-LD2415H. Kamera IMX708 pozostaje na osobnym [uchwycie](mocowanie_kamery_imx708.3mf). Ekran jest od strony kierowcy, a antena radaru od strony szyby.

![Obudowa V5 i boczny przepust taśmy](V5/V5_Widok.png)

## Co wydrukować

| Plik 3MF | Ile razy | Warstwa | Czas ze startem |
|---|---:|---:|---:|
| [01 Korpus](V5/01_Korpus.3mf) | 1 | 0,16 mm | 2 h 15 min |
| [02 Płyta nośna](V5/02_Plyta.3mf) | 1 | 0,20 mm | 41 min |
| [03 Pokrywa](V5/03_Pokrywa.3mf) | 1 | 0,20 mm | 45 min |
| [04 Cztery tulejki](V5/04_Tuleje_x4.3mf) | 1 komplet | 0,16 mm | 12 min |

Drukuj w skali 100% w orientacji zapisanej w plikach. Bambu Studio oszacowało 3 h 52 min i 66,64 g ASA na czterech osobnych płytach dla X1 Carbon z dyszą 0,4 mm. Ustawienia do wyceny to 4 obrysy, 5 warstw góra/dół, 15% gyroid, bez podpór i brimu. Wybierz profil własnego materiału. Pliki zawierają geometrię.

**Przejście z V4** wymaga części 01–03 z V5. Tulejki, śruby i dystanse ze złożonej V4 można wykorzystać ponownie. W V5 górne mocowania są niżej, zmieniła się pozycja radaru i dodano wybrania na osiem języczków. Do tej pory fizycznie złożono V4. W V5 sprawdzono geometrię i cięcie w slicerze.

## Przymiarka i montaż

Wymiary zewnętrzne wynoszą 100 × 80 × 57,6 mm. Kieszeń nad ekranem ma 10,9 mm wysokości. Układ zakłada głośnik oddzielony od skróconej płytki wzmacniacza Adafruit STEMMA Speaker 3885. Pełna płytka ma inne wymiary. Sprawdź wystające luty i wtyczki. Do przymiarki służą opcjonalne próbki [kieszeni](V5/Proby/Kieszen.3mf) i [przepustu taśmy](V5/Proby/Przepust.3mf).

![Języczki pokrywy, widok rozstrzelony i układ górnej kieszeni](V5/V5_Montaz.png)

1. Przy odłączonym zasilaniu wtop cztery inserty M3 długości 5–6 mm w narożniki korpusu od tyłu. Cztery M2 długości 4 mm wtop w krótkie kołnierze płyty od strony HAT. Pełne podpory pozostaw bez wkładek.
2. Przymierz moduły, podłącz ekran, Pi i HAT na dystansach 18 mm. Ułóż taśmę kamery 16 mm w otwartym przepuście 23 × 6 mm przy USB-A. Sprawdź, czy płyta nie przyciska taśmy.
3. Zamocuj radar czterema śrubami M2 × 12 od strony anteny przez PCB i tulejki do insertów w płycie. Podłącz J4 u góry.
4. Wprowadź osiem języczków w wybrania płyty. Pokrywa powinna osiąść swobodnie. Dokręć po przekątnej cztery M3 × 12 do korpusu. Górny gwint ¼″-20 jest drukowany w plastiku.

## Pozostałe uchwyty i archiwum

- [Uchwyt kamery Arducam IMX708](mocowanie_kamery_imx708.3mf) · 32 × 33 × 10 mm
- [Uchwyt przy tablicy](mocowanie_tablicy.3mf) · 42 × 50 × 15 mm
- Archiwalny uchwyt Raspberry Pi V3 · [3MF](mocowanie_raspberry_v3.3mf) · [STL](mocowanie_raspberry_v3.stl) · 44 × 86 × 70 mm. To wcześniejszy projekt. Pliki pozostają pod starymi adresami.
