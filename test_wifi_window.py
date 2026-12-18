import json
import os
from pathlib import Path
import subprocess
import sys
import tempfile
import unittest
from unittest.mock import patch

import wifi_window as w


WIN = """SSID 1 : Loft: East
    BSSID 1 : 02:00:00:00:00:01
         Signal : 55%
         Channel : 6
    BSSID 2 : 02:00:00:00:00:02
         Signal : 70%
SSID 2 :
    BSSID 1 : 02:00:00:00:00:03
         Signal : 0%
         Channel : 1
"""


def cli(*args, **kwargs):
    return subprocess.run([sys.executable, str(Path(w.__file__)), *args],
                          capture_output=True, text=True, timeout=20, **kwargs)


class TestSnapshot(unittest.TestCase):
    def test_windows_boundaries(self):
        self.assertEqual(list(w.windows_rows(WIN)), [
            w.Reading("Loft: East", 55, 6), w.Reading("Loft: East", 70, None),
            w.Reading("", 0, 1)])

    def test_empty_windows(self):
        self.assertEqual(list(w.windows_rows("There are 0 networks currently visible.")), [])

    def test_denied(self):
        with self.assertRaises(ValueError):
            list(w.windows_rows("Location permission required"))

    def test_linux_escapes(self):
        self.assertEqual(list(w.linux_rows(r"Café\\A\:B:100:0")),
                         [w.Reading("Café\\A:B", 100, None)])

    def test_bad_signal(self):
        for line in ("a:101:1", "a:-1:1", "broken"):
            with self.assertRaises(ValueError):
                list(w.linux_rows(line))

    def test_display(self):
        self.assertEqual(w.display("\x1b[31m"), r"\x1b[31m")
        self.assertEqual(w.display(""), "<hidden>")

    def test_filter(self):
        result = cli("--demo", "--json", "--ssid", "Studio")
        self.assertEqual(result.returncode, 0)
        self.assertEqual([r["signal"] for r in json.loads(result.stdout)], [86, 67])

    def test_no_match(self):
        self.assertEqual(json.loads(cli("--demo", "--json", "--ssid", "none").stdout), [])

    def test_table(self):
        self.assertIn("Kitchen:Guest", cli("--demo").stdout)

    @patch.dict(os.environ, SystemRoot=r"C:\Windows")
    @patch("platform.system", return_value="Windows")
    @patch("subprocess.run")
    def test_windows_command(self, run, system):
        run.return_value = subprocess.CompletedProcess([], 0, WIN)
        self.assertEqual(len(w.scan()), 3)
        self.assertEqual(run.call_args.args[0][1:], ["wlan", "show", "networks", "mode=bssid"])

    @unittest.skipUnless(sys.platform.startswith("linux"), "Linux command integration")
    def test_linux_command(self):
        with tempfile.TemporaryDirectory() as folder:
            exe = Path(folder, "nmcli")
            exe.write_text('#!/bin/sh\n[ "$*" = "-t -e yes -f SSID,SIGNAL,CHAN device wifi list --rescan no" ] || exit 2\necho "Desk:75:6"\n')
            exe.chmod(0o700)
            env = dict(os.environ, PATH=folder)
            self.assertEqual(json.loads(cli("--json", env=env).stdout)[0]["ssid"], "Desk")
            exe.write_text("#!/bin/sh\nexit 2\n")
            self.assertEqual(cli(env=env).returncode, 1)

    @patch("wifi_window.scan", side_effect=subprocess.TimeoutExpired("nmcli", 15))
    def test_timeout(self, scan):
        with patch("sys.stderr"):
            self.assertEqual(w.main([]), 1)


if __name__ == "__main__":
    unittest.main()
