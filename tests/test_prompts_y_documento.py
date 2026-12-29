"""Comprueba la biblioteca de prompts y la estructura del documento técnico.

Autoría: Lázaro López Paz, El Prat de Llobregat, Barcelona, España, con asistencia de IA.
Licencia del código: MIT.
"""

from __future__ import annotations

import importlib.util
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
AUDITOR = ROOT / "src" / "bots" / "repo_auditor.py"


def _auditor():
    spec = importlib.util.spec_from_file_location("repo_auditor_docs", AUDITOR)
    mod = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(mod)
    return mod


def test_documentos_canonicos_completos():
    issues = _auditor().check_canonical_documents(ROOT)
    assert issues == [], issues


def test_documento_tecnico_tiene_tres_propuestas_por_bloque():
    text = (ROOT / "docs" / "documento_tecnico_base.md").read_text(encoding="utf-8")
    for prefix in ("A", "B", "C", "D"):
        for n in (1, 2, 3):
            assert f"### {prefix}{n}." in text


def test_prompts_no_restauran_autoria_antigua():
    text = (ROOT / "docs" / "prompts_maestros.md").read_text(encoding="utf-8")
    assert "alias" in text and "0.1.0" in text
    assert "prompts redactados por Lázaro López Paz" in text
    citation = (ROOT / "CITATION.cff").read_text(encoding="utf-8")
    assert "Lázaro" in citation
    assert "0000-0001-8601-1963" in citation
    assert 'version: "0.9.1"' in citation
    assert "Autor Principal" not in citation
