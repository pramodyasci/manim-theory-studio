import ast, json, unittest
from pathlib import Path

class CatalogTests(unittest.TestCase):
    def test_catalog_classes_exist(self):
        root=Path(__file__).resolve().parents[1]
        entries=json.loads((root/"catalog.json").read_text())["scenes"]
        self.assertEqual(len({e["id"] for e in entries}),len(entries))
        for entry in entries:
            module=ast.parse((root/entry["path"]).read_text())
            self.assertIn(entry["scene"],{node.name for node in module.body if isinstance(node,ast.ClassDef)})
