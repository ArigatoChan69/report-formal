"""Isolated Writer and Calc export via the system Python UNO bridge."""

import uno, time, subprocess, tempfile, sys, pathlib, os, json
from com.sun.star.beans import PropertyValue


def prop(**kw):
    return tuple(PropertyValue(k, 0, v, 0) for k, v in kw.items())


def url(p):
    return pathlib.Path(p).resolve().as_uri()


def load(p):
    return desk.loadComponentFromURL(
        url(p), "_blank", 0, prop(Hidden=True, MacroExecutionMode=4)
    )


def export(d, p, fmt):
    opts = prop(FilterName=fmt, Overwrite=True)
    if fmt == "writer_pdf_Export":
        data = uno.Any(
            "[]com.sun.star.beans.PropertyValue",
            prop(
                ReduceImageResolution=False,
                UseLosslessCompression=True,
                ExportBookmarks=True,
            ),
        )
        opts += prop(FilterData=data)
    d.storeToURL(url("output/" + p), opts)


def calc():
    n = "AI_Benchmark_Database."
    d = load("data/stage.xlsx")
    d.calculateAll()
    export(d, n + "ods", "calc8")
    export(d, n + "xlsx", "Calc Office Open XML")
    d.close(True)
    for ext in ["ods", "xlsx"]:
        d = load("output/" + n + ext)
        d.calculateAll()
        s = d.Sheets
        assert s.Count == 18
        c = s[10]
        val = lambda x: c.getCellRangeByName(x).Value
        print(
            ext,
            val("B11"),
            val("B13"),
            s[17].getCellRangeByName("D2:D7").DataArray,
            c.getCellRangeByName("B2").Validation.Type,
            flush=True,
        )
        assert val("B11") == 160 and abs(val("B13") - 669.12) < 1e-6
        assert all(x[0] == "PASS" for x in s[17].getCellRangeByName("D2:D7").DataArray)
        for sheet in s:
            errors = sheet.queryFormulaCells(4)
            assert not errors.Count, (sheet.Name, errors.getRangeAddressesAsString())
        c.getCellRangeByName("B5").Value = 5000000
        d.calculateAll()
        assert val("B11") == 122
        c.getCellRangeByName("B2").String = "gpt-6-luna long"
        d.calculateAll()
        assert abs(val("B11") - 2.6) < 0.00001
        d.close(True)


def writer():
    d = load("data/stage.docx")
    n = "AI_Research_Report."
    d.DocumentProperties.Title = "The Evolution of Artificial Intelligence"
    d.DocumentProperties.Author = "Muhamad Marzuki"
    styles = d.StyleFamilies["PageStyles"]

    def style(name, roman=False, heading="First Edition"):
        st = d.createInstance("com.sun.star.style.PageStyle")
        styles.insertByName(name, st)
        st.Width = 21000
        st.Height = 29700
        st.LeftMargin = 2400
        st.RightMargin = 2000
        st.TopMargin = 1450
        st.BottomMargin = 1450
        if name == "Atlas Cover":
            st.TopMargin = 2200
            st.BottomMargin = 2200
            return
        st.NumberingType = 3 if roman else 4
        st.HeaderIsOn = True
        st.FooterIsOn = True
        st.HeaderBodyDistance = 580
        st.FooterBodyDistance = 530
        for header, t in [(True, st.HeaderText), (False, st.FooterText)]:
            c = t.createTextCursor()
            c.CharFontName = "Inter"
            c.CharHeight = 8.5
            c.CharColor = 0x526071
            tab = uno.createUnoStruct("com.sun.star.style.TabStop")
            tab.Position = 16500
            tab.Alignment = uno.Enum("com.sun.star.style.TabAlign", "RIGHT")
            c.ParaTabStops = (tab,)
            t.insertString(
                c,
                (
                    "The Evolution of Artificial Intelligence"
                    if header
                    else "Independent Research Report   |   2026"
                )
                + "\t",
                False,
            )
            if header:
                t.insertString(c, heading, False)
            else:
                field = d.createInstance("com.sun.star.text.textfield.PageNumber")
                field.NumberingType = 7
                field.SubType = uno.Enum("com.sun.star.text.PageNumberType", "CURRENT")
                t.insertTextContent(c, field, False)

    for name in ["Cover", "Front"]:
        style("Atlas " + name, name == "Front")
    chapters = [
        s[1:]
        for s in pathlib.Path("content/study.txt").read_text().splitlines()
        if s.startswith("#")
    ]
    labels = {f"{i:02}": s for i, s in enumerate(chapters, 1)}
    labels.update(
        dict(
            A="Benchmark observations",
            B="Model specification register",
            C="Methods and reproducibility",
            D="References and source register",
        )
    )
    for k, v in labels.items():
        style("Atlas " + k, False, v)
    paras = d.Text.createEnumeration()
    targets = []
    while paras.hasMoreElements():
        p = paras.nextElement()
        if not hasattr(p, "String"):
            continue
        if p.String.startswith(
            ("ATLAS    /", "PUBLICATION    /", "INDEXMARK")
            + tuple(k + "    /" for k in labels)
        ):
            targets.append(p)
    for p in targets:
        t = p.String
        print(t[:35], flush=True)
        if t == "INDEXMARK":
            c = d.Text.createTextCursorByRange(p.Start)
            p.String = ""
            idx = d.createInstance("com.sun.star.text.ContentIndex")
            idx.Title = ""
            idx.Level = 1
            idx.CreateFromOutline = True
            idx.IsProtected = False
            d.Text.insertTextContent(c, idx, False)
        else:
            kind = {"ATLAS": "Cover", "PUBLICATION": "Front"}.get(
                t.split()[0], t.split()[0]
            )
            p.PageDescName = "Atlas " + kind
            if kind in ["Front", "01"]:
                p.PageNumberOffset = 1
    for _ in range(2):
        d.TextFields.refresh()
        d.calculateAll() if hasattr(d, "calculateAll") else d.refresh()
        for i in range(d.DocumentIndexes.Count):
            d.DocumentIndexes[i].update()
        print("Writer", d.CurrentController.PageCount, flush=True)
    export(d, n + "odt", "writer8")
    export(d, n + "docx", "Office Open XML Text")
    export(d, n + "pdf", "writer_pdf_Export")
    d.close(True)
    for e in ["odt", "docx"]:
        d = load("output/" + n + e)
        print(
            e,
            d.CurrentController.PageCount,
            d.TextTables.Count,
            d.GraphicObjects.Count,
            d.DocumentIndexes.Count,
        )
        d.close(True)


with tempfile.TemporaryDirectory() as tmp:
    pipe = "pipe,name=atlas" + str(os.getpid()) + ";urp;"
    proc = subprocess.Popen(
        [
            "soffice",
            "-env:UserInstallation=" + url(tmp),
            "--headless",
            "--norestore",
            "--nofirststartwizard",
            "--accept=" + pipe + "StarOffice.ComponentContext",
        ]
    )
    try:
        local = uno.getComponentContext()
        resolver = local.ServiceManager.createInstanceWithContext(
            "com.sun.star.bridge.UnoUrlResolver", local
        )
        for _ in range(80):
            try:
                ctx = resolver.resolve("uno:" + pipe + "StarOffice.ComponentContext")
                break
            except Exception:
                time.sleep(0.25)
        desk = ctx.ServiceManager.createInstanceWithContext(
            "com.sun.star.frame.Desktop", ctx
        )
        if "writer" not in sys.argv:
            calc()
        if "calc" not in sys.argv:
            writer()
    finally:
        if "desk" in globals():
            desk.terminate()
        try:
            proc.wait(timeout=8)
        except subprocess.TimeoutExpired:
            proc.kill()
