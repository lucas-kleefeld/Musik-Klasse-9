/* Lehrerseite: Vorträge bewerten. Alles bleibt im Browser (localStorage), nichts wird übertragen. */
(function () {
  "use strict";
  var D = window.BEW, KEY = "m9-bewertungen";
  var app = document.getElementById("app"), druck = document.getElementById("druck");
  var aktuell = null;

  function lies() { try { return JSON.parse(localStorage.getItem(KEY)) || []; } catch (e) { return []; } }
  function schreib(l) { try { localStorage.setItem(KEY, JSON.stringify(l)); return true; } catch (e) { return false; } }
  function el(tag, attr, kinder) {
    var n = document.createElement(tag);
    for (var k in (attr || {})) {
      if (k === "text") n.textContent = attr[k];
      else if (k.slice(0, 2) === "on") n.addEventListener(k.slice(2), attr[k]);
      else n.setAttribute(k, attr[k]);
    }
    (kinder || []).forEach(function (c) { if (c) n.appendChild(typeof c === "string" ? document.createTextNode(c) : c); });
    return n;
  }
  function heute() { var d = new Date(); return d.toISOString().slice(0, 10); }
  function datumDE(s) { return s ? s.split("-").reverse().join(".") : ""; }
  function zeilen() { var r = []; D.kriterien.forEach(function (g) { g[1].forEach(function (t) { r.push(t); }); }); return r; }
  var ZEILEN = zeilen();
  function summe(b) { var s = 0; ZEILEN.forEach(function (_, i) { if (typeof b.wertung[i] === "number") s += b.wertung[i]; }); return s; }
  function offen(b) { return ZEILEN.filter(function (_, i) { return typeof b.wertung[i] !== "number"; }).length; }
  function speichern() {
    if (!aktuell) return;
    var l = lies(), i = l.findIndex(function (x) { return x.id === aktuell.id; });
    aktuell.geaendert = Date.now();
    if (i < 0) l.push(aktuell); else l[i] = aktuell;
    if (!schreib(l)) alarm("Speichern hat nicht geklappt. Ist der private Modus an?");
  }
  function alarm(t) { var h = document.querySelector(".lk-meldung"); if (h) h.textContent = t; }

  /* ---------- Übersicht ---------- */
  function uebersicht() {
    aktuell = null;
    app.innerHTML = "";
    var l = lies().sort(function (a, b) { return (a.jahrzehnt - b.jahrzehnt) || a.name.localeCompare(b.name, "de"); });
    app.appendChild(el("header", { "class": "lk-kopf" }, [
      el("div", {}, [el("p", { "class": "ober", text: "Musik Klasse 9 · Für Lehrkräfte" }), el("h1", { text: "Vorträge bewerten" })]),
      el("button", { "class": "lk-haupt", text: "+ Neue Bewertung", onclick: function () { neu(); } })
    ]));
    app.appendChild(el("p", { "class": "lk-info", text: "Die Bewertungen werden nur in diesem Browser auf diesem Gerät gespeichert. Es wird nichts übertragen. Lade ab und zu eine Sicherung herunter." }));
    app.appendChild(el("p", { "class": "lk-meldung" }));
    if (!l.length) {
      app.appendChild(el("p", { "class": "lk-leer", text: "Noch keine Bewertungen. Tippe auf „Neue Bewertung“." }));
    } else {
      var tab = el("table", { "class": "lk-liste" }, [el("tr", {}, ["Name", "Klasse", "Jahrzehnt", "Datum", "Punkte", "Note", ""].map(function (t) { return el("th", { text: t }); }))]);
      l.forEach(function (b) {
        var j = D.jahrzehnte[b.jahrzehnt], o = offen(b);
        tab.appendChild(el("tr", { "class": "lk-zeile", onclick: function () { bearbeiten(b.id); } }, [
          el("td", { text: b.name || "(ohne Namen)" }), el("td", { text: b.klasse }), el("td", { text: j.titel.replace("Die ", "") }),
          el("td", { text: datumDE(b.datum) }),
          el("td", { text: summe(b) + " / " + D.max + (o ? " (" + o + " offen)" : "") }), el("td", { text: b.note }),
          el("td", {}, [el("button", { "class": "lk-klein", text: "Öffnen" })])
        ]));
      });
      app.appendChild(tab);
    }
    var datei = el("input", { type: "file", accept: ".json,application/json", style: "display:none", onchange: laden });
    app.appendChild(el("div", { "class": "lk-knoepfe" }, [
      el("button", { text: "Als Tabelle (CSV) herunterladen", onclick: csv, disabled: l.length ? null : "" }),
      el("button", { text: "Sicherung herunterladen", onclick: sichern, disabled: l.length ? null : "" }),
      el("button", { text: "Sicherung laden", onclick: function () { datei.click(); } }), datei,
      el("button", { text: "Alle drucken", onclick: function () { drucken(l); }, disabled: l.length ? null : "" })
    ]));
    if (!l.length) app.querySelectorAll("button[disabled='']").forEach(function (b) { b.disabled = true; });
  }

  function neu() {
    aktuell = { id: "b" + Date.now().toString(36) + Math.random().toString(36).slice(2, 6), jahrzehnt: 0, name: "", klasse: "",
      datum: heute(), dauer: "", genannt: {}, wertung: {}, note: "", bemerkung: "" };
    editor(true);
  }
  function bearbeiten(id) {
    aktuell = lies().find(function (x) { return x.id === id; });
    if (aktuell) editor(false);
  }

  /* ---------- Bewertung bearbeiten ---------- */
  function editor(istNeu) {
    var b = aktuell;
    app.innerHTML = "";
    var summenAnzeige = el("span", { "class": "lk-summe" });
    function aktualisiereSumme() {
      var o = offen(b);
      summenAnzeige.textContent = summe(b) + " / " + D.max + " Punkte" + (o ? " · " + o + " Kriterien offen" : "");
    }
    function feld(label, key, typ, breite) {
      return el("label", { "class": "lk-feld", style: breite ? "flex:" + breite : "" }, [el("span", { text: label }),
        el("input", { type: typ || "text", value: b[key] || "", oninput: function (e) { b[key] = e.target.value; speichern(); } })]);
    }
    app.appendChild(el("header", { "class": "lk-kopf" }, [
      el("button", { "class": "lk-zurueck", text: "← Übersicht", onclick: function () { if (b.name || summe(b) || Object.keys(b.genannt).length) speichern(); uebersicht(); } }),
      el("div", { "class": "lk-rechts" }, [summenAnzeige,
        el("button", { text: "Drucken", onclick: function () { speichern(); drucken([b]); } }),
        el("button", { "class": "lk-loeschen", text: "Löschen", onclick: function () {
          if (!confirm("Diese Bewertung wirklich löschen?")) return;
          schreib(lies().filter(function (x) { return x.id !== b.id; })); uebersicht();
        } })])
    ]));
    app.appendChild(el("div", { "class": "lk-felder" }, [feld("Name", "name", "text", 3), feld("Klasse", "klasse", "text", 1),
      feld("Datum", "datum", "date", 1.4), feld("Dauer (Min.)", "dauer", "number", 1)]));

    // Jahrzehnt
    var jz = el("div", { "class": "lk-jahrzehnte" });
    D.jahrzehnte.forEach(function (j, i) {
      jz.appendChild(el("button", { "class": "lk-jz" + (b.jahrzehnt === i ? " an" : ""), "aria-pressed": b.jahrzehnt === i ? "true" : "false",
        text: j.titel.replace("Die ", ""), onclick: function () {
          if (b.jahrzehnt !== i && Object.keys(b.genannt).length && !confirm("Beim Wechsel des Jahrzehnts werden die Häkchen bei „Genannt?“ gelöscht. Weiter?")) return;
          if (b.jahrzehnt !== i) b.genannt = {};
          b.jahrzehnt = i; speichern(); editor(false);
        } }));
    });
    app.appendChild(el("section", { "class": "lk-block" }, [el("h2", { text: "Jahrzehnt" }), jz]));

    // Genannt
    var j = D.jahrzehnte[b.jahrzehnt];
    var gruppen = [["hintergrund", "Hintergrund"], ["stile", "Stilrichtungen"], ["begriffe", "Fachbegriffe / Merkmale"], ["technik", "Technik"], ["leute", "Musiker*innen und Bands"]];
    var gen = el("div", { "class": "lk-genannt" });
    gruppen.forEach(function (g) {
      var box = el("div", { "class": "lk-ggruppe" + (g[0] === "leute" ? " breit" : "") }, [el("h3", { text: g[1] })]);
      j[g[0]].forEach(function (t) {
        var k = g[0] + ":" + t;
        box.appendChild(el("button", { "class": "lk-chip" + (b.genannt[k] ? " an" : ""), "aria-pressed": b.genannt[k] ? "true" : "false", text: t,
          onclick: function (e) { if (b.genannt[k]) delete b.genannt[k]; else b.genannt[k] = 1;
            e.target.classList.toggle("an"); e.target.setAttribute("aria-pressed", b.genannt[k] ? "true" : "false"); speichern(); } }));
      });
      gen.appendChild(box);
    });
    app.appendChild(el("section", { "class": "lk-block" }, [el("h2", {}, ["Genannt? ", el("small", { text: "Antippen, was im Vortrag vorkommt" })]), gen]));

    // Kriterien
    var tab = el("table", { "class": "lk-krit" }, [el("tr", {}, [el("th", {}), el("th", { text: "voll erfüllt (3)" }), el("th", { text: "weitgehend (2)" }), el("th", { text: "teilweise (1)" }), el("th", { text: "nicht (0)" })])]);
    var n = 0;
    D.kriterien.forEach(function (g) {
      tab.appendChild(el("tr", { "class": "gr" }, [el("th", { colspan: "5", text: g[0] })]));
      g[1].forEach(function (t) {
        var idx = n++, zeile = el("tr", {}, [el("td", { text: t })]);
        [3, 2, 1, 0].forEach(function (w) {
          var knopf = el("button", { "class": "lk-wert" + (b.wertung[idx] === w ? " an" : ""), "aria-label": t + ": " + w + " Punkte", text: String(w),
            onclick: function () {
              b.wertung[idx] = b.wertung[idx] === w ? undefined : w;
              if (b.wertung[idx] === undefined) delete b.wertung[idx];
              zeile.querySelectorAll(".lk-wert").forEach(function (x) { x.classList.toggle("an", x === knopf && b.wertung[idx] === w); });
              aktualisiereSumme(); speichern();
            } });
          zeile.appendChild(el("td", {}, [knopf]));
        });
        tab.appendChild(zeile);
      });
    });
    app.appendChild(el("section", { "class": "lk-block" }, [el("h2", { text: "Bewertung" }), tab]));

    app.appendChild(el("section", { "class": "lk-block lk-abschluss" }, [
      el("label", { "class": "lk-feld lk-note" }, [el("span", { text: "Note" }), el("input", { type: "text", value: b.note, oninput: function (e) { b.note = e.target.value; speichern(); } })]),
      el("label", { "class": "lk-feld", style: "flex:1" }, [el("span", { text: "Bemerkungen" }), el("textarea", { rows: "4", oninput: function (e) { b.bemerkung = e.target.value; speichern(); } }, [b.bemerkung])])
    ]));
    app.appendChild(el("p", { "class": "lk-meldung" }));
    app.appendChild(el("div", { "class": "lk-knoepfe" }, [el("button", { "class": "lk-haupt", text: "Fertig, zur Übersicht", onclick: function () { speichern(); uebersicht(); } })]));
    aktualisiereSumme();
    if (istNeu) app.querySelector(".lk-felder input").focus();
    window.scrollTo(0, 0);
  }

  /* ---------- Druck ---------- */
  function esc(t) { return String(t == null ? "" : t).replace(/[&<>"]/g, function (c) { return { "&": "&amp;", "<": "&lt;", ">": "&gt;", '"': "&quot;" }[c]; }); }
  function bogenHTML(b) {
    var j = D.jahrzehnte[b.jahrzehnt];
    function haken(key) { return j[key].map(function (t) { var an = b.genannt[key + ":" + t]; return '<span class="hk' + (an ? " an" : "") + '">' + (an ? "☒" : "☐") + " " + esc(t) + "</span>"; }).join(""); }
    var z = "", n = 0;
    D.kriterien.forEach(function (g) {
      z += '<tr class="gr"><th colspan="5">' + esc(g[0]) + "</th></tr>";
      g[1].forEach(function (t) { var w = b.wertung[n++]; z += "<tr><td>" + esc(t) + "</td>" + [3, 2, 1, 0].map(function (x) { return "<td" + (w === x ? ' class="an"' : "") + ">" + (w === x ? "☒" : "☐") + "</td>"; }).join("") + "</tr>"; });
    });
    var bem = esc(b.bemerkung).replace(/\n/g, "<br>");
    return '<section class="bogen"><header><div><p class="ober">Bewertungsbogen · Vortrag Rockgeschichte</p><h1>' + esc(j.titel) + " <span>" + esc(j.unter) + "</span></h1></div>" +
      '<div class="felder"><p>Name: <span class="wert">' + esc(b.name) + '</span></p><p>Klasse: <span class="wert">' + esc(b.klasse) + "</span></p>" +
      '<p>Datum: <span class="wert k">' + esc(datumDE(b.datum)) + '</span> &nbsp; Dauer: <span class="wert k">' + esc(b.dauer) + "</span> Min.</p></div></header>" +
      '<div class="abhaken"><p class="kopf">Genannt?</p><div class="spalten"><div><h3>Hintergrund</h3>' + haken("hintergrund") + "</div><div><h3>Stilrichtungen</h3>" + haken("stile") +
      "</div><div><h3>Fachbegriffe / Merkmale</h3>" + haken("begriffe") + "</div><div><h3>Technik</h3>" + haken("technik") + '</div><div class="breit"><h3>Musiker*innen und Bands</h3>' + haken("leute") + "</div></div></div>" +
      '<table class="bew"><tr><th></th><th>voll erfüllt<br><small>3</small></th><th>weitgehend<br><small>2</small></th><th>teilweise<br><small>1</small></th><th>nicht<br><small>0</small></th></tr>' + z + "</table>" +
      '<div class="fuss"><div class="summe"><p>Punkte: <span class="wert">' + summe(b) + "</span> / " + D.max + '</p><p>Note: <span class="wert">' + esc(b.note) + '</span></p></div><div class="bem"><p>Bemerkungen:</p><div class="bemtext">' + bem + "</div></div></div></section>";
  }
  function drucken(liste) {
    druck.innerHTML = liste.map(bogenHTML).join("");
    window.print();
  }

  /* ---------- Export ---------- */
  function herunterladen(name, inhalt, typ) {
    var a = el("a", { href: URL.createObjectURL(new Blob([inhalt], { type: typ })), download: name });
    document.body.appendChild(a); a.click(); setTimeout(function () { URL.revokeObjectURL(a.href); a.remove(); }, 500);
  }
  function csv() {
    var kopf = ["Name", "Klasse", "Jahrzehnt", "Datum", "Dauer (Min.)"].concat(ZEILEN, ["Punkte", "Note", "Bemerkungen"]);
    var q = function (v) { v = String(v == null ? "" : v); return /[;"\n]/.test(v) ? '"' + v.replace(/"/g, '""') + '"' : v; };
    var rows = [kopf.map(q).join(";")];
    lies().forEach(function (b) {
      rows.push([b.name, b.klasse, D.jahrzehnte[b.jahrzehnt].titel.replace("Die ", ""), datumDE(b.datum), b.dauer]
        .concat(ZEILEN.map(function (_, i) { return typeof b.wertung[i] === "number" ? b.wertung[i] : ""; }), [summe(b), b.note, b.bemerkung]).map(q).join(";"));
    });
    herunterladen("Vortraege-Musik9.csv", "\ufeff" + rows.join("\r\n"), "text/csv;charset=utf-8");
  }
  function sichern() { herunterladen("Sicherung-Vortraege-Musik9.json", JSON.stringify({ art: "m9-bewertungen", v: 1, liste: lies() }, null, 1), "application/json"); }
  function laden(e) {
    var f = e.target.files[0]; if (!f) return;
    f.text().then(function (t) {
      var d = JSON.parse(t); if (!d || d.art !== "m9-bewertungen" || !Array.isArray(d.liste)) throw new Error();
      var l = lies(), ids = {}; l.forEach(function (x) { ids[x.id] = 1; });
      var neue = d.liste.filter(function (x) { return x && x.id && !ids[x.id] && typeof x.jahrzehnt === "number" && D.jahrzehnte[x.jahrzehnt]; });
      schreib(l.concat(neue)); uebersicht(); alarm(neue.length + " Bewertung(en) geladen.");
    }).catch(function () { alarm("Diese Datei ist keine Sicherung dieser Seite."); });
  }

  uebersicht();
})();
