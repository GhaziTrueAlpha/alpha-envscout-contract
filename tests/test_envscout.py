from pathlib import Path
from envscout.langs import js_lang, python_lang, shell_lang
from envscout.lints import lint_result
from envscout.models import EnvRef, ScanResult
from envscout.scanner import scan_path


def test_python_refs():
    refs = python_lang.parse("app.py", "import os\ndb = os.environ['DATABASE_URL']\nport = os.getenv('PORT', '5432')\n")
    assert [r.name for r in refs] == ["PORT", "DATABASE_URL"] or [r.name for r in refs] == ["DATABASE_URL", "PORT"]
    by_name = {r.name: r for r in refs}
    assert by_name["DATABASE_URL"].default is None
    assert by_name["PORT"].default == "5432"


def test_js_refs():
    refs = js_lang.parse("app.js", "const key = process.env.API_KEY;\nconst mode = process.env['NODE_ENV'] || 'dev';\n")
    assert [r.name for r in refs] == ["API_KEY", "NODE_ENV"]
    assert refs[1].default == "dev"


def test_shell_and_lint():
    refs = shell_lang.parse("run.sh", "curl -H \"$API_TOKEN\" $BASE_URL\n")
    names = {r.name for r in refs}
    assert "API_TOKEN" in names and "BASE_URL" in names
    result = ScanResult([EnvRef("API_TOKEN", "a.py", 1, False, "dev-token")])
    assert any("secret-like" in w for w in lint_result(result))


def test_sample_scan():
    root = Path(__file__).resolve().parent.parent / "samples" / "mini"
    names = set(scan_path(str(root)).by_name())
    assert {"DATABASE_URL", "API_KEY", "NODE_ENV"} <= names


if __name__ == "__main__":
    test_python_refs(); test_js_refs(); test_shell_and_lint(); test_sample_scan(); print("ok")
