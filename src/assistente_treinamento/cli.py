"""CLI: demo | automate <file> | grafico [path] | serve | --version [--lang en|pt|es]."""
import json
import sys
from .core import analyze, DEMO
from .grafico import svg
from .server import serve

TITLES = {"en": "Internal Training Assistant", "pt": "Assistente de Treinamento Interno", "es": "Asistente de Capacitación Interna"}

def print_result(r, lang="en"):
    print(f"ARA 1278 — {TITLES.get(lang, TITLES['en'])} (reference date 2026-12-17)")
    s = r["summary"]
    print(f"learners={s['m1']} certificates={s['m2']} reminders={s['m3']} enrollments={s['m4']}")
    for it in r["items"]:
        print(f"- [{it['status']}] {it['name']} — {it['detail']} (score {it['score']:.1f})")

def main(argv=None):
    args = list(sys.argv[1:] if argv is None else argv)
    lang, pos, i = "en", [], 0
    while i < len(args):
        if args[i] == "--lang" and i + 1 < len(args):
            lang = args[i + 1]; i += 2
        else:
            pos.append(args[i]); i += 1
    cmd = pos[0] if pos else "demo"
    try:
        if cmd in ("--version", "version"):
            print("ara1278 1.0.0")
        elif cmd == "demo":
            print_result(analyze(DEMO), lang)
        elif cmd == "automate":
            if len(pos) < 2:
                print("usage: ara1278 automate <file.json>", file=sys.stderr); return 2
            with open(pos[1], encoding="utf-8") as fh:
                print_result(analyze(json.load(fh)["learners"]), lang)
        elif cmd == "grafico":
            chart = svg(analyze(DEMO)["items"])
            if len(pos) > 1:
                with open(pos[1], "w", encoding="utf-8") as fh:
                    fh.write(chart)
            else:
                sys.stdout.write(chart)
        elif cmd == "serve":
            serve()
        else:
            print("usage: ara1278 [demo|automate <file>|grafico [path]|serve|--version] [--lang en|pt|es]", file=sys.stderr)
            return 2
    except (ValueError, KeyError, OSError) as exc:
        print(f"error: {exc}", file=sys.stderr); return 1
    return 0
