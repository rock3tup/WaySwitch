from tools.fork_sync_classify import Change, classify, format_markdown


def ch(path, status="M", old_path=None):
    return Change(status=status, path=path, old_path=old_path)


def test_docs_tests_locale_and_root_markdown_are_safe():
    changes = [ch("README.md"), ch("CHANGELOG.md"), ch("docs/guide.md"),
               ch("tests/test_x.py"), ch("wayswitch/locale/ru/LC_MESSAGES/wayswitch.po")]
    result = classify(changes, [])
    assert result.verdict == "safe"
    assert result.reasons == []


def test_code_packaging_workflow_deps_extension_data_need_review():
    paths = [
        "wayswitch/controller.py", "packaging/get.sh", ".github/workflows/ci.yml",
        "pyproject.toml", "extension/wayswitch@wetoshkin.github.io/extension.js",
        "wayswitch/data/ru_words.gz", "tools/build_deb.sh",
    ]
    for path in paths:
        result = classify([ch(path)], [])
        assert result.verdict == "review", path
        assert result.reasons, path


def test_rename_from_safe_to_code_needs_review():
    result = classify([ch("wayswitch/evil.py", "R100", old_path="docs/a.md")], [])
    assert result.verdict == "review"
    assert any("wayswitch/evil.py" in r for r in result.reasons)


def test_risk_findings_are_reported_even_for_safe_paths():
    result = classify([ch("docs/guide.md")],
                      [("docs/guide.md", "see https://evil.example/path")])
    assert result.verdict == "safe"
    assert any(f["kind"] == "risk" and "url" in f["reason"] for f in result.findings)


def test_risk_scanner_flags_network_process_eval_input():
    lines = [
        ("wayswitch/a.py", "import subprocess"),
        ("wayswitch/a.py", "x = eval('1+1')"),
        ("wayswitch/a.py", "open('/dev/input/event0')"),
        ("wayswitch/a.py", "import requests"),
        ("wayswitch/a.py", "os.chmod(path, 0o755)"),
    ]
    result = classify([ch("wayswitch/a.py")], lines)
    assert result.verdict == "review"
    reasons = {f["reason"] for f in result.findings}
    assert {"process", "dynamic_code", "input_access", "network", "privilege"} <= reasons


def test_markdown_contains_verdict_and_findings():
    result = classify([ch("wayswitch/a.py")],
                      [("wayswitch/a.py", "subprocess.run(['x'])")])
    text = format_markdown(result)
    assert "review" in text
    assert "wayswitch/a.py" in text
    assert "process" in text
