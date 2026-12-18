"""Tests for pseudonymize.py and quote_check.py. Run with: python -m pytest skills/research-synthesis/scripts/tests"""
import csv
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[1]))
import pseudonymize as ps  # noqa: E402
import quote_check as qc  # noqa: E402

FIXTURES = Path(__file__).resolve().parents[4] / "fixtures" / "reference-company" / "research" / "interviews"

TRANSCRIPT = """# Interview
Date: 2026-11-16 · Interviewer: Mira Jansen · Participant: Jan de Vries, dispatcher, Van Dam Klimaattechniek (HVAC) · Contact: jan@vandam.example

**Mira:** Hi Jan.
**Jan:** Hi. Call me on +31 6 1234 5678 or 020-123 4567. Bram from Van Dam fixed it on 2026-11-15, Mr de Vries said.
"""


def test_header_parsing_and_ids(tmp_path):
    (tmp_path / "a.md").write_text(TRANSCRIPT)
    (tmp_path / "P07-b.md").write_text("Participant: Ingrid Hermans, service manager, Noordzee Liftservice (lifts)\n")
    people = ps.participants_from_headers(ps.collect_files([str(tmp_path)]))
    assert [(p["id"], p["name"], p["company"]) for p in people] == [
        ("P07", "Ingrid Hermans", "Noordzee Liftservice"), ("P02", "Jan de Vries", "Van Dam Klimaattechniek")]


def test_replacements():
    people = [{"file": "a.md", "name": "Jan de Vries", "company": "Van Dam Klimaattechniek", "id": "P01"}]
    text, counts = ps.pseudonymize(TRANSCRIPT, people, extra_names=["Bram"])
    assert "Jan" not in text.replace("Jansen", "") and "de Vries" not in text
    assert "Mira Jansen" in text                      # staff kept; "Jan" inside "Jansen" untouched
    assert "**P01:**" in text and "Hi P01." in text
    assert "[P01's company]" in text and "Van Dam" not in text.replace("Van Dam Klimaattechniek", "")
    assert "[email removed]" in text and "@" not in text
    assert text.count("[phone removed]") == 2
    assert "2026-11-15" in text and "2026-11-16" in text   # dates are not phone numbers
    assert "[name removed]" in text
    assert counts["emails"] == 1 and counts["phones"] == 2 and counts["extra_names"] == 1


def test_keep_companies():
    people = [{"file": "a.md", "name": "Jan de Vries", "company": "Van Dam Klimaattechniek", "id": "P01"}]
    text, _ = ps.pseudonymize(TRANSCRIPT, people, keep_companies=True)
    assert "Van Dam Klimaattechniek" in text


def test_cli_on_reference_interviews(tmp_path, capsys):
    out, mapping = tmp_path / "out", tmp_path / "private" / "mapping.csv"
    assert ps.main([str(FIXTURES), "--out", str(out), "--mapping", str(mapping), "--extra-names", "Bram,Sanne"]) == 0
    files = sorted(p.name for p in out.iterdir())
    assert files == [f"P0{i}-interview.md" for i in range(1, 7)]
    rows = list(csv.DictReader(open(mapping)))
    assert [r["name"] for r in rows][:2] == ["Jan de Vries", "Ingrid Hermans"]
    for path in out.iterdir():
        text = path.read_text()
        assert "@" not in text
        for row in rows:
            assert row["name"] not in text and row["company"] not in text
    assert "Keep it private" in capsys.readouterr().out


def test_names_file_and_empty_input(tmp_path):
    (tmp_path / "x.txt").write_text("Interview with Sam Smith of Acme. Sam said hello.")
    names = tmp_path / "names.csv"
    names.write_text("file,name,company,id\nx.txt,Sam Smith,Acme,P09\n")
    out = tmp_path / "out"
    assert ps.main([str(tmp_path / "x.txt"), "--out", str(out), "--mapping", str(tmp_path / "m.csv"),
                    "--names-file", str(names)]) == 0
    assert (out / "P09-interview.txt").read_text() == "Interview with P09 of [P09's company]. P09 said hello."
    empty = tmp_path / "empty"
    empty.mkdir()
    assert ps.main([str(empty), "--out", str(out), "--mapping", str(tmp_path / "m2.csv")]) == 1


def test_quote_check(tmp_path, capsys):
    src = tmp_path / "src"
    src.mkdir()
    (src / "p1.md").write_text("**P01:** Honestly, half the time we don't know what part it needs\nuntil someone's looked at it.")
    doc = tmp_path / "synthesis.md"
    doc.write_text('One said “half the time we don’t know what part it needs … someone\'s looked at it.” '
                   'Another said "Parts are never a problem for us". Short "yes please" is ignored.')
    assert qc.main([str(doc), "--sources", str(src)]) == 0
    out = capsys.readouterr().out
    assert "2 quote(s) checked" in out
    assert "FOUND in p1.md" in out and 'NOT FOUND: "Parts are never a problem for us"' in out
    assert qc.main([str(doc), "--sources", str(src), "--strict"]) == 1
    assert qc.main([str(doc), "--sources", str(tmp_path / "nothing")]) == 2


def test_quote_order_matters():
    sources = {"s": qc.normalize("first part here and then the second part follows")}
    assert qc.locate("first part here ... second part follows", sources) == "s"
    assert qc.locate("second part follows ... first part here", sources) is None
