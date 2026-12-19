# PiLPR · Obudowa V5 Air

[English assembly guide](V5/README.md) · [Instrukcja po polsku](V5/Instrukcja.txt) · [Model STEP](V5/LPR_V5.step) · [Czasy druku](V5/Czasy_druku.txt)

**V5 Air to domyślna obudowa PiLPR.** Mieści Raspberry Pi 5 z ekranem Waveshare 3,5″ DSI LCD (H), AI HAT+ 2 z radiatorem i radar HLK-LD2415H. Kamera IMX708 pozostaje na osobnym [uchwycie](mocowanie_kamery_imx708.3mf). Ekran jest od strony kierowcy, a antena radaru od strony szyby.

![Obudowa V5 Air i boczny przepust taśmy](V5/V5_Widok.png)

## Co wydrukować

| Plik 3MF | Ile razy | Warstwa | Czas ze startem |
|---|---:|---:|---:|
| [01 Korpus](V5/01_Korpus.3mf) | 1 | 0,16 mm | 2 h 24 min |
| [02 Płyta nośna](V5/02_Plyta.3mf) | 1 | 0,20 mm | 41 min |
| [03 Pokrywa](V5/03_Pokrywa.3mf) | 1 | 0,20 mm | 45 min |
| [04 Cztery tulejki](V5/04_Tuleje_x4.3mf) | 1 komplet | 0,16 mm | 12 min |

Drukuj w skali 100% w orientacji zapisanej w plikach. Bambu Studio oszacowało 4 h 02 min i 65,47 g ASA na czterech osobnych płytach dla X1 Carbon z dyszą 0,4 mm. Ustawienia do wyceny to 4 obrysy, 5 warstw na górze i na dole, 15% gyroid, bez podpór i brimu. Wybierz profil własnego materiału. Pliki zawierają geometrię.

**Stan projektu** · Model V5 Air przeszedł kontrolę geometrii i cięcie w Bambu Studio. Przymiarka fizyczna jest jeszcze przed nami.

## Chłodzenie

Zostaw fabryczny Raspberry Pi Active Cooler podłączony do złącza FAN. Zapewnij odstęp od szyby i deski przy otworach obok USB-A i pod korpusem. Po stronie przeciwnej do USB-A jest 13 dodatkowych szczelin na wysokości radiatora. Nie zasłaniaj kratek taśmą kamery. Skuteczność chłodzenia wymaga pomiaru po wydruku.

![Wloty przy USB i szczeliny po stronie żeber radiatora](V5/V5_Air.png)

## Śruby i wkładki

| Mocowanie | Śruby | Wkładki termiczne | Otwór pod wkładkę |
| ---|---|---|--- |
| Pokrywa | 4 × M3 × 12 mm | 4 × M3, długość 5–6 mm | Ø4,1 × 7 mm w korpusie |
| Radar | 4 × M2 × 12 mm | 4 × M2, długość 4 mm | Ø3,15 × 4,6 mm w płycie |

## Górna kieszeń

Wymiary zewnętrzne wynoszą 100 × 80 × 57,6 mm. Kieszeń nad ekranem ma 10,9 mm wysokości. Układ zakłada głośnik oddzielony od skróconej płytki wzmacniacza Adafruit STEMMA Speaker 3885. Pełna płytka ma inne wymiary. Sprawdź wystające luty i wtyczki. Do przymiarki służą opcjonalne próbki [kieszeni](V5/Proby/Kieszen.3mf) i [przepustu taśmy](V5/Proby/Przepust.3mf).

![Widok z góry na przetwornicę, głośnik, baterię RTC i wzmacniacz](V5/V5_Kieszen.png)

Patrząc od góry, ustaw ekran od swojej strony i USB-A po lewej. Przymierz głośnik przy kratce, a przetwornicę po drugiej stronie gniazda ¼″-20. Za nimi ułóż wzmacniacz i baterię RTC.

### Kolejność montażu

![Pokrywa, radar, płyta nośna, AI HAT+ 2 z radiatorem, Raspberry Pi 5, ekran DSI i korpus](V5/V5_Montaz.png)
Na rysunku od lewej widać tył obudowy od strony szyby. Hailo-10H znajduje się pod radiatorem na AI HAT+ 2. Taśma PCIe łączy nakładkę z Raspberry Pi 5, a taśma DSI łączy ekran z Pi. Dla czytelności pominięto przewody.

1. Przy odłączonym zasilaniu wtop cztery inserty M3 długości 5–6 mm w narożniki korpusu od tyłu. Cztery M2 długości 4 mm wtop w krótkie kołnierze płyty od strony HAT. Pełne podpory pozostaw bez wkładek.
2. Przymierz moduły, podłącz ekran, Pi i HAT na dystansach 18 mm. Ułóż taśmę kamery 16 mm w otwartym przepuście 23 × 6 mm przy USB-A. Sprawdź, czy płyta nie przyciska taśmy.
3. Zamocuj radar czterema śrubami M2 × 12 od strony anteny przez PCB i tulejki do insertów w płycie. Podłącz J4 u góry.
4. Wprowadź osiem języczków w wybrania płyty. Pokrywa powinna osiąść swobodnie. Dokręć po przekątnej cztery M3 × 12 do korpusu. Górny gwint ¼″-20 jest drukowany w plastiku.

## Pozostałe uchwyty i archiwum

- [Uchwyt kamery Arducam IMX708](mocowanie_kamery_imx708.3mf) · 32 × 33 × 10 mm
- [Uchwyt przy tablicy](mocowanie_tablicy.3mf) · 42 × 50 × 15 mm
- Archiwalny uchwyt Raspberry Pi V3 · [3MF](mocowanie_raspberry_v3.3mf) · [STL](mocowanie_raspberry_v3.stl) · 44 × 86 × 70 mm. To wcześniejszy projekt. Pliki pozostają pod starymi adresami.
