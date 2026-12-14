# Bootcomputer.nl: advies en opzet

*Eerste advies, 8 december 2026. Voor bootcomputer.nl en boordcomputer.eu.*

## In het kort

- **Geen extra VPS nodig.** Zet de site op **GitHub Pages** met je eigen domein. Dat is gratis, heeft automatisch HTTPS en je hoeft niets te onderhouden.
- **Downloads** komen van GitHub: de firmware staat er al (via `releases.json`, dezelfde bron als de installer). Gerbers en de Windows-installer gaan via **GitHub Releases**.
- **Zelf aanpassen**: alle teksten staan in één bestand, `inhoud.json`. Dat pas je aan in de GitHub-webeditor, met **Pages CMS** (formulier in de browser) of door een AI. Die leest eerst `AGENTS.md`.
- **De basis staat klaar**: repo `brennyc86/bootcomputer-site`, testlink `https://brennyc86.github.io/bootcomputer-site/`.
- **Wat jij doet**: DNS instellen bij je registrar (zie stap 4), een licentie kiezen (stap 6) en besluiten hoe ver de naamswijziging gaat (stap 7).

## 1. Hosting: drie opties

| Optie | Voordelen | Nadelen |
|---|---|---|
| **GitHub Pages + eigen domein** (aanbevolen) | Gratis, HTTPS (Let's Encrypt) automatisch, staat naast je code, elke commit is meteen live, geen onderhoud, AI's kunnen er via git bij | Alleen statische pagina's (geen eigen server-code); één domein per repo; GitHub logt bezoekers-IP's (zoals elke host) |
| **Cloudflare Pages** | Ook gratis en snel, doorverwijzingen en headers goed in te stellen, cookieloze bezoekersstatistiek mogelijk | Extra account en koppeling met GitHub; je beheert dan twee plekken. Handig als je je DNS toch al naar Cloudflare verhuist |
| **Eigen kleine VPS** (~4-6 euro per maand) | Volledige vrijheid (forum, eigen downloadserver, e-mail) | Zelf beveiligingsupdates, certificaten, back-ups en storingen regelen. Voor een statische productsite levert het niets op |

**Advies:** GitHub Pages. Een VPS pas overwegen als er echt server-code nodig is. De Cloudflare Workers die je al gebruikt (relay, meldingen) dekken dat nu ook.

## 2. Hoe de site in elkaar zit

Er is geen build-stap. Je hebt deze bestanden:

- `inhoud.json`: **alle teksten**, de functies, de downloads en de links. Dit is het enige bestand dat je normaal aanpast.
- `index.html`, `stijl.css`, `site.js`: de opmaak. `site.js` zet de teksten uit `inhoud.json` op de pagina en haalt de nieuwste stabiele firmwareversie automatisch op uit `BKOS-NUI/firmware/releases.json`.
- `afbeeldingen/`: logo, schermafbeelding (uit de demo) en twee eigen foto's van de boot (dezelfde als de ingebakken achtergrond in BKOS).
- `AGENTS.md`: instructies voor elke AI (Claude, Grok, ChatGPT, Gemini) die de site aanpast.
- `.pages.yml`: instellingen voor Pages CMS.

**Drie manieren om aan te passen:**

1. **GitHub-webeditor**: open `inhoud.json` op github.com, klik op het potlood, pas de tekst aan en klik op *Commit changes*. Een minuut later staat het live.
2. **Pages CMS** (https://pagescms.org): log in met GitHub en kies de repo. Je krijgt een formulier met velden ("Functies", "Downloads", ...) en kunt ook afbeeldingen uploaden. Het is gratis en er hoeft niets geïnstalleerd te worden. *Decap CMS kan ook, maar heeft op GitHub Pages een eigen inlogserver (OAuth) nodig. Dat is meer gedoe voor hetzelfde resultaat.*
3. **Een andere AI**: geef hem de repo en zeg "lees eerst AGENTS.md". Daarin staat wat hij wel en niet mag aanpassen en hoe hij moet controleren.

## 3. Downloads

- **Firmware**: blijft zoals het is. CI bouwt, en bij een promotie naar stabiel komt er een tag plus een regel in `releases.json`. De site leest die lijst en toont automatisch een knop "Download versie X". Je hoeft niets bij te houden.
- **Aanvulling (aanbevolen)**: maak bij elke promotie naar stabiel ook een **GitHub Release** met de `.bin`-bestanden als bijlage. Dan krijg je een nette releasepagina met wijzigingen. Er is dan ook een vaste link die altijd naar de nieuwste versie wijst: `https://github.com/brennyc86/BKOS-NUI/releases/latest/download/bkos_esp32s3_8048s070.bin`. Dit kan als stap in het promotieproces (of in CI) worden opgenomen.
- **Windows-installer**: staat al als Release in `BKOS-installer` (tag `latest`). De site linkt naar `releases/latest`.
- **Web-installer**: `https://brennyc86.github.io/BKOS-NUI/installer/` (bestaat al).
- **Gerbers**: zet ze in een aparte hardware-repo (bijvoorbeeld `bootcomputer-hardware`) met de bronbestanden (KiCad of EasyEDA), een schema als PDF en een stuklijst (BOM). Plaats bij elke printplaatversie een **Release** met de gerber-zip. Op de site staat nu "Binnenkort".
- **3D-printbestanden**: de afdekplaat staat al in `bkos-afdekplaat`. Behuizingen kunnen in dezelfde hardware-repo.

## 4. DNS bij je registrar (bootcomputer.nl)

Log in bij de partij waar je de domeinen hebt geregistreerd en open het DNS-beheer van **bootcomputer.nl**. Verwijder eerst bestaande A- en AAAA-records op de hoofdnaam (meestal een parkeerpagina) en een eventuele "URL-doorschakeling". Voeg daarna toe:

| Type | Naam | Waarde |
|---|---|---|
| A | @ (leeg) | 185.199.108.153 |
| A | @ | 185.199.109.153 |
| A | @ | 185.199.110.153 |
| A | @ | 185.199.111.153 |
| AAAA | @ | 2606:50c0:8000::153 |
| AAAA | @ | 2606:50c0:8001::153 |
| AAAA | @ | 2606:50c0:8002::153 |
| AAAA | @ | 2606:50c0:8003::153 |
| CNAME | www | brennyc86.github.io. |

**Domein verifiëren (aanbevolen, voorkomt dat iemand anders je domein aan zijn GitHub koppelt):** ga op GitHub naar *Settings* (van je account, niet de repo) > *Pages* > *Add a domain* en vul `bootcomputer.nl` in. GitHub toont dan een **TXT-record** (naam `_github-pages-challenge-brennyc86`, met een code als waarde). Zet dat erbij in de DNS en klik op *Verify*.

**Daarna in de repo** (dit kan ik ook doen zodra je meldt dat de DNS staat): *Settings* > *Pages* > *Custom domain* = `bootcomputer.nl` > *Save*. Wacht tot de controle groen is (minuten tot een paar uur) en vink dan **Enforce HTTPS** aan. GitHub zet daarbij zelf een `CNAME`-bestand in de repo.

*Waarom staat dat CNAME-bestand er nog niet in?* Zodra een eigen domein is ingesteld, stuurt GitHub de testlink door naar bootcomputer.nl. Zolang de DNS niet klaar is, kom je dan op een lege pagina uit en kun je de site dus niet bekijken.

**E-mail (optioneel):** wil je `info@bootcomputer.nl`, dan kan dat via de doorstuurfunctie van je registrar of met Cloudflare Email Routing (gratis). Daarvoor komen er MX-records bij. Op de site staat nu bewust geen e-mailadres, alleen GitHub-issues.

## 5. boordcomputer.eu doorsturen

Eén GitHub-repo kan maar één eigen domein hebben. Er zijn drie opties:

1. **Doorschakeling bij de registrar** (makkelijkst): stel een "permanente doorverwijzing (301)" in naar `https://bootcomputer.nl`. Controleer wel of die ook over **https** werkt. Bij veel registrars werkt alleen http.
2. **Een mini-repo op GitHub Pages** (`boordcomputer-eu-doorsturen`) met alleen een `index.html` die doorverwijst, en daarop het domein boordcomputer.eu. Hetzelfde DNS-recept als hierboven, en wel HTTPS. Dit kan ik maken.
3. **Cloudflare** (als je de nameservers daarheen verhuist): een gratis "Redirect Rule" met HTTPS.

## 6. Licentie

> **Besluit (9 december 2026):** route B. Software valt onder PolyForm Noncommercial 1.0.0, hardware en documentatie onder CC BY-NC-SA 4.0, en commercieel gebruik kan alleen in overleg met een aparte licentie. Daarbij hoort een bijdrage-afspraak in `CONTRIBUTING.md`. Copyrighthouder is Brendan Koster. Op de site staat "open, vrij te gebruiken voor hobby" in plaats van "open source".

### Oorspronkelijke afweging

**Op dit moment staat er in BKOS-NUI geen licentiebestand.** Juridisch betekent dat "alle rechten voorbehouden": anderen mogen de code wel bekijken, maar officieel niet gebruiken. Een licentie is dus nodig voordat je bestanden deelt.

Let op het woord **"open source"**. Volgens de gangbare definitie (OSI) mag open source ook commercieel gebruikt worden. "Niet-commercieel" en "open source" gaan dus strikt genomen niet samen. Er zijn twee routes:

| | **A. Echt open source, met deelplicht** | **B. Open, maar niet-commercieel** |
|---|---|---|
| Firmware/software | **GPL-3.0** | **PolyForm Noncommercial 1.0.0** (Creative Commons is niet bedoeld voor software) |
| Printplaten/gerbers | **CERN-OHL-S-2.0** | **CC BY-NC-SA 4.0** |
| Website/handleidingen | CC BY-SA 4.0 | CC BY-NC-SA 4.0 |
| Commercieel gebruik door anderen | Mag, maar wie verandert en verspreidt moet de broncode en het ontwerp ook delen | Mag niet zonder jouw toestemming (je kunt later wel een aparte licentie geven) |
| Mag je het "open source" noemen? | Ja | Liever niet. Noem het bijvoorbeeld "open en gratis, niet-commercieel" |

**Mijn advies:** kies **route A** als je het belangrijkst vindt dat het project open blijft en anderen kunnen bijdragen. Een bedrijf dat het kopieert moet dan ook alles delen. Kies **route B** als je absoluut niet wilt dat iemand er geld mee verdient. Die keuze kun je later nog verruimen, maar niet makkelijk inperken. De gebruikte bibliotheken houden hun eigen licentie. Lua en ArduinoJson vallen bijvoorbeeld onder MIT, de WebSockets-bibliotheek en de Arduino-core onder LGPL. Dat past bij beide routes, maar zet de bibliotheken wel in een lijst in de README.

De site zegt nu "open-source, niet-commercieel hobbyproject". Kies je route B, dan pas ik dat aan.

## 7. Naamswijziging BKOS → Bootcomputer

> **Bijgewerkt 10 dec 2026 (besluit Brendan):** er is géén naamswijziging van BKOS. *Bootcomputer* is de naam van het
> project/product; *BKOS* blijft de naam van de firmware die erop draait, en het project BKOS blijft bestaan. De oude
> projectnaam was "boordcomputer". De stappen hieronder over het hernoemen van BKOS zijn daarmee vervallen.

De naam zit op veel plekken. **Doe het stap voor stap:**

1. **Nu: alleen de merknaam en de website.** De site heet "Bootcomputer (voorheen BKOS)". Er verandert niets aan de firmware, er gaan geen links stuk en er is geen risico.
2. **Later, als je dat wilt: de zichtbare namen** in de firmware (opstartscherm, infoscherm, naam van de hotspot), de telefoon-app ("BKOS Brug" wordt bijvoorbeeld "Bootcomputer") en de installer-exe. Dat gaat via een gewone beta.
3. **Liever niet (of pas heel laat): de technische namen.**
   - **Reponaam `BKOS-NUI`**: apparaten die al in gebruik zijn halen hun updates van een vast adres (`raw.githubusercontent.com/brennyc86/BKOS-NUI/...` plus een jsdelivr-reserve). Hernoem je de repo, dan kan de OTA-update op bestaande apparaten stoppen met werken. Laat deze naam staan.
   - **De Lua-API `bkos.*`**: alle apps gebruiken die. Laat staan.
   - **Namen van de Cloudflare Workers** (relay, meldingen), sleutels en opslagnamen zijn intern en voor gebruikers onzichtbaar. Laat staan.
   - Het logo heeft nu de letters "BK". Wil je een nieuw logo (bijvoorbeeld "BC" of een bootje), dan is dat een aparte ontwerptaak.

Merkrecht: "bootcomputer" is een algemeen woord en daardoor nauwelijks als merk te beschermen. Voor een niet-commercieel project is registratie niet nodig. Kijk wel even in het register van BOIP of niemand het al als merk voor schermen of elektronica heeft vastgelegd.

## 8. Privacy en disclaimer

- **Privacy**: de site gebruikt geen cookies, geen analytics en geen externe lettertypes. **Een cookiebanner is dus niet nodig.** De enige externe aanvraag is die naar GitHub, voor het nieuwste versienummer. GitHub verwerkt als host de IP-adressen van bezoekers. Dat staat kort in de voettekst. Wil je ooit bezoekersaantallen zien, kies dan iets zonder cookies, zoals Cloudflare Web Analytics of GoatCounter. Dan blijft de banner overbodig.
- **Disclaimer** (staat op de site): testfase, gebruik op eigen risico, geen vervanging van goedgekeurde navigatie- of veiligheidsapparatuur, laat werk aan de elektrische installatie bij twijfel over aan een vakman, geen garantie. Zodra de licentie gekozen is, staat de juridische "geen garantie"-tekst ook in de licentie zelf.

## 9. Volgende stappen

1. Jij: bekijk de testlink en geef aan wat anders moet (teksten, kleuren, volgorde).
2. Jij: DNS voor bootcomputer.nl instellen (stap 4) en het domein verifiëren. Meld het, dan zet ik het eigen domein en HTTPS aan.
3. Jij: kies een licentie (route A of B). Ik zet daarna de licentiebestanden in de repo's en pas de site aan.
4. Jij: kies hoe je boordcomputer.eu wilt doorsturen (registrar of mini-repo).
5. Later: echte schermafbeeldingen (hoofdscherm, weer en getij), een hardware-repo met gerbers, een Engelse versie (`inhoud.en.json`) en GitHub Releases bij elke stabiele versie.
