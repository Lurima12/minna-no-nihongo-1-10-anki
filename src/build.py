#!/usr/bin/env python3
"""Build data/notes.json, CSV exports, and export/minna-1-10.apkg.

Run after src/parse_md.py. Pure Python + genanki (venv). See DESIGN.md.
"""
import csv
import glob
import hashlib
import json
import os
import re
import sys

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
sys.path.insert(0, os.path.join(ROOT, "src"))

from parse_md import to_ruby_html, base_reading, strip_ruby_md  # noqa: E402
from content_en import EN  # noqa: E402
from content_cloze import CLOZE  # noqa: E402
from content_jlpt import JLPT  # noqa: E402

import genanki  # noqa: E402

DATA = os.path.join(ROOT, "data")
EXPORT = os.path.join(ROOT, "export")
CSVDIR = os.path.join(EXPORT, "csv")
ROOT_DECK_NAME = "Minna no Nihongo I (1–10)"
NO_CLOZE_SECTIONS = {(2, 7), (3, 1), (3, 5), (6, 2), (8, 1)}  # CR-1: sections without example sentences

CSS = """
.card { font-family: "Noto Sans JP", "Hiragino Sans", "Yu Gothic", sans-serif; font-size: 22px; text-align: left; color: #1f2430; background: #fbfaf7; line-height: 1.6; padding: 18px 22px; }
ruby rt { font-size: 0.55em; color: #7a6a55; }
.chip { font-size: 13px; letter-spacing: .04em; text-transform: uppercase; color: #8a6d3b; margin-bottom: 10px; }
.term { font-size: 40px; font-weight: 600; line-height: 1.5; }
.meaning { font-size: 26px; font-weight: 600; }
.meaning.big { font-size: 32px; }
.reading { font-size: 20px; color: #2f6f6a; margin-bottom: 4px; }
.en { font-size: 17px; color: #6b7280; font-style: italic; margin-top: 4px; }
.hint { font-weight: 400; font-size: 0.8em; color: #8a6d3b; }
.note { font-size: 16px; color: #4b5563; margin-top: 10px; border-left: 3px solid #d6c7a1; padding-left: 10px; }
hr#answer { border: none; border-top: 1px solid #d9d3c3; margin: 16px 0; }
.pattern { font-size: 26px; font-weight: 600; line-height: 1.5; }
.pattern.small { font-size: 18px; color: #4b5563; font-weight: 500; margin-bottom: 8px; }
.prompt { font-size: 16px; color: #6b7280; margin-top: 10px; }
.rule p { margin: 6px 0; font-size: 19px; }
.tables table { border-collapse: collapse; margin: 10px 0; font-size: 18px; }
.tables td, .tables th { border: 1px solid #cbbf9f; padding: 4px 8px; }
.examples .ex { margin: 10px 0; padding: 8px 10px; background: #f3efe4; border-radius: 6px; }
.examples .jp { font-size: 20px; }
.examples .id { font-size: 16px; color: #4b5563; }
.sentence { font-size: 26px; line-height: 1.9; }
.sentence .line { margin: 2px 0; }
.blank { display: inline-block; min-width: 2.2em; border-bottom: 2px solid #b45309; text-align: center; color: #b45309; }
.ans { font-weight: 700; color: #b45309; border-bottom: 2px solid #b45309; }
.explain { margin-top: 12px; font-size: 17px; color: #374151; background: #f3efe4; padding: 8px 12px; border-radius: 6px; }
.options { margin-top: 14px; font-size: 21px; }
.options .opt { margin: 4px 0; }
.answer { font-size: 22px; font-weight: 700; color: #1f6f43; margin-top: 8px; }
.full { font-size: 20px; margin-top: 6px; }
.nightMode.card, .night_mode .card, .nightMode .card { color: #e8e6e1; background: #1c1e24; }
.nightMode .en, .nightMode .note, .nightMode .id { color: #a7adb8; }
.nightMode .examples .ex, .nightMode .explain { background: #2a2d36; color: #e8e6e8; }
.nightMode .reading { color: #7fd1c8; }
.nightMode .rule p, .nightMode .explain { color: #d5d8de; }
"""


def did(name):
    h = hashlib.sha256(name.encode("utf-8")).digest()
    return int.from_bytes(h[:8], "big") & 0x7FFFFFFFFFFFFFFF


def guid_for(key):
    return genanki.guid_for("minna1-10", key)


# ---------------- models ----------------
VOCAB_FIELDS = ["Term", "Reading", "MeaningID", "MeaningEN", "Note", "Hint", "Kanji", "Lesson", "Section", "SourceRow"]

VOCAB_Q1 = """<div class="chip">{{Lesson}} · {{Section}}</div>
<div class="term">{{Term}}</div>"""
VOCAB_A1 = """{{FrontSide}}
<hr id=answer>
<div class="reading">{{Reading}}</div>
<div class="meaning">{{MeaningID}}{{#Hint}} <span class="hint">({{Hint}})</span>{{/Hint}}</div>
<div class="en">{{MeaningEN}}</div>
{{#Note}}<div class="note">{{Note}}</div>{{/Note}}"""
VOCAB_Q2 = """<div class="chip">{{Lesson}} · {{Section}}</div>
<div class="meaning big">{{MeaningID}}{{#Hint}} <span class="hint">({{Hint}})</span>{{/Hint}}</div>
<div class="en">{{MeaningEN}}</div>"""
VOCAB_A2 = """{{FrontSide}}
<hr id=answer>
<div class="term">{{Term}}</div>
<div class="reading">{{Reading}}</div>
{{#Note}}<div class="note">{{Note}}</div>{{/Note}}"""

MODEL_VOCAB = genanki.Model(did("model:kosakata-dua-arah"), "Minna Kosakata (2 arah)", fields=[{'name': f} for f in VOCAB_FIELDS], templates=[
    {"name": "JP → ID", "qfmt": VOCAB_Q1, "afmt": VOCAB_A1},
    {"name": "ID → JP", "qfmt": VOCAB_Q2, "afmt": VOCAB_A2},
], css=CSS)
MODEL_VOCAB1 = genanki.Model(did("model:kosakata-satu-arah"), "Minna Kosakata (JP → ID)", fields=[{'name': f} for f in VOCAB_FIELDS], templates=[
    {"name": "JP → ID", "qfmt": VOCAB_Q1, "afmt": VOCAB_A1},
], css=CSS)

POLA_FIELDS = ["Lesson", "PolaNo", "Title", "Rule", "Tables", "Examples", "Note"]
MODEL_POLA = genanki.Model(did("model:grammar-pola"), "Minna Grammar — Pola", fields=[{'name': f} for f in POLA_FIELDS], templates=[{
    "name": "Pola",
    "qfmt": """<div class="chip">{{Lesson}} · Pola {{PolaNo}}</div>
<div class="pattern">{{Title}}</div>
<div class="prompt">Jelaskan aturan pola ini dan berikan contohnya.</div>""",
    "afmt": """{{FrontSide}}
<hr id=answer>
<div class="rule">{{Rule}}</div>
{{#Tables}}<div class="tables">{{Tables}}</div>{{/Tables}}
{{#Examples}}<div class="examples">{{Examples}}</div>{{/Examples}}
{{#Note}}<div class="note">{{Note}}</div>{{/Note}}""",
}], css=CSS)

CLOZE_FIELDS = ["Lesson", "PolaNo", "Title", "Front", "Back", "Explanation"]
MODEL_CLOZE = genanki.Model(did("model:grammar-rumpang"), "Minna Grammar — Rumpang", fields=[{'name': f} for f in CLOZE_FIELDS], templates=[{
    "name": "Rumpang",
    "qfmt": """<div class="chip">{{Lesson}} · Pola {{PolaNo}}</div>
<div class="pattern small">{{Title}}</div>
<div class="sentence">{{Front}}</div>""",
    "afmt": """{{FrontSide}}
<hr id=answer>
<div class="sentence">{{Back}}</div>
<div class="explain">{{Explanation}}</div>""",
}], css=CSS)

JLPT_FIELDS = ["Lesson", "Ref", "Question", "Options", "Answer", "AnswerText", "Full", "Explanation"]
MODEL_JLPT = genanki.Model(did("model:jlpt-simulasi"), "Minna JLPT Simulasi", fields=[{'name': f} for f in JLPT_FIELDS], templates=[{
    "name": "Simulasi JLPT",
    "qfmt": """<div class="chip">{{Lesson}} · Simulasi JLPT</div>
<div class="sentence">{{Question}}</div>
<div class="options">{{Options}}</div>""",
    "afmt": """{{FrontSide}}
<hr id=answer>
<div class="answer">Jawaban: {{Answer}} — {{AnswerText}}</div>
<div class="full">{{Full}}</div>
<div class="explain">{{Explanation}}</div>""",
}], css=CSS)

MODELS = {"kosakata": (MODEL_VOCAB, VOCAB_FIELDS), "kosakata1": (MODEL_VOCAB1, VOCAB_FIELDS), "pola": (MODEL_POLA, POLA_FIELDS), "rumpang": (MODEL_CLOZE, CLOZE_FIELDS), "jlpt": (MODEL_JLPT, JLPT_FIELDS)}


def render_lines_html(lines):
    return "".join(f'<div class="line">{to_ruby_html(l)}</div>' for l in lines)


def render_table_html(tbl):
    out = ["<table>"]
    out.append("<tr>" + "".join(f"<th>{to_ruby_html(c)}</th>" for c in tbl["header"]) + "</tr>")
    for r in tbl["rows"]:
        out.append("<tr>" + "".join(f"<td>{to_ruby_html(c)}</td>" for c in r) + "</tr>")
    out.append("</table>")
    return "".join(out)


def render_rule_html(g):
    parts = []
    for b in g["body"]:
        t = b["text"].strip()
        if not t:
            continue
        t = re.sub(r"\*\*(.+?)\*\*", r"<b>\1</b>", t)
        parts.append(f"<p>{to_ruby_html(t)}</p>")
    return "".join(parts)


def example_lines(ex):
    return [ex["jp_md"]] + ex["rest"]


def render_examples_html(g, limit=2):
    out = []
    for ex in g["examples"][:limit]:
        lines = example_lines(ex)
        jp = f'<div class="jp">{to_ruby_html(ex["no"])} {to_ruby_html(ex["jp_md"])}</div>'
        rest = "".join(f'<div class="id">{to_ruby_html(l)}</div>' for l in ex["rest"])
        out.append(f'<div class="ex">{jp}{rest}</div>')
    return "".join(out)


def build_cloze_fields(lesson, g, spec):
    ex = g["examples"][spec["ex"]]
    lines = example_lines(ex)
    blank = spec["blank"]
    # locate the line containing the blank
    hit = None
    for idx, l in enumerate(lines):
        pos = l.find(blank)
        if pos >= 0:
            hit = (idx, pos)
            break
    if hit is None:
        raise ValueError(f"L{lesson} §{g['num']}: blank {blank!r} not found in example {spec['ex']}: {lines}")
    idx, pos = hit
    before_raw, after_raw = lines[idx][:pos], lines[idx][pos + len(blank):]
    blank_span = '<span class="blank">［ ］</span>'
    ans_span = f'<span class="ans">{to_ruby_html(blank)}</span>'

    def line_variant(i, span):
        if i == idx:
            return f'<div class="line">{to_ruby_html(before_raw)}{span}{to_ruby_html(after_raw)}</div>'
        return f'<div class="line">{to_ruby_html(lines[i])}</div>'

    # Front: lines up to and including the blank line (no later lines that might reveal the answer)
    front = "".join(line_variant(i, blank_span) for i in range(0, idx + 1))
    back = "".join(line_variant(i, ans_span) for i in range(len(lines)))
    return front, back


def main():
    os.makedirs(CSVDIR, exist_ok=True)
    lessons = {}
    for path in sorted(glob.glob(os.path.join(DATA, "lessons-*.json"))):
        d = json.load(open(path, encoding="utf-8"))
        lessons[d["lesson"]] = d

    notes = []          # dicts: guid, model key, fields list, tags, deck path, kind, lesson
    problems = []

    for n in range(1, 11):
        d = lessons[n]
        vocab = d["vocab"]
        if len(vocab) != len(EN[n]):
            raise SystemExit(f"EN gloss count mismatch L{n}: {len(vocab)} vs {len(EN[n])}")

        # ---- vocab notes ----
        for v, en in zip(vocab, EN[n]):
            is_ref = v["section"] == "referensi"
            tags = [f"pelajaran-{n:02d}", v["section"], "derived-en"]
            if v["table"] and v["table"] not in ("I-main", "練習 C", "会話"):
                tags.append("referensi")
            if v.get("derived_note"):
                tags.append("derived")
            if v.get("hint"):
                tags.append("hint")
            model_key = "kosakata" if v["direction"] == "both" else "kosakata1"
            fields = [v["term"], v["reading"], v["meaning_id"], en, v["note"], v.get("hint", ""), v["kanji"], f"Pelajaran {n:02d}", v["table"], str(v["src_line"])]
            notes.append({
                "guid": guid_for(f"vocab-{v['id']}"), "model": model_key, "fields": fields, "tags": tags,
                "deck": f"{ROOT_DECK_NAME}::Pelajaran {n:02d}::Kosakata", "kind": "vocab", "lesson": n, "key": f"vocab-{v['id']}",
                "cards": 2 if model_key == "kosakata" else 1, "direction": v["direction"], "src_term": v["src_term"], "src_line": v["src_line"],
            })

        # ---- grammar ----
        cloze_specs = {c["sec"]: c for c in CLOZE.get(n, [])}
        for g in d["grammar"]:
            sec = g["num"]
            # Pola note (1 per section)
            pola_fields = [
                f"Pelajaran {n:02d}", f"Pola {sec}", g["title_html"], render_rule_html(g),
                "".join(render_table_html(t) for t in g["tables"]),
                render_examples_html(g, limit=2),
                "".join(f"<p>{to_ruby_html(x['text'])}</p>" for x in g["notes"]),
            ]
            notes.append({
                "guid": guid_for(f"pola-L{n:02d}-{sec}"), "model": "pola", "fields": pola_fields,
                "tags": [f"pelajaran-{n:02d}", "grammar", "pola"],
                "deck": f"{ROOT_DECK_NAME}::Pelajaran {n:02d}::Grammar", "kind": "pola", "lesson": n, "key": f"pola-L{n:02d}-{sec}", "cards": 1,
            })
            # Rumpang note
            if g["examples"]:
                if sec not in cloze_specs:
                    problems.append(f"L{n} §{sec}: has examples but no cloze spec")
                    continue
                spec = cloze_specs[sec]
                front, back = build_cloze_fields(n, g, spec)
                cloze_fields = [f"Pelajaran {n:02d}", f"Pola {sec}", g["title_html"], front, back, spec["exp"]]
                notes.append({
                    "guid": guid_for(f"rumpang-L{n:02d}-{sec}"), "model": "rumpang", "fields": cloze_fields,
                    "tags": [f"pelajaran-{n:02d}", "grammar", "rumpang"],
                    "deck": f"{ROOT_DECK_NAME}::Pelajaran {n:02d}::Grammar", "kind": "rumpang", "lesson": n, "key": f"rumpang-L{n:02d}-{sec}", "cards": 1,
                })
            elif (n, sec) not in NO_CLOZE_SECTIONS:
                problems.append(f"L{n} §{sec}: no examples and not in NO_CLOZE_SECTIONS")
        # cloze specs pointing to missing sections
        for sec in cloze_specs:
            if not any(g["num"] == sec for g in d["grammar"]):
                problems.append(f"L{n}: cloze spec for missing section {sec}")

        # ---- JLPT simulation ----
        items = JLPT.get(n, [])
        if len(items) != 4:
            problems.append(f"L{n}: JLPT items = {len(items)} (expected 4)")
        for k, it in enumerate(items, 1):
            if len(it["opts"]) != 4 or len(set(it["opts"])) != 4 or not (0 <= it["ans"] < 4):
                problems.append(f"L{n} JLPT {k}: invalid options/answer")
            letters = "ABCD"
            opts_html = "".join(f'<div class="opt">{letters[j]}. {to_ruby_html(o)}</div>' for j, o in enumerate(it["opts"]))
            ans_text = to_ruby_html(it["opts"][it["ans"]])
            full = to_ruby_html(it["q"]).replace("＿＿", f'<span class="ans">{ans_text}</span>')
            fields = [f"Pelajaran {n:02d}", f"Pola {it['ref']}", to_ruby_html(it["q"]), opts_html, letters[it["ans"]], ans_text, full, it["exp"]]
            notes.append({
                "guid": guid_for(f"jlpt-L{n:02d}-{k}"), "model": "jlpt", "fields": fields,
                "tags": [f"pelajaran-{n:02d}", "jlpt", "derived"],
                "deck": f"{ROOT_DECK_NAME}::Pelajaran {n:02d}::Simulasi JLPT", "kind": "jlpt", "lesson": n, "key": f"jlpt-L{n:02d}-{k}", "cards": 1, "ans": it["ans"],
            })

    if problems:
        print("BUILD PROBLEMS:")
        for p in problems:
            print(" -", p)
        raise SystemExit(1)

    # ---------------- write notes.json ----------------
    for nt in notes:
        nt["tags"] = list(dict.fromkeys(nt["tags"]))
    with open(os.path.join(DATA, "notes.json"), "w", encoding="utf-8") as fh:
        json.dump(notes, fh, ensure_ascii=False, indent=1)

    # ---------------- CSV exports ----------------
    csv_manifest = []
    groups = {"kosakata": [], "pola": [], "rumpang": [], "jlpt": []}
    for nt in notes:
        if nt["model"] in ("kosakata", "kosakata1"):
            groups["kosakata"].append(nt)
        else:
            groups[nt["model"]].append(nt)

    def write_csv(path, model_key, rows):
        _, fields_names = MODELS[model_key]
        with open(path, "w", encoding="utf-8", newline="") as fh:
            w = csv.writer(fh)
            w.writerow(fields_names + ["Tags"])
            for r in rows:
                w.writerow(r["fields"] + [" ".join(r["tags"])])
        csv_manifest.append({"file": os.path.relpath(path, EXPORT), "rows": len(rows)})

    for gname, mk in (("kosakata", "kosakata"), ("pola", "pola"), ("rumpang", "rumpang"), ("jlpt", "jlpt")):
        write_csv(os.path.join(CSVDIR, f"{gname}_all.csv"), mk, groups[gname])
        for n in range(1, 11):
            rows = [r for r in groups[gname] if r["lesson"] == n]
            write_csv(os.path.join(CSVDIR, f"{gname}_L{n:02d}.csv"), mk, rows)

    # ---------------- genanki package ----------------
    root_deck = genanki.Deck(did(ROOT_DECK_NAME), ROOT_DECK_NAME, description="Minna no Nihongo I Lessons 1–10 · Kosakata + Bunpou (Indonesian, furigana, derived English gloss, derived JLPT simulation).")
    deck_objs = {ROOT_DECK_NAME: root_deck}
    all_decks = [root_deck]
    for n in range(1, 11):
        pel = f"{ROOT_DECK_NAME}::Pelajaran {n:02d}"
        d_pel = genanki.Deck(did(pel), pel, description=f"Pelajaran {n:02d} — Kosakata, Grammar, Simulasi JLPT.")
        all_decks.append(d_pel)
        deck_objs[pel] = d_pel
        for sub, desc in (("Kosakata", "Kosakata & ungkapan & tabel referensi (dua arah, JP↔ID, + English)."),
                          ("Grammar", "Pola tata bahasa (penjelasan) + isian rumpang dari contoh buku."),
                          ("Simulasi JLPT", "Soal pilihan ganda gaya JLPT N5 (turunan, bukan soal asli).")):
            name = f"{pel}::{sub}"
            d_sub = genanki.Deck(did(name), name, description=desc)
            deck_objs[name] = d_sub
            all_decks.append(d_sub)

    model_objs = {k: v[0] for k, v in MODELS.items()}
    for nt in notes:
        note = genanki.Note(model=model_objs[nt["model"]], fields=nt["fields"], tags=nt["tags"], guid=nt["guid"])
        deck_objs[nt["deck"]].add_note(note)

    apkg_path = os.path.join(EXPORT, "minna-1-10.apkg")
    pkg = genanki.Package(all_decks)
    pkg.write_to_file(apkg_path)

    # ---------------- manifest + coverage ----------------
    counts = {}
    for nt in notes:
        counts[nt["kind"]] = counts.get(nt["kind"], 0) + 1
    cards_total = sum(nt["cards"] for nt in notes)
    manifest = {
        "root_deck": ROOT_DECK_NAME,
        "notes_total": len(notes),
        "cards_total": cards_total,
        "counts_by_kind": counts,
        "models": {k: {"id": did("model:" + k), "name": v[0].name} for k, v in MODELS.items()},
        "deck_ids": {name: d.deck_id for name, d in deck_objs.items()},
        "apkg": os.path.relpath(apkg_path, ROOT),
        "apkg_sha256": hashlib.sha256(open(apkg_path, "rb").read()).hexdigest(),
        "csv": csv_manifest,
        "lessons": {},
    }
    for n in range(1, 11):
        lnotes = [x for x in notes if x["lesson"] == n]
        manifest["lessons"][n] = {
            "vocab": sum(1 for x in lnotes if x["kind"] == "vocab"),
            "vocab_two_way": sum(1 for x in lnotes if x["kind"] == "vocab" and x["cards"] == 2),
            "vocab_one_way": sum(1 for x in lnotes if x["kind"] == "vocab" and x["cards"] == 1),
            "pola": sum(1 for x in lnotes if x["kind"] == "pola"),
            "rumpang": sum(1 for x in lnotes if x["kind"] == "rumpang"),
            "jlpt": sum(1 for x in lnotes if x["kind"] == "jlpt"),
            "cards": sum(x["cards"] for x in lnotes),
            "source_vocab_rows": len(lessons[n]["vocab"]),
            "source_grammar_sections": len(lessons[n]["grammar"]),
        }
    with open(os.path.join(DATA, "manifest.json"), "w", encoding="utf-8") as fh:
        json.dump(manifest, fh, ensure_ascii=False, indent=1)
    with open(os.path.join(DATA, "coverage.json"), "w", encoding="utf-8") as fh:
        json.dump({"lessons": manifest["lessons"], "totals": {"notes": len(notes), "cards": cards_total, "by_kind": counts}}, fh, ensure_ascii=False, indent=1)

    print("BUILD OK")
    print(" notes:", len(notes), "cards:", cards_total, "by kind:", counts)
    for n in range(1, 11):
        L = manifest["lessons"][n]
        print(f" L{n:02d}: vocab {L['vocab']} (2way {L['vocab_two_way']}, 1way {L['vocab_one_way']}), pola {L['pola']}, rumpang {L['rumpang']}, jlpt {L['jlpt']}, cards {L['cards']}")
    print(" apkg:", apkg_path, os.path.getsize(apkg_path), "bytes")


if __name__ == "__main__":
    main()
