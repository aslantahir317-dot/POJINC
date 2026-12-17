import unittest

from pojinc.tools import calculate, create_pending, approve, reject
from pojinc.documents import decode_upload
from pojinc.capabilities import feature_catalog
import base64
import tempfile
from pathlib import Path


class PojincFeatureTests(unittest.TestCase):
    def test_calculator_allows_basic_math(self):
        self.assertEqual(calculate("12 * (4 + 3)"), 84)

    def test_calculator_rejects_code(self):
        with self.assertRaises(ValueError):
            calculate("__import__('os').system('echo unsafe')")

    def test_text_document_decode(self):
        raw = base64.b64encode("Merhaba POJINC".encode()).decode()
        result = decode_upload("note.txt", "text/plain", raw)
        self.assertEqual(result["text"], "Merhaba POJINC")
        self.assertEqual(result["kind"], "text")

    def test_document_rejects_unsupported_mime(self):
        raw = base64.b64encode(b"data").decode()
        with self.assertRaises(ValueError):
            decode_upload("blob.exe", "application/octet-stream", raw)

    def test_feature_catalog_has_explicit_states(self):
        catalog = feature_catalog()
        self.assertGreater(catalog["implemented"], 0)
        self.assertGreater(catalog["partial"], 0)
        self.assertGreater(catalog["planned"], 0)
        self.assertEqual(catalog["implemented"] + catalog["partial"] + catalog["planned"],
                         len(catalog["features"]))


if __name__ == "__main__":
    unittest.main()
