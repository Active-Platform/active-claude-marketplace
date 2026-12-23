"""Convert a downloaded Excel, PDF or Word file to text for the evidence pack.

Usage: python to-text.py <file> <out-dir>
Prints the path of each file it writes. Stops with an error if the file has no text.
Prints messages on stderr with one of three prefixes:
  NOT-GATHERED: key figures are missing, for example formula cells with no saved value.
  MISSING-SHEETS: <file>: <name>, <name>  formulas reach these sheets, which are not in the file.
  NOTE: a part of the file has no text or a lost reference, for example an image-only page
        or a #REF! cell. The file is still usable.
"""
import re
import sys
from pathlib import Path


def safe_name(name):
    return re.sub(r'[\\/:*?"<>|]', "_", name).strip() or "sheet"


# A text literal, 'Lead A'!B4 (quotes doubled inside), or Lead_A!B4.
TOKEN = re.compile(
    r"""
    "(?P<text>(?:[^"]|"")*)"
    | (?P<book>\[[^\]]*\])?'(?P<quoted>(?:[^']|'')+)'!
    | (?<![\w.'\]#])(?P<plain>[A-Za-z_][\w.]*)!
    """,
    re.VERBOSE,
)
# Text that is only a reference, as in INDIRECT("'Lead A'!A1"). "ERROR!" is a message.
REF_TEXT = re.compile(r"'(?:[^']|'')+'![$\w.:]*|[A-Za-z_][\w.]*![$\w.:]+")


def referenced_sheets(text):
    names = set()
    for match in TOKEN.finditer(text):
        if match["text"] is not None:
            literal = match["text"].replace('""', '"')
            if REF_TEXT.fullmatch(literal):
                names |= referenced_sheets(literal)
        elif match["plain"]:
            names.add(match["plain"])
        elif not match["book"] and "[" not in match["quoted"]:
            # A [ is another workbook, as in '[1]Lead A'!B4. A sheet name cannot have one.
            names.add(match["quoted"].replace("''", "'"))
    return names


def defined_name_texts(wb):
    try:
        return [dn.attr_text or "" for dn in wb.defined_names.values()]
    except AttributeError:
        # openpyxl before 3.1 keeps defined names in a list.
        return [dn.attr_text or "" for dn in wb.defined_names.definedName]


def xlsx_to_md(src, out_dir):
    from openpyxl import load_workbook

    values = load_workbook(src, data_only=True)
    formulas = load_workbook(src, data_only=False)
    # Excel sheet names are not case-sensitive.
    present = {name.lower() for name in formulas.sheetnames}
    missing = {}
    for text in defined_name_texts(formulas):
        for name in referenced_sheets(text):
            if name.lower() not in present:
                missing.setdefault(name.lower(), name)
    written = []
    for index, ws in enumerate(values.worksheets, 1):
        wf = formulas[ws.title]
        lines = [f"# {src.stem}: {ws.title}", ""]
        not_calculated = 0
        ref_errors = 0
        for row_v, row_f in zip(ws.iter_rows(), wf.iter_rows()):
            cells = []
            for cv, cf in zip(row_v, row_f):
                v = cv.value
                if isinstance(cf.value, str) and cf.value.startswith("="):
                    for name in referenced_sheets(cf.value):
                        if name.lower() not in present:
                            missing.setdefault(name.lower(), name)
                    if "#REF!" in cf.value or v == "#REF!":
                        ref_errors += 1
                # A generated file can have formulas with no saved value.
                if v is None and isinstance(cf.value, str) and cf.value.startswith("="):
                    v = f"{cf.value} [not calculated]"
                    not_calculated += 1
                elif v is not None and cv.number_format and cv.number_format != "General":
                    # The stored value of 7.50% is 0.075; keep the format so the reader can tell.
                    v = f"{v} [format {cv.number_format}]"
                if v is not None and str(v).strip():
                    cells.append(f"{cv.coordinate}: {v}")
            if cells:
                lines.append(" | ".join(cells))
        if not_calculated:
            print(
                f"NOT-GATHERED: {not_calculated} formula cells not calculated in {src.name}: {ws.title}",
                file=sys.stderr,
            )
        if ref_errors:
            print(
                f"NOTE: {ref_errors} cells have #REF! in {src.name}: {ws.title}. The sheet they read is not known.",
                file=sys.stderr,
            )
        # The ordinal keeps sheets apart whose names sanitise to the same text.
        out = out_dir / f"{safe_name(src.stem)} - {index:02d} {safe_name(ws.title)}.md"
        out.write_text("\n".join(lines) + "\n", encoding="utf-8")
        written.append(out)
    if missing:
        print(f"MISSING-SHEETS: {src.name}: {', '.join(sorted(missing.values()))}", file=sys.stderr)
    return written


def pdf_to_txt(src, out_dir):
    import pdfplumber

    with pdfplumber.open(src) as pdf:
        texts = [p.extract_text() or "" for p in pdf.pages]
    if not "".join(texts).strip():
        sys.exit(f"No text layer in {src.name}: it is probably a scanned image.")
    for i, t in enumerate(texts, 1):
        if not t.strip():
            print(f"NOTE: page {i} of {src.name} has no text layer: it is probably an image.", file=sys.stderr)
    out = out_dir / f"{src.name}.txt"
    out.write_text(
        "\n\n".join(f"--- Page {i} ---\n{t}" for i, t in enumerate(texts, 1)),
        encoding="utf-8",
    )
    return [out]


W = "{http://schemas.openxmlformats.org/wordprocessingml/2006/main}"
MC = "{http://schemas.openxmlformats.org/markup-compatibility/2006}"
# Not text to read: the copy of a text box in mc:Fallback, paragraph settings (their w:tab is a
# tab stop), and the old side of a tracked move or deletion.
SKIPPED = {f"{MC}Fallback", f"{W}pPr", f"{W}moveFrom", f"{W}del"}


def _para_text(p):
    """Text of one paragraph, keeping the layout a reader needs to tell figures apart."""
    out = []

    def walk(node):
        for child in node:
            tag = child.tag
            if tag in SKIPPED:
                continue
            if tag == f"{W}t":
                out.append(child.text or "")
            elif tag in (f"{W}tab", f"{W}ptab"):
                # Statements column figures with tabs, so dropping these merges them.
                out.append("\t")
            elif tag in (f"{W}br", f"{W}cr"):
                out.append("\n")
            else:
                # Descends through w:r, w:ins and w:moveTo, so tracked insertions are kept.
                walk(child)

    walk(p)
    return "".join(out)


def _children(container):
    """Direct children, with content controls and custom XML opened out.

    A w:sdt or w:customXml wraps the same p/tbl/tr/tc a reader needs, and templated
    statements put figures inside them, so skipping one drops a figure in silence.
    Only wrappers are opened: a nested table stays behind its own cell.
    """
    for child in container:
        if child.tag == f"{W}sdt":
            content = child.find(f"{W}sdtContent")
            if content is not None:
                yield from _children(content)
        elif child.tag in (f"{W}customXml", f"{W}sdtContent"):
            yield from _children(child)
        else:
            yield child


def _block_lines(container):
    """Paragraphs and tables of a body, header, footer or table cell, in document order."""
    lines = []
    for child in _children(container):
        if child.tag == f"{W}p":
            lines.append(_para_text(child))
        elif child.tag == f"{W}tbl":
            lines.extend(_table_lines(child))
    return lines


def _table_lines(tbl):
    # Direct children, so a nested table's rows and cells are not printed twice as well
    # as in place. The nested table is reached through its cell, by _block_lines.
    lines = []
    for row in _children(tbl):
        if row.tag != f"{W}tr":
            continue
        cells = ["\n".join(_block_lines(tc)) for tc in _children(row) if tc.tag == f"{W}tc"]
        lines.append(" | ".join(cells))
    return lines


def docx_to_txt(src, out_dir):
    import docx

    d = docx.Document(src)
    # A letterhead is often in the first-page header only. A later section can inherit that header,
    # so read it when any section uses one. Word keeps unused ones, and does not show them.
    kinds = [("Header", "header"), ("Footer", "footer")]
    if any(section.different_first_page_header_footer for section in d.sections):
        kinds += [("First-page header", "first_page_header"), ("First-page footer", "first_page_footer")]
    if d.settings.odd_and_even_pages_header_footer:
        kinds += [("Even-page header", "even_page_header"), ("Even-page footer", "even_page_footer")]
    parts = []
    seen = set()
    for n, section in enumerate(d.sections, 1):
        for label, attribute in kinds:
            part = getattr(section, attribute)
            if part.is_linked_to_previous:
                continue
            text = "\n".join(line for line in _block_lines(part._element) if line.strip())
            if text and (label, text) not in seen:
                seen.add((label, text))
                parts.append(f"--- {label}, section {n} ---\n{text}")
    parts.append("--- Body ---")
    parts.extend(_block_lines(d.element.body))
    if list(d.element.body.iter(f"{W}del")):
        print(
            f"NOTE: {src.name} has tracked deletions. The text shows the insertions and leaves out the deletions.",
            file=sys.stderr,
        )
    out = out_dir / f"{src.name}.txt"
    out.write_text("\n".join(parts), encoding="utf-8")
    return [out]


CONVERTERS = {".xlsx": xlsx_to_md, ".xlsm": xlsx_to_md, ".pdf": pdf_to_txt, ".docx": docx_to_txt}


def main():
    src, out_dir = Path(sys.argv[1]), Path(sys.argv[2])
    convert = CONVERTERS.get(src.suffix.lower())
    if convert is None:
        sys.exit(f"Unsupported file type: {src.suffix}")
    out_dir.mkdir(parents=True, exist_ok=True)
    for path in convert(src, out_dir):
        print(path)


if __name__ == "__main__":
    main()
