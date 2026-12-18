# Wi-Fi Window

Compare Wi-Fi coverage at your desk, in the kitchen or beside the router. This Python command prints the networks your computer reports, strongest first. It keeps separate readings for radios with the same name.

## Try it in a minute

Download and extract the project, then open a terminal in the folder containing wifi_window.py. Use Python 3.10 or newer. On Windows you can substitute `py` for `python`. On Linux try `python3`.

```sh
python wifi_window.py --demo
```

The demo always uses these four fictional readings.

```text
SIGNAL  CHANNEL  SSID
   86%       36  Studio
   67%       11  Studio
   42%        6  Kitchen:Guest
   24%        1  <hidden>
```

## Check your own coverage

```sh
python wifi_window.py
python wifi_window.py --ssid "My Home"
python wifi_window.py --ssid "My Home" --json
```

Run the same command in two rooms. Compare the same name and channel with the laptop facing the same way. Signal percentages come from the operating system and do not measure internet speed.

| Platform | Live data source | What to check |
| --- | --- | --- |
| Windows | `netsh wlan show networks mode=bssid` | English field labels, Wi-Fi enabled and location access if required |
| Linux | `nmcli -t -e yes -f SSID,SIGNAL,CHAN device wifi list --rescan no` | NetworkManager with a managed Wi-Fi adapter. Cached readings may be stale. |
| Other systems | Demo only | Python 3.10 or newer |

There are no third-party Python dependencies. The optional `python -m pip install -r requirements.txt` step installs nothing. System utilities come separately.

## Use the output

```sh
python wifi_window.py --demo --ssid "Kitchen:Guest" --json
```

```json
[
  {
    "ssid": "Kitchen:Guest",
    "signal": 42,
    "channel": 6
  }
]
```

A missing channel appears as `?` in the table and `null` in JSON. An unnamed network appears as `<hidden>` or an empty JSON string. Filters are case sensitive. Exit codes are 0 for success including no matches, 1 for a scan error and 2 for invalid arguments.

The program prints results locally. It never joins networks, reads passwords or saves scan history. Use it where permitted. Keep real network names out of public issues and commits.

## Testing

```sh
python -m unittest -v
```

Tests use synthetic data, including a simulated Linux command. To check a real adapter, compare your own network with the native command above and repeat the check with the exact name filter. See [25 frequently asked questions](FAQ.md) for troubleshooting and examples.
