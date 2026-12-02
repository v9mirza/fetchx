#!/usr/bin/env python3

import importlib.machinery
import importlib.util
import io
import json
import os
import socket
import subprocess
import sys
import tempfile
import unittest
from contextlib import redirect_stdout
from unittest.mock import mock_open, patch

REPO_DIR = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
FETCHX_PATH = os.path.join(REPO_DIR, "fetchx")


def load_fetchx():
    loader = importlib.machinery.SourceFileLoader("fetchx_mod", FETCHX_PATH)
    spec = importlib.util.spec_from_loader("fetchx_mod", loader)
    mod = importlib.util.module_from_spec(spec)
    with patch.object(sys, "argv", ["fetchx"]):
        loader.exec_module(mod)
    return mod


class TestFetchx(unittest.TestCase):
    def setUp(self):
        self.mod = load_fetchx()
        self.mod.OPTS["no_color"] = False
        self.mod._GPU_INFO_CACHE = None
        self.mod._ROUTE_CACHE = None

    def test_parse_args(self):
        opts = self.mod.parse_args(["--full", "--no-logo", "--no-color", "--json"])
        self.assertTrue(opts["full"])
        self.assertTrue(opts["no_logo"])
        self.assertTrue(opts["no_color"])
        self.assertTrue(opts["json"])
        self.assertFalse(opts["compact"])

        help_opts = self.mod.parse_args(["-h"])
        self.assertTrue(help_opts["help"])
        ver_opts = self.mod.parse_args(["-v"])
        self.assertTrue(ver_opts["version"])

    def test_visible_len_and_truncate(self):
        colored = "\033[96mhello\033[0m world"
        self.assertEqual(self.mod.visible_len(colored), 11)
        self.assertEqual(self.mod.truncate_visible(colored, 11), colored)

        truncated = self.mod.truncate_visible(colored, 8)
        self.assertEqual(self.mod.visible_len(truncated), 8)
        self.assertTrue(truncated.endswith("…"))

    def test_usage_bar_and_percent_tone(self):
        self.assertEqual(self.mod.percent_tone(20), "bgreen")
        self.assertEqual(self.mod.percent_tone(70), "byellow")
        self.assertEqual(self.mod.percent_tone(90), "bred")
        self.assertEqual(self.mod.percent_tone(90, invert=True), "bgreen")
        self.assertEqual(self.mod.percent_tone(15, invert=True), "bred")

        self.mod.OPTS["no_color"] = True
        self.assertEqual(self.mod.usage_bar(50, width=8), "####----")
        self.assertEqual(self.mod.usage_bar(100, width=8), "########")
        self.assertEqual(self.mod.usage_bar(0, width=8), "--------")

    def test_clean_gpu_name(self):
        self.assertEqual(
            self.mod._clean_gpu_name("Intel Corporation Kaby Lake-R GT2 [UHD Graphics 620] (rev 07)"),
            "Intel UHD Graphics 620",
        )
        self.assertEqual(
            self.mod._clean_gpu_name("NVIDIA Corporation GA102 [GeForce RTX 3090] (rev a1)"),
            "NVIDIA GeForce RTX 3090",
        )
        self.assertEqual(
            self.mod._clean_gpu_name("Advanced Micro Devices, Inc. [AMD/ATI] Navi 21 [Radeon RX 6800 XT] (rev c1)"),
            "AMD Radeon RX 6800 XT",
        )

    def test_lookup_pci_ids(self):
        sample_pci_ids = (
            "# comment\n"
            "10de  NVIDIA Corporation\n"
            "\t2204  GA102 [GeForce RTX 3090]\n"
            "8086  Intel Corporation\n"
            "\t5917  Kaby Lake-R GT2 [UHD Graphics 620]\n"
            "\t\t17aa 2258  ThinkPad T480\n"
        )
        with tempfile.NamedTemporaryFile("w", delete=False) as tmp:
            tmp.write(sample_pci_ids)
            tmp_path = tmp.name

        try:
            real_open = open

            def open_override(file, *args, **kwargs):
                if file == "/usr/share/hwdata/pci.ids":
                    return real_open(tmp_path, *args, **kwargs)
                raise OSError("not found")

            with patch("builtins.open", side_effect=open_override):
                res = self.mod._lookup_pci_ids({("8086", "5917"), ("10de", "2204")})
                self.assertEqual(res[("8086", "5917")], "Intel Corporation Kaby Lake-R GT2 [UHD Graphics 620]")
                self.assertEqual(res[("10de", "2204")], "NVIDIA Corporation GA102 [GeForce RTX 3090]")
        finally:
            os.unlink(tmp_path)

    def test_proc_net_route_parsing(self):
        gw_hex = f"{int.from_bytes(socket.inet_aton('10.0.0.1'), sys.byteorder):08X}"
        route_data = (
            "Iface\tDestination\tGateway\tFlags\n"
            f"eth0\t00000000\t{gw_hex}\t0003\n"
            "eth0\t0000000A\t00000000\t0001\n"
        )
        with patch("builtins.open", mock_open(read_data=route_data)):
            iface, gw = self.mod._default_route()
        self.assertEqual(iface, "eth0")
        self.assertEqual(gw, "10.0.0.1")

    def test_narrow_terminal_fallback_has_no_card_border(self):
        self.mod.OPTS["no_color"] = True
        info = self.mod.collect_default_rows()
        with patch("shutil.get_terminal_size", return_value=os.terminal_size((48, 24))):
            out = self.mod.render_layout(self.mod.render_logo(), info)
        self.assertNotIn("╭─", out)
        self.assertNotIn("╰─", out)
        self.assertIn("OS", out)

    def test_cli_json_and_compact(self):
        json_out = subprocess.check_output([FETCHX_PATH, "--json"], text=True)
        parsed = json.loads(json_out)
        for key in ("os", "kernel", "host", "cpu", "gpus", "display", "memory", "uptime", "user"):
            self.assertIn(key, parsed)

        compact_out = subprocess.check_output([FETCHX_PATH, "--compact", "--no-color"], text=True).strip()
        self.assertIn("@", compact_out)
        self.assertIn("Kernel", compact_out)


if __name__ == "__main__":
    unittest.main()
