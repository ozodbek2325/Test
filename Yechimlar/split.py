import importlib.util, re, sys, pathlib
ROOT = pathlib.Path(__file__).resolve().parent.parent

def load(folder):
    spec = importlib.util.spec_from_file_location(folder, ROOT / folder / "questions.py")
    m = importlib.util.module_from_spec(spec); sys.path.insert(0, str(ROOT / folder)); spec.loader.exec_module(m); sys.path.pop(0)
    return m

PREFIX = re.compile(r"^\s*[A-Za-z'’ ]{4,}:\s*")
NOTE = re.compile(r"\s*\((?=[^()]*[a-z]{3,})[^()]*\)")

def lines(sol):
    out = []
    for part in sol.split(";"):
        part = NOTE.sub("", PREFIX.sub("", part.strip()))
        for step in part.split("⇒"):
            step = step.strip().rstrip(",")
            if step:
                out.append(step)
    return out

if __name__ == "__main__":
    for folder in sys.argv[1:]:
        m = load(folder)
        print("=====", folder)
        for n, it in enumerate(m.Q, 1):
            print(n, " | ".join(lines(it["sol"])))
