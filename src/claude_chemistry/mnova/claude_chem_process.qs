// Claude Chemistry: process a raw 1D FID in the running MestReNova and export the analysis.
//   MestReNova.exe claude_chem_process.qs -sf "claude_chem_process,<fid path>,<solvent|auto>,<ref old|none>,<ref new|none>,<outDir>,<log>"
// Steps, in order (Samuel's default): Advised Processing (Mestrelab's own 1H/13C template:
// zero filling, apodization, autophase), automatic phase correction, full-auto Whittaker
// baseline (filter and smooth autodetected), reference by solvent. Then automatic GSD peak
// picking, automatic peak classification (compound / solvent / impurity) and automatic
// multiplet analysis. Writes <outDir>/spectrum.json (processed real data) and JSON lines to
// <log>; the last line is {"end": true}. The document is saved as processed.mnova and closed.
var CLAUDE_CHEM_PROCESS_VERSION = "claude-chem-process-0.2";

function _w(path, msg) {
    var f = new File(path); f.open(File.Append);
    var ts = new TextStream(f); ts.write(msg + "\n"); ts.flush(); f.close();
}
function _wnew(path, msg) {
    var f = new File(path); f.open(File.WriteOnly);
    var ts = new TextStream(f); ts.write(msg); ts.flush(); f.close();
}
function _p(s, name) { try { return s.getParam(name); } catch (e) { return null; } }
function _num(x, arg) { try { return (typeof x === "function") ? x(arg) : x; } catch (e) { return null; } }

// Mestrelab's Advised Processing templates (scripts/advisedProcessing.qs, 1D entries).
var ADVISED = {
    "1H": {"ZF.size": 65536, "Apodization.Apply": true, "Apodization.Exp.Apply": false,
           "Apodization.Gauss.Apply": false, "Apodization.Stan.Apply": true,
           "PC.Method": "Regions Analysis", "AbsoluteReference[1].Apply": false},
    "13C": {"ZF.size": 65536, "Apodization.Apply": true, "Apodization.Exp.Apply": true,
            "Apodization.Exp.Value": 2, "Apodization.Gauss.Apply": false,
            "Apodization.Stan.Apply": true, "PC.Method": "Regions Analysis",
            "LP.Backward.Apply": true, "LP.Backward.method": "Toeplitz",
            "AbsoluteReference[1].Apply": false}
};

function _spectrum(doc) {
    var items = doc.itemsByName("NMR Spectrum");
    if (!items.length) { return null; }
    doc.setActiveItem(items[0]);
    return new NMRSpectrum(items[0]);
}

function claude_chem_process(inPath, solvent, refOld, refNew, outDir, log) {
    var doc, spec, steps = [];
    try {
        doc = new Document();
        serialization.importFile(inPath, "", doc);
        Application.lockDocument(doc);  // mainWindow.activeDocument is doc inside the lock
        spec = _spectrum(doc);
        if (!spec || !spec.isValid()) { throw "no NMR spectrum in " + inPath; }
        var nuc = _p(spec, "Nucleus[1]") || "1H";
        var headerSolvent = spec.solvent;
        if (solvent && solvent !== "auto") { spec.solvent = solvent; steps.push("solvent set to " + solvent + " (header: " + headerSolvent + ")"); }

        // 1. Advised Processing
        var p = spec.proc, adv = ADVISED[nuc] || ADVISED["1H"];
        for (var k in adv) { if (adv.hasOwnProperty(k)) { try { p.setParameter(k, adv[k]); } catch (e1) { } } }
        // 3. full-auto Whittaker baseline (applied in the same pass so it follows the phase)
        p.setParameter("BC.Apply", true);
        p.setParameter("BC.algorithm", "Whittaker");
        p.setParameter("BC.Filter", 0);
        p.setParameter("BC.Smooth", 0);
        // 4. reference by solvent
        p.setParameter("ref.ReferenceBySolvent", true);
        spec.process(p);
        steps.push("advised processing (" + nuc + "), Whittaker auto baseline, reference by solvent");
        // 2. automatic phase correction on the processed spectrum, then re-run baseline + ref
        mainWindow.doAction("nmrAutomaticPhaseCorrection");
        spec = _spectrum(doc);
        p = spec.proc;
        p.setParameter("BC.Apply", true);
        p.setParameter("BC.algorithm", "Whittaker");
        p.setParameter("BC.Filter", 0);
        p.setParameter("BC.Smooth", 0);
        p.setParameter("ref.ReferenceBySolvent", true);
        spec.process(p);
        steps.push("automatic phase correction; baseline and solvent reference re-applied");
        spec = _spectrum(doc);

        // Analysis: GSD peak picking with auto-classification, then multiplets, through processing
        // parameters as Mnova's own scripts do (SpectrumQuality.qs, DBPlugin.qs). The GUI actions
        // (nmrAutoPeakPicking etc.) need an active document window and came back empty when Mnova
        // was started by this script with none; they remain as a fallback.
        spec = _spectrum(doc);
        p = new NMRProcessing(spec.proc);
        p.setParameter("PP.Method", "GSD");
        p.setParameter("PP.AutoClassify", true);
        p.setParameter("PP.Apply", true);
        spec.process(p);
        p.setParameter("Mult.Apply", false);   // Mnova bug #10506 workaround: off, then on
        spec.process(p);
        p.setParameter("Mult.Apply", true);
        spec.process(p);
        spec.update();
        spec = _spectrum(doc);
        steps.push("GSD peak picking, auto-classification and multiplet analysis (scripted)");
        if (spec.multiplets().count === 0) {
            mainWindow.doAction("nmrAutoPeakPicking");
            mainWindow.doAction("nmrGSDAutoEdit");
            mainWindow.doAction("nmrMultipletsAuto");
            spec = _spectrum(doc);
            steps.push("scripted analysis empty; GUI analysis actions used");
        }

        var lim = spec.getScaleLimits();
        var info = {version: CLAUDE_CHEM_PROCESS_VERSION, nucleus: nuc,
                    freq: _p(spec, "Spectrometer Frequency"), header_solvent: headerSolvent,
                    solvent: spec.solvent, title: _p(spec, "Title"), ns: _p(spec, "Number of Scans"),
                    ph0: _num(function () { return spec.proc.getParameter("PC.Ph0"); }),
                    ph1: _num(function () { return spec.proc.getParameter("PC.Ph1"); }),
                    bc: _num(function () { return spec.proc.getParameter("BC.algorithm"); }),
                    ref_shift: _num(function () { return spec.proc.getParameter("ref.Shift"); }),
                    limits: lim, steps: steps, multiplets: [], peaks: [], jacs: null};
        try {
            var ms = spec.multiplets();
            for (var m = 0; m < ms.count; m++) {
                var mu = ms.at(m), js = [];
                try { var jl = new JList(mu.jList(true)); for (var q = 0; q < jl.count; q++) { js.push(jl.at(q)); } } catch (e2) { }
                info.multiplets.push({delta: mu.delta, from: mu.rangeMax, to: mu.rangeMin, category: mu.category,
                                      name: mu.name, j: js, nH: mu.nH, type: _num(function () { return mu.type; }),
                                      integral: _num(mu.integralValue, ms.normValue)});
            }
            info.norm = ms.normValue;
        } catch (e3) { info.multiplets_error = String(e3); }
        try {
            var ps = spec.peaks();
            for (var r = 0; r < ps.count; r++) {
                var pk = ps.at(r), kind = null, typ = null;
                try { kind = pk.kindToString(); } catch (e5) { }
                try { typ = pk.typeToString(); } catch (e6) { }
                info.peaks.push({delta: _num(pk.delta, 1), intensity: _num(pk.intensity, 0), kind: kind, type: typ});
            }
        } catch (e4) { info.peaks_error = String(e4); }
        try {
            var rep = MultipletReporter.getReporterByName("J. Am. Chem. Soc.");
            rep.readSettings(); rep.useHtml = false;
            var r2 = rep.report(spec, false);
            info.jacs = (r2 && r2.text !== undefined) ? r2.text : null;
        } catch (e7) { info.jacs_error = String(e7); }
        // the data axis as Mnova's own CSV exporter computes it (getScaleLimits is the view, not
        // the data): point i is at (hz + scaleWidth - i * scaleWidth / count) / frequency ppm
        var axis = {hz: spec.hz(), sw: spec.scaleWidth(), n: spec.count(), freq: spec.frequency()};
        _wnew(outDir + "/spectrum.json", JSON.stringify({limits: lim, axis: axis, real: spec.real("all")}));
        try { serialization.save(outDir + "/processed.mnova", "mnova"); } catch (e8) { info.save_error = String(e8); }
        _w(log, JSON.stringify(info));
    } catch (e) {
        _w(log, JSON.stringify({error: String(e)}));
    }
    // close it: the saved processed.mnova is the touch-up copy, and no state leaks to the next call
    try { Application.unlockDocument(); } catch (e10) { }
    try { if (doc) { doc.destroy(); } } catch (e9) { }
    _w(log, JSON.stringify({end: true}));
}
