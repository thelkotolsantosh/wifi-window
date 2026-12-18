"""Display a local Wi-Fi snapshot from Windows or NetworkManager."""
import argparse
import json
import os
import platform
import re
import subprocess
import sys
from dataclasses import asdict, dataclass


@dataclass(frozen=True)
class Reading:
    ssid: str
    signal: int
    channel: int | None


DEMO = r"""Studio:86:36
Kitchen\:Guest:42:6
Studio:67:11
:24:1"""


def reading(name, signal, channel):
    if not re.fullmatch(r"[0-9]{1,3}", signal) or int(signal) > 100:
        raise ValueError("Invalid signal percentage")
    ch = int(channel) if re.fullmatch(r"[0-9]{1,3}", channel) else None
    return Reading(name, int(signal), ch or None)


def linux_rows(raw):
    for line in raw.split("\n"):
        if line:
            name, signal, channel = line.rsplit(":", 2)
            yield reading(re.sub(r"\\([:\\])", r"\1", name), signal, channel)


def windows_reading(name, values):
    signal = values.get("Signal", "").removesuffix("%").strip()
    return reading(name, signal, values.get("Channel", ""))


def windows_rows(raw):
    name = None
    values = None
    for line in raw.splitlines():
        key, sep, value = line.strip().partition(":")
        if not sep:
            continue
        key, value = key.strip(), value.strip()
        if re.fullmatch(r"B?SSID\s+\d+", key):
            if values is not None:
                yield windows_reading(name, values)
            if key.startswith("SSID"):
                name, values = value, None
            elif name is not None:
                values = {}
        elif values is not None and key in ("Signal", "Channel"):
            values[key] = value
    if values is not None:
        yield windows_reading(name, values)
    if name is not None and values is None:
        raise ValueError("Missing radio details in netsh output")
    if name is None and not re.search(r"\b0 networks? currently visible", raw):
        raise ValueError("Expected English netsh output. Check Wi-Fi and location access.")


def scan():
    system = platform.system()
    if system == "Linux":
        command = ["nmcli", "-t", "-e", "yes", "-f", "SSID,SIGNAL,CHAN",
                   "device", "wifi", "list", "--rescan", "no"]
        parse = linux_rows
        encoding = "utf-8"
    elif system == "Windows":
        command = [os.path.join(os.environ["SystemRoot"], "System32", "netsh.exe"),
                   "wlan", "show", "networks", "mode=bssid"]
        parse = windows_rows
        encoding = "oem"
    else:
        raise ValueError("Live mode requires Windows or Linux. Try --demo.")
    result = subprocess.run(command, capture_output=True, timeout=15,
                            encoding=encoding, errors="replace")
    if result.returncode:
        raise ValueError(f"{command[0]} failed. Check adapter status and permissions.")
    return list(parse(result.stdout))


def display(name):
    return "".join(c if c.isprintable() else ascii(c)[1:-1] for c in name) or "<hidden>"


def main(argv=None):
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--demo", action="store_true", help="use synthetic data offline")
    parser.add_argument("--json", action="store_true", help="print a JSON array")
    parser.add_argument("--ssid", help="match a network name exactly")
    args = parser.parse_args(argv)
    try:
        rows = list(linux_rows(DEMO)) if args.demo else scan()
    except (ValueError, OSError, subprocess.TimeoutExpired) as exc:
        print(f"Wi-Fi snapshot failed. {exc}", file=sys.stderr)
        return 1
    rows = sorted((r for r in rows if args.ssid is None or r.ssid == args.ssid),
                  key=lambda r: -r.signal)
    if args.json:
        print(json.dumps([asdict(r) for r in rows], indent=2))
    elif rows:
        print("SIGNAL  CHANNEL  SSID")
        for r in rows:
            print(f"{r.signal:>5}%  {r.channel or '?':>7}  {display(r.ssid)}")
    else:
        print("No matching networks reported.")
    return 0


if __name__ == "__main__":
    sys.exit(main())
