import contextlib
import io
import json
import tempfile
import unittest
from pathlib import Path

import patch_inspector as pi

PD = """#N canvas 0 0 450 300 12;
#X obj 30 30 osc~ 440;
#X obj 30 60 *~ 0.1;
#X obj 30 90 dac~;
#X msg 120 30 44100;
#X text 200 30 a comment \\; with escaped semicolon;
#X obj 30 120 cycle 220;
#X obj 30 150 myabs;
#N canvas 0 0 300 200 sub 0;
#X obj 10 10 inlet~;
#X restore 200 150 pd sub;
#X connect 0 0 1 0;
#X connect 1 0 2 0;
#X connect 1 0 2 1;
"""

MAXPAT = {"patcher": {"boxes": [
    {"box": {"maxclass": "newobj", "text": "cycle~ 440"}},
    {"box": {"maxclass": "newobj", "text": "*~ 0.2"}},
    {"box": {"maxclass": "ezdac~"}},
    {"box": {"maxclass": "message", "text": "48000"}},
    {"box": {"maxclass": "comment", "text": "hello"}},
    {"box": {"maxclass": "newobj", "text": "p inner", "patcher": {
        "boxes": [{"box": {"maxclass": "newobj", "text": "noise~"}}],
        "lines": []}}}],
    "lines": [{"patchline": {}}, {"patchline": {}}]}}


class PatchInspectorTest(unittest.TestCase):
    def setUp(self):
        self.tmp = tempfile.TemporaryDirectory()
        self.dir = Path(self.tmp.name)

    def tearDown(self):
        self.tmp.cleanup()

    def write(self, name, text):
        p = self.dir / name
        p.write_text(text)
        return p

    def test_pd_counts(self):
        self.write("myabs.pd", "#N canvas 0 0 100 100 12;\n")
        r = pi.inspect(self.write("main.pd", PD))
        self.assertIsNone(r.error)
        self.assertEqual(r.objects, 7)          # osc~ *~ dac~ cycle myabs inlet~ pd
        self.assertEqual(r.signal_objects, 4)
        self.assertEqual(r.connections, 3)
        self.assertEqual(r.subpatches, 1)
        self.assertEqual(r.messages, 1)
        self.assertEqual(r.comments, 1)
        self.assertEqual(r.audio_io, ["dac~"])
        self.assertEqual(r.abstractions, ["myabs"])

    def test_pd_flags_max_object_and_sample_rate(self):
        r = pi.inspect(self.write("main.pd", PD))
        self.assertIn("cycle", r.unresolved)    # Max object name used in Pd
        self.assertTrue(any("44100" in w for w in r.warnings))

    def test_pd_native_and_external_names(self):
        names = ["cnv", "hdl", "vdl", "b", "tabread4", "stripnote", "comport", "sendOSC"]
        text = "#N canvas 0 0 100 100 12;\n" + "".join(f"#X obj 10 10 {n};\n" for n in names)
        text += "#N canvas 0 0 100 100 (subpatch) 0;\n#X restore 10 40 graph;\n"
        r = pi.inspect(self.write("names.pd", text))
        self.assertEqual(r.unresolved, ["comport", "sendOSC"])

    def test_maxpat_nested(self):
        r = pi.inspect(self.write("a.maxpat", json.dumps(MAXPAT)))
        self.assertIsNone(r.error)
        self.assertEqual(r.subpatches, 1)
        self.assertEqual(r.connections, 2)
        self.assertEqual(r.signal_objects, 4)   # cycle~ *~ ezdac~ noise~
        self.assertEqual(r.audio_io, ["ezdac~"])
        self.assertTrue(any("48000" in w for w in r.warnings))

    def test_binary_legacy_max(self):
        raw = b"\x02\x00\x00\x00pmax\x00qv2\x00newex\x00cycle~\x00ezdac~\x00"
        p = self.dir / "old.pat"
        p.write_bytes(raw)
        r = pi.inspect(p)
        self.assertEqual(r.format, "pat-binary")
        self.assertEqual(r.audio_io, ["ezdac~"])

    def test_bad_file_is_reported_not_raised(self):
        r = pi.inspect(self.write("broken.maxpat", "{not json"))
        self.assertIsNotNone(r.error)
        with contextlib.redirect_stdout(io.StringIO()):
            self.assertEqual(pi.main([str(self.dir), "--strict"]), 1)

    def test_markdown_table(self):
        r = pi.inspect(self.write("main.pd", PD))
        md = pi.to_markdown([r], self.dir)
        self.assertIn("| `main.pd` | pd | 7 |", md)


if __name__ == "__main__":
    unittest.main()
