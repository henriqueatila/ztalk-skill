"""Testes do validador. Rodar: python3 -m unittest discover -s scripts/tests"""
import json
import shutil
import sys
import tempfile
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
sys.path.insert(0, str(ROOT / "scripts"))

from validate import validate  # noqa: E402


class ValidateTest(unittest.TestCase):
    def setUp(self):
        self.tmp = Path(tempfile.mkdtemp())
        for item in ["skills", ".claude-plugin", ".codex-plugin", "evals"]:
            shutil.copytree(ROOT / item, self.tmp / item)

    def tearDown(self):
        shutil.rmtree(self.tmp)

    def test_repo_is_valid(self):
        self.assertEqual(validate(self.tmp), [])

    def test_version_mismatch_is_reported(self):
        path = self.tmp / ".codex-plugin" / "plugin.json"
        data = json.loads(path.read_text(encoding="utf-8"))
        data["version"] = "9.9.9"
        path.write_text(json.dumps(data), encoding="utf-8")
        self.assertTrue(any("versões divergentes" in e for e in validate(self.tmp)))

    def test_broken_reference_is_reported(self):
        (self.tmp / "skills" / "ztalk" / "references" / "receitas.md").unlink()
        self.assertTrue(any("referência quebrada" in e for e in validate(self.tmp)))

    def test_long_description_is_reported(self):
        skill = self.tmp / "skills" / "ztalk" / "SKILL.md"
        text = skill.read_text(encoding="utf-8")
        text = text.replace("description: ", "description: " + "x" * 1100 + " ", 1)
        skill.write_text(text, encoding="utf-8")
        self.assertTrue(any("caracteres" in e for e in validate(self.tmp)))

    def test_private_data_is_reported(self):
        note = self.tmp / "skills" / "ztalk" / "references" / "receitas.md"
        note.write_text(note.read_text(encoding="utf-8") + "\ncontato: fulano@empresa.com.br 5511987654321\n", encoding="utf-8")
        errors = validate(self.tmp)
        self.assertTrue(any("e-mail" in e for e in errors))
        self.assertTrue(any("telefone" in e for e in errors))


if __name__ == "__main__":
    unittest.main()
