// Bootcomputer-site: vult de pagina met de teksten uit inhoud.json.
// Teksten aanpassen? Doe dat in inhoud.json, niet hier.
(function () {
  "use strict";

  // Index van stabiele firmware-releases (dezelfde bron als de installer).
  var RELEASES_URL = "https://raw.githubusercontent.com/brennyc86/BKOS-NUI/main/firmware/releases.json";

  function el(tag, cls, tekst) {
    var e = document.createElement(tag);
    if (cls) e.className = cls;
    if (tekst) e.textContent = tekst;
    return e;
  }

  function link(tekst, href, cls) {
    var a = el("a", cls, tekst);
    a.href = href;
    if (/^https?:/.test(href)) a.rel = "noopener";
    return a;
  }

  function vul(d) {
    document.querySelectorAll("[data-veld]").forEach(function (n) {
      var v = d[n.getAttribute("data-veld")];
      if (typeof v === "string") n.textContent = v;
    });

    var hk = document.getElementById("hero-knoppen");
    (d.hero_knoppen || []).forEach(function (k) {
      hk.appendChild(link(k.tekst, k.link, "knop " + (k.soort === "hoofd" ? "knop-hoofd" : "")));
    });
    if (d.hero_afbeelding && d.hero_afbeelding.bestand) {
      var hi = document.getElementById("hero-img");
      hi.src = d.hero_afbeelding.bestand;
      hi.alt = d.hero_afbeelding.alt || "";
    }

    var fl = document.getElementById("functies-lijst");
    (d.functies || []).forEach(function (f) {
      var k = el("article", "kaart" + (f.afbeelding ? " met-beeld" : ""));
      if (f.afbeelding) {
        var fi = el("img");
        fi.src = f.afbeelding; fi.alt = f.alt || ""; fi.loading = "lazy"; fi.width = 800; fi.height = 480;
        k.appendChild(fi);
      }
      k.appendChild(el("h3", "", f.titel));
      k.appendChild(el("p", "", f.tekst));
      fl.appendChild(k);
    });

    var nl = document.getElementById("namen-lijst");
    (d.namen || []).forEach(function (n) {
      var k = el("article", "kaart naam");
      k.appendChild(el("h3", "", n.titel));
      k.appendChild(el("p", "", n.tekst));
      nl.appendChild(k);
    });

    [["connect-img", d.connect_afbeelding], ["hardware-img", d.hardware_afbeelding], ["meldingen-img", d.meldingen_afbeelding]].forEach(function (paar) {
      var im = document.getElementById(paar[0]);
      if (!im) return;
      if (paar[1] && paar[1].bestand) { im.src = paar[1].bestand; im.alt = paar[1].alt || ""; }
      else im.parentNode.style.display = "none";
    });

    var cl = document.getElementById("connect-lijst");
    (d.connect || []).forEach(function (c) {
      var k = el("article", "kaart connect");
      k.appendChild(el("h3", "", c.titel));
      k.appendChild(el("p", "", c.tekst));
      cl.appendChild(k);
    });

    var ml = document.getElementById("meldingen-lijst");
    (d.meldingen || []).forEach(function (m) {
      var li = el("li");
      li.appendChild(el("strong", "", m.titel + ". "));
      li.appendChild(document.createTextNode(m.tekst));
      ml.appendChild(li);
    });

    var sl = document.getElementById("schermen-lijst");
    (d.schermen || []).forEach(function (s) {
      var fig = el("figure", "scherm-fig");
      if (s.bestand) {
        var img = el("img");
        img.src = s.bestand; img.alt = s.onderschrift || ""; img.loading = "lazy";
        img.width = 800; img.height = 480;
        fig.appendChild(img);
      } else {
        fig.appendChild(el("div", "plek", "Afbeelding volgt"));
      }
      fig.appendChild(el("figcaption", "", s.onderschrift));
      sl.appendChild(fig);
    });

    var hl = document.getElementById("hardware-lijst");
    (d.hardware || []).forEach(function (t) { hl.appendChild(el("li", "", t)); });

    var dl = document.getElementById("downloads-lijst");
    (d.downloads || []).forEach(function (x) {
      var k = el("article", "kaart download");
      k.appendChild(el("h3", "", x.titel));
      var p = el("p", "", x.tekst);
      k.appendChild(p);
      var a;
      if (x.link) a = link(x.knop || "Download", x.link, "knop");
      else { a = el("span", "knop knop-uit", x.knop || "Binnenkort"); }
      k.appendChild(a);
      if (x.automatisch === "firmware_s3") laatsteFirmware(a, p);
      dl.appendChild(k);
    });

    [["meedoen-links", d.meedoen_links], ["licentie-links", d.licentie_links]].forEach(function (paar) {
      var ul = document.getElementById(paar[0]);
      (paar[1] || []).forEach(function (m) {
        var li = el("li");
        li.appendChild(link(m.tekst, m.link));
        ul.appendChild(li);
      });
    });
  }

  // Zet de downloadknop op de nieuwste stabiele firmware voor het 7-inch scherm.
  function laatsteFirmware(knop, p) {
    fetch(RELEASES_URL, { cache: "no-cache" }).then(function (r) { return r.json(); }).then(function (j) {
      var rel = (j.releases || []).filter(function (x) { return x.url_s3; })[0];
      if (!rel) return;
      knop.href = rel.url_s3;
      knop.textContent = "Download versie " + rel.versie;
      p.appendChild(el("span", "meta", " (" + rel.datum + ")"));
    }).catch(function () { /* knop blijft naar de firmwaremap op GitHub wijzen */ });
  }

  fetch("inhoud.json", { cache: "no-cache" })
    .then(function (r) { return r.json(); })
    .then(vul)
    .catch(function () {
      document.querySelector("main").insertAdjacentHTML("afterbegin",
        '<p class="breed fout">De inhoud kon niet worden geladen. Controleer of inhoud.json geldige JSON is.</p>');
    });
})();
