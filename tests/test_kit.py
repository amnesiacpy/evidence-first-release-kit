import json, tempfile, unittest
from pathlib import Path
from evidence_release_kit.redaction import scan_text
from evidence_release_kit.evidence import validate_jsonl
class KitTests(unittest.TestCase):
    def test_detects_profile_and_token_without_returning_value(self):
        with tempfile.TemporaryDirectory() as d:
            p=Path(d)/"a.md"; secret_path="C:\\Users\\"+ "realuser" + "\\Desktop"; p.write_text(secret_path+"\n") ; f=scan_text(Path(d)); self.assertEqual(f[0].rule,"profile-path"); self.assertNotIn("realuser",repr(f))
    def test_placeholder_profile_allowed(self):
        with tempfile.TemporaryDirectory() as d:
            (Path(d)/"a.md").write_text("C:\\Users\\<USER>\\Desktop\n"); self.assertEqual(scan_text(Path(d)),[])
    def test_private_literal_detected(self):
        with tempfile.TemporaryDirectory() as d:
            (Path(d)/"a.md").write_text("pseudonym xyz\n"); self.assertEqual(scan_text(Path(d),["XYZ"])[0].rule,"private-literal-1")
    def test_noreply_email_allowed(self):
        with tempfile.TemporaryDirectory() as d:
            (Path(d)/"a.md").write_text("amnesiacpy@users.noreply.github.com\n"); self.assertEqual(scan_text(Path(d)),[])
    def test_other_email_flagged(self):
        with tempfile.TemporaryDirectory() as d:
            (Path(d)/"a.md").write_text("person" + "@" + "example.org\n"); self.assertEqual(scan_text(Path(d))[0].rule,"non-noreply-email")
    def test_jsonl_valid_and_invalid(self):
        with tempfile.TemporaryDirectory() as d:
            p=Path(d)/"a.jsonl"; row={"schema":"x","timestamp":"2026-01-01T00:00:00Z","runId":"a","outcome":"ok"}; p.write_text(json.dumps(row)+"\n"); self.assertEqual(validate_jsonl(p,"x"),[])
            p.write_text("{not json}\n"); self.assertEqual(validate_jsonl(p,"x")[0].line,1)
    def test_missing_fields_fail(self):
        with tempfile.TemporaryDirectory() as d:
            p=Path(d)/"a.jsonl"; p.write_text('{"schema":"x"}\n'); self.assertGreaterEqual(len(validate_jsonl(p,"x")),3)
if __name__=="__main__": unittest.main()
