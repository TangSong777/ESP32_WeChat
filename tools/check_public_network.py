"""Reject local device configuration and credentials from tracked public source."""
import re
from pathlib import Path
import subprocess


def main():
    rules = [
        re.compile(r'\b(?:WifiSsid|WifiPassword|MqttHost|MqttClientId|MqttTopic|MqttUser|MqttPassword|wifi_ssid|wifi_password)\b[^=\n;]*=\s*"[^"\n]+"'),
        re.compile(r'\.setUsernamePassword\s*\(\s*"[^"\n]+"|\bWiFi\.begin\s*\(\s*"[^"\n]+"'),
        re.compile(r'\bWiFi\.psk\s*\('),
    ]
    paths = subprocess.check_output(["git", "ls-files", "-z"]).decode("utf-8").split("\0")
    errors = []
    for name in filter(None, paths):
        path = Path(name)
        if path.name.lower() == "devicenetwork.local.h":
            errors.append(f"{path} contains local device configuration")
        if path.parts[0] not in {"src", "include", "lib"} or path.suffix not in {".cpp", ".h", ".ino", ".c"}:
            continue
        for number, line in enumerate(path.read_text(encoding="utf-8-sig", errors="replace").splitlines(), 1):
            if any(rule.search(line) for rule in rules):
                errors.append(f"{path}:{number} contains a network credential or password log")
    if errors:
        raise SystemExit("\n".join(errors))
    print("Tracked public network configuration checked.")


if __name__ == "__main__":
    main()
