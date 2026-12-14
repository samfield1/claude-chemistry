// Claude Chemistry: 1H / 13C prediction with MestReNova's NMR predictor.
// Adapted from ~/sidekick/src/sidekick/mnova/sidekick_predict.qs (verified on MestReNova 16).
//   MestReNova.exe claude_chem_predict.qs -sf "claude_chem_predict,<in.mol>,<nucleus>,<out.jsonl>"
// Writes one JSON line with the predicted groups (1-based heavy-atom index in molfile order,
// diastereotopic label, shift), then {"end": true}. The document is locked (hidden) and destroyed.
var CLAUDE_CHEM_PREDICT_VERSION = "mnova-predict-0.2";

function _w(path, msg) {
    var f = new File(path); f.open(File.Append);
    var ts = new TextStream(f); ts.write(msg + "\n"); ts.flush(); f.close();
}

function claude_chem_predict(inPath, nucleus, outPath) {
    var doc;
    nucleus = String(nucleus);
    try {
        var fin = new File(inPath); fin.open(File.ReadOnly);
        var molfile = new TextStream(fin).readAll(); fin.close();
        Application.NMRPredictor.silentMode = true;
        doc = new Document();
        Application.lockDocument(doc);
        if (doc.pageCount() === 0) { doc.newPage(true); }
        Application.molecule.importMolfile(molfile);
        var mols = doc.itemsByName("Molecule");
        if (!mols.length) { throw "molecule could not be imported"; }
        var mol = new Molecule(mols[mols.length - 1]);
        Application.NMRPredictor.predict(mol, nucleus);
        var groups = mol.nmrPrediction(nucleus, true) || [];
        var out = [];
        for (var g = 0; g < groups.length; g++) {
            var atoms = groups[g].atom, shift = groups[g].shift;
            var a = (atoms && atoms.length !== undefined) ? atoms : [atoms];
            for (var k = 0; k < a.length; k++) {
                out.push({index: a[k].index, h: a[k].h || "",
                          shift: (shift && shift.value !== undefined) ? shift.value : shift});
            }
        }
        _w(outPath, JSON.stringify({version: CLAUDE_CHEM_PREDICT_VERSION, nucleus: nucleus,
                                    predictors: Application.NMRPredictor.availablePredictors(),
                                    groups: out}));
        Application.unlockDocument();
    } catch (e) {
        _w(outPath, JSON.stringify({error: String(e)}));
        try { Application.unlockDocument(); } catch (e2) { }
    }
    if (doc) { doc.destroy(); }
    _w(outPath, JSON.stringify({end: true}));
}
