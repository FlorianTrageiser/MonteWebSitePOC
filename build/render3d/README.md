# 3D-Bilder des Montessori-Materials (Entwurf 8)

1. `pip install bpy pillow`
2. Arbeitsordner mit `globus.png` und `schrift.ttf` anlegen. `globus.png` erzeugt `globus_textur.py`
   aus Natural-Earth-Ländern (npm `world-atlas`, Kontinente aus `world-countries`),
   `schrift.ttf` ist die Playwrite DE Grund aus `build/assets/fonts`.
3. `python material.py <png-ordner> <arbeitsordner> [name ...]`
4. `python webp.py <png-ordner> build/assets/material`, danach `python3 build/build.py`

Farben: Rosa Turm rosa. Perlen 1 rot, 2 grün, 3 rosa, 4 gelb, 6 lila, 10 gold. Konsonanten rosa, Vokale blau.
Erdteile: Nordamerika orange, Südamerika rosa, Europa rot, Afrika grün, Asien gelb, Australien braun, Antarktis weiß.
Einsatzzylinder in lackierter Buche. Glocken mit weißem Sockel für Stammtöne, schwarzem für Halbtöne.
`webp.py` nimmt die Sättigung etwas zurück, die Farbtöne bleiben gleich.
