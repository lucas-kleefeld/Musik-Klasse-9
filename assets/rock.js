/* Schlagzeug-Hörbeispiele: Der Browser erzeugt alle Klänge selbst. Keine Aufnahmen, keine Datenübertragung. */
(function () {
  "use strict";
  var ctx = null, rauschen = null, laufend = null;

  function audio() {
    if (!ctx) {
      var AC = window.AudioContext || window.webkitAudioContext;
      if (!AC) return null;
      ctx = new AC();
      var n = ctx.sampleRate * 2, buf = ctx.createBuffer(1, n, ctx.sampleRate), d = buf.getChannelData(0);
      for (var i = 0; i < n; i++) d[i] = Math.random() * 2 - 1;
      rauschen = buf;
    }
    if (ctx.state === "suspended") ctx.resume();
    return ctx;
  }

  function huellkurve(t, spitze, dauer, halten) {
    var g = ctx.createGain();
    g.gain.setValueAtTime(0.0001, t);
    g.gain.exponentialRampToValueAtTime(spitze, t + 0.003);
    if (halten) {
      g.gain.setValueAtTime(spitze * 0.7, t + halten);
      g.gain.linearRampToValueAtTime(0.0001, t + halten + 0.015);
    } else {
      g.gain.exponentialRampToValueAtTime(0.0001, t + dauer);
    }
    return g;
  }
  function geraeusch(t, filterTyp, frequenz, spitze, dauer, ziel, halten) {
    var q = ctx.createBufferSource(); q.buffer = rauschen;
    var f = ctx.createBiquadFilter(); f.type = filterTyp; f.frequency.value = frequenz;
    var g = huellkurve(t, spitze, dauer, halten);
    q.connect(f); f.connect(g); g.connect(ziel);
    q.start(t, Math.random()); q.stop(t + (halten ? halten + 0.05 : dauer + 0.05));
  }

  var KLANG = {
    "Bassdrum": function (t, z, v) {
      var o = ctx.createOscillator(); o.type = "sine";
      o.frequency.setValueAtTime(150, t); o.frequency.exponentialRampToValueAtTime(45, t + 0.12);
      var g = huellkurve(t, 1.0 * v, 0.35); o.connect(g); g.connect(z); o.start(t); o.stop(t + 0.4);
    },
    "Snare": function (t, z, v, gated) {
      var o = ctx.createOscillator(); o.type = "triangle"; o.frequency.setValueAtTime(190, t);
      var g = huellkurve(t, 0.35 * v, 0.12); o.connect(g); g.connect(z); o.start(t); o.stop(t + 0.15);
      if (gated) geraeusch(t, "bandpass", 1500, 0.9 * v, 0, z, 0.32);
      else geraeusch(t, "highpass", 1200, 0.55 * v, 0.18, z);
    },
    "Hi-Hat": function (t, z, v) { geraeusch(t, "highpass", 7500, 0.28 * v, 0.05, z); },
    "Hi-Hat offen": function (t, z, v) { geraeusch(t, "highpass", 7000, 0.3 * v, 0.28, z); },
    "Klatschen": function (t, z, v) {
      [0, 0.011, 0.022].forEach(function (d, i) { geraeusch(t + d, "bandpass", 1300, 0.7 * v, i === 2 ? 0.14 : 0.01, z); });
    },
    "Tom": function (t, z, v) {
      var o = ctx.createOscillator(); o.type = "sine";
      o.frequency.setValueAtTime(110, t); o.frequency.exponentialRampToValueAtTime(70, t + 0.25);
      var g = huellkurve(t, 0.9 * v, 0.45); o.connect(g); g.connect(z); o.start(t); o.stop(t + 0.5);
      geraeusch(t, "lowpass", 600, 0.25 * v, 0.08, z);
    },
    "Crash": function (t, z, v) { geraeusch(t, "highpass", 4500, 0.35 * v, 1.4, z); }
  };

  function aufbauen(box) {
    var D = JSON.parse(box.querySelector("script").textContent);
    var varianten = D.varianten || null, aktiv = varianten ? Object.keys(varianten)[0] : null;
    var raster = box.querySelector(".beat-raster"), knopf = box.querySelector(".beat-start");
    var regler = box.querySelector(".beat-tempo"), tempoText = box.querySelector(".beat-bpm");
    var zellen = [], spuren, bpm, laut;

    function laden() {
      var v = varianten ? varianten[aktiv] : D;
      spuren = v.spuren; bpm = v.bpm || D.bpm; laut = v.laut || 1;
      regler.value = bpm; tempoText.textContent = bpm;
      zeichnen();
    }
    function zeichnen() {
      var h = '<span></span>';
      for (var k = 0; k < 16; k++) h += '<span class="zaehl">' + (k % 4 === 0 ? (k / 4 + 1) : (k % 4 === 2 ? "+" : "")) + "</span>";
      Object.keys(spuren).forEach(function (name) {
        if (!spuren[name]) return;
        h += '<span class="name">' + name + "</span>";
        for (var k = 0; k < 16; k++) h += '<span class="zelle' + (spuren[name][k] === "x" ? " an" : "") + (k % 4 === 0 ? " zz" : "") + '" data-k="' + k + '"></span>';
      });
      raster.innerHTML = h;
      zellen = [];
      for (var k = 0; k < 16; k++) zellen.push(raster.querySelectorAll('.zelle[data-k="' + k + '"]'));
      raster.setAttribute("aria-label", "Rhythmus " + (aktiv || D.titel) + ": " + Object.keys(spuren).filter(function (n) { return spuren[n]; }).map(function (n) {
        var z = []; for (var k = 0; k < 16; k++) if (spuren[n][k] === "x") z.push(k % 4 === 0 ? String(k / 4 + 1) : (k % 4 === 2 ? (Math.floor(k / 4) + 1) + "+" : "")); return n + " auf " + z.filter(Boolean).join(", ");
      }).join("; "));
    }
    function zeitVon(k, takt) {
      var schlag = 60 / bpm, sub = k % 4, pos = sub * 0.25;
      if (D.swing && sub === 2) pos = D.swing;
      return (Math.floor(k / 4) + pos) * schlag + takt * 4 * schlag;
    }
    function markieren(k) {
      raster.querySelectorAll(".jetzt").forEach(function (z) { z.classList.remove("jetzt"); });
      if (k >= 0) zellen[k].forEach(function (z) { z.classList.add("jetzt"); });
    }

    var start = 0, schritt = 0, takt = 0, timer = null, ausgang = null;
    function planen() {
      while (true) {
        var t = start + zeitVon(schritt, takt);
        if (t > ctx.currentTime + 0.12) break;
        Object.keys(spuren).forEach(function (name) {
          if (spuren[name] && spuren[name][schritt] === "x" && KLANG[name]) KLANG[name](Math.max(t, ctx.currentTime), ausgang, laut, D.gated);
        });
        (function (k, wann) { setTimeout(function () { if (laufend === stopp) markieren(k); }, Math.max(0, (wann - ctx.currentTime) * 1000)); })(schritt, t);
        schritt++; if (schritt === 16) { schritt = 0; takt++; }
      }
    }
    function stopp() {
      clearInterval(timer); timer = null;
      if (ausgang) { try { ausgang.gain.setTargetAtTime(0, ctx.currentTime, 0.02); } catch (e) {} ausgang = null; }
      knopf.textContent = "▶ Abspielen"; knopf.setAttribute("aria-pressed", "false");
      if (laufend === stopp) laufend = null;
      markieren(-1);
    }
    function los() {
      if (!audio()) { knopf.textContent = "Ton wird nicht unterstützt"; return; }
      if (laufend) laufend();
      ausgang = ctx.createGain(); ausgang.gain.value = 0.8; ausgang.connect(ctx.destination);
      start = ctx.currentTime + 0.08; schritt = 0; takt = 0;
      laufend = stopp; timer = setInterval(planen, 25); planen();
      knopf.textContent = "■ Stopp"; knopf.setAttribute("aria-pressed", "true");
    }
    knopf.addEventListener("click", function () { if (laufend === stopp) stopp(); else los(); });
    regler.addEventListener("input", function () {
      var alt = bpm; bpm = +regler.value; tempoText.textContent = bpm;
      if (laufend === stopp) { var jetzt = ctx.currentTime, verstrichen = jetzt - start; start = jetzt - verstrichen * alt / bpm; }
    });
    box.querySelectorAll(".beat-variante").forEach(function (b) {
      b.addEventListener("click", function () {
        aktiv = b.getAttribute("data-v");
        box.querySelectorAll(".beat-variante").forEach(function (x) { x.setAttribute("aria-pressed", x === b ? "true" : "false"); });
        var lief = laufend === stopp; laden(); if (lief) { stopp(); los(); }
      });
    });
    laden();
  }

  document.addEventListener("visibilitychange", function () { if (document.hidden && laufend) laufend(); });
  function init() { document.querySelectorAll(".beat").forEach(aufbauen); }
  if (document.readyState === "loading") document.addEventListener("DOMContentLoaded", init); else init();
})();
