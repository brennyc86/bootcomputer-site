# AGENTS.md: de Bootcomputer-website aanpassen (voor elke AI)

Dit is de productsite van **Bootcomputer**, een open, niet-commercieel boordcomputerproject. De firmware die erop draait heet **BKOS**.
De site draait op GitHub Pages (`https://brennyc86.github.io/bootcomputer-site/`, later `https://bootcomputer.nl`).
Elke push naar `main` staat binnen een paar minuten live. Er is geen build-stap.

## Waar staat wat
- `inhoud.json`: **alle teksten**, functies, downloads en links. Bijna elke wijziging hoort alleen hier.
- `index.html`: de opbouw van de pagina (secties met `data-veld="..."` en lege lijsten die `site.js` vult).
- `site.js`: zet de inhoud uit `inhoud.json` op de pagina. Haalt de nieuwste stabiele firmware op uit
  `https://raw.githubusercontent.com/brennyc86/BKOS-NUI/main/firmware/releases.json` (veld `url_s3`).
- `stijl.css`: opmaak (kleuren uit het logo: groen `#1c4030`, goud `#d8c48e`).
- `afbeeldingen/`: logo, schermafbeeldingen, foto's, schema's (bron-SVG in `afbeeldingen/bron/`). Schermafbeeldingen bij voorkeur 800×480 (JPEG, ~80% kwaliteit).
  Foto's (`foto-boot-*.jpg`) zijn eigen foto's van de eigenaar (geen foto's van internet gebruiken). `foto-boot-band.jpg` is een brede strook
  voor de fotoband in WordPress (`bc-band`, max 380 px hoog). Schermafbeeldingen met een achtergrondfoto (huispaneel, apps) komen uit de demo
  en hebben dezelfde foto als de ingebakken achtergrond in BKOS (`haven_fotos.h`).
- `.pages.yml`: formulierdefinitie voor Pages CMS. **Voeg je een veld toe aan `inhoud.json`, zet het er dan ook
  in.** Anders laat Pages CMS het veld bij de volgende bewerking weg.
- `tools/maak_wp_home.py` + `tools/wp/`: de WordPress-versie op de eigen server. Sinds 14 dec 2026 staat die live op
  **bootcomputer.nl** (kopie van test.bootcomputer.nl, na akkoord van de eigenaar). Werk eerst op test.bootcomputer.nl; live pas na
  zijn 🚀 (back-up vooraf, database + uploads van test naar live, search-replace van het domein, zichtbaar voor zoekmachines). Het script zet `inhoud.json` om naar WordPress-blokken (klassen `bc-*`); `tools/wp/` bevat de Extra CSS,
  globale stijlen, kop, voet, menu en `toepassen.php` (`wp eval-file`, met `BC_DIR` naar de map). Let op: de eigenaar
  bewerkt de WordPress-pagina zelf; opnieuw genereren overschrijft zijn wijzigingen. Alleen op verzoek.
- `docs/ADVIES.md`: het oorspronkelijke advies (hosting, DNS, licentie, naamswijziging).

## Regels
- Taal: Nederlands, kort en helder, zonder marketingoverdrijving. Engels komt later als `inhoud.en.json`.
- Houd de **testfase-banner** en de **disclaimer** altijd op de site (testfase, eigen risico, geen vervanging van
  navigatie- of veiligheidsapparatuur).
- **Geen privé-gegevens**: geen e-mailadres, telefoonnummer of adres van de eigenaar. Contact loopt via GitHub-issues.
- **Geen tracking, geen cookies en geen externe lettertypes of scripts** (anders is een cookiebanner nodig).
- Noem het project **niet "open source"** (de licentie is niet-commercieel). Zeg "open, vrij te gebruiken voor hobby".
  Licentie: software PolyForm Noncommercial 1.0.0, hardware en documentatie CC BY-NC-SA 4.0, commercieel alleen in
  overleg. Zie `LICENTIE.md`.
- **Namen**: *Bootcomputer* is de naam van het hele project/product (hardware, firmware, apps, site). *BKOS*
  (Brendan Koster OS) is de firmware en blijft zo heten; BKOS is géén oude naam van Bootcomputer. De oude projectnaam
  was "boordcomputer": hooguit klein vermelden (één regel), niet prominent.
- **Geen behuizingsmodellen** van de computer zelf publiceren (geen renders, STL's of beloftes daarover); de eigenaar
  wil die niet openbaar. Losse onderdelen zoals de afdekplaat mogen wel.
- Afbeeldingen: alleen echte schermafbeeldingen (uit de demo of de firmware-renderer `tools/test_bkos_scherm.js` in
  BKOS-NUI), echte foto's of duidelijk schematische tekeningen (bron-SVG in `afbeeldingen/bron/`). Geen AI- of
  stockbeelden die een echt product suggereren. Gebruik geen echte bootnaam in schermafbeeldingen (gebruik DEMO).
- Namen van de telefoonkoppeling: **BKOS Offline connect** (via het netwerk van de boot, zonder internet) en
  **BKOS Online connect** (via internet; heette eerder BKOS Brug). Kort: BKOS Offline / BKOS Online. Benadruk dat de
  bootfuncties zonder internet blijven werken. Zet bij BKOS Online connect altijd dat het **alleen werkt als de boot
  zelf ook met internet verbonden is**. Op de telefoon zie je bij Offline én Online hetzelfde scherm als op de
  Bootcomputer; teken de telefoons in schema's daarom gelijk.
- **Victron niet noemen** (besluit eigenaar, 12 dec 2026: die koppeling werkt nog niet goed genoeg). Ook niet in
  schema's of schermafbeeldingen: het hoofdscherm toont dan onderaan een regel ACCU/ZON/DAG; maak schermafbeeldingen
  uit `app/demo.html` (BKOS-NUI) zonder het `vic`-veld in het `ui`-bericht.
- **Meldingen via WhatsApp (CallMeBot)** zijn een hoofdonderdeel (sectie `meldingen`). Bron in de firmware:
  `melding.h/.ino`, `bericht.ino`, `io.ino` (melding per ingang). Zeg erbij dat een bericht alleen weggaat als de boot
  internet heeft en dat meldingen standaard uit staan (eigen CallMeBot-code nodig). Signal kan ook.
- Beweer niets over functies wat de firmware niet doet. Bron: `CLAUDE.md` en `docs/` in `brennyc86/BKOS-NUI`.
- Schema's: bron-SVG in `afbeeldingen/bron/`, als JPEG 1200 × 720 (SVG 800 × 480 op 1,5×, bijvoorbeeld met headless
  Chrome `--window-size=800,480 --force-device-scale-factor=1.5 --screenshot`).
- Pas het `CNAME`-bestand alleen aan op verzoek van de eigenaar (dit bepaalt het domein).
- Geen build-stap, frameworks of npm toevoegen; de site moet met gewone bestanden blijven werken.

## Controleren voor je pusht
1. `python3 -m json.tool inhoud.json > /dev/null` (geldige JSON? Een fout maakt de hele pagina leeg.)
2. Lokaal bekijken: `python3 -m http.server` in deze map en open `http://localhost:8000/`. Controleer de breedte
   van een telefoon (390 px) en van een computer (1280 px).
3. Commit met een duidelijke Nederlandse omschrijving en push naar `main`.
