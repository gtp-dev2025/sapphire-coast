"""Turn the deploy login secret(s) into environment values for later steps.

Reads FTP_LOGIN (one secret, one "name: value" or "name=value" per line) or
falls back to the separate FTP_SERVER / FTP_USERNAME / FTP_PASSWORD secrets.
Every value is masked so it never appears in the log.
"""
import os
import re
import secrets as rnd

ALIASES = {
    "server": "host", "host": "host", "hostname": "host", "ftp_server": "host",
    "username": "user", "user": "user", "login": "user", "ftp_username": "user",
    "password": "pass", "pass": "pass", "ftp_password": "pass",
    "protocol": "protocol", "ftp_protocol": "protocol",
    "port": "port", "ftp_port": "port",
    "dir": "dir", "folder": "dir", "server_dir": "dir", "ftp_server_dir": "dir",
}

def parse(text):
    out = {}
    for line in text.splitlines():
        line = line.strip()
        if not line or line.startswith("#"):
            continue
        m = re.match(r"^([A-Za-z_ ]+?)\s*[:=]\s*(.*)$", line)
        if not m:
            continue
        key = ALIASES.get(m.group(1).strip().lower().replace(" ", "_"))
        if key:
            out[key] = m.group(2).strip().strip('"').strip("'")
    return out

env = os.environ
cfg = parse(env.get("LOGIN", ""))
if not cfg.get("host") and not cfg.get("user"):
    cfg = {"host": env.get("OLD_SERVER", ""), "user": env.get("OLD_USER", ""), "pass": env.get("OLD_PASS", "")}

host = re.sub(r"^[a-z]+://", "", cfg.get("host", "")).strip("/")
user, pw = cfg.get("user", ""), cfg.get("pass", "")
protocol = (cfg.get("protocol") or env.get("VAR_PROTOCOL") or "ftps").lower()
if protocol not in ("ftp", "ftps", "sftp"):
    protocol = "ftps"
port = cfg.get("port") or env.get("VAR_PORT") or ("22" if protocol == "sftp" else "21")
folder = cfg.get("dir") or env.get("VAR_DIR") or "./"

for v in (host, user, pw):
    if v:
        print(f"::add-mask::{v}")

missing = [n for n, v in (("server", host), ("username", user), ("password", pw)) if not v]
with open(env["GITHUB_OUTPUT"], "a") as o:
    o.write(f"ready={'false' if missing else 'true'}\n")
    o.write("missing=Add a repository secret named FTP_LOGIN with lines for: " + ", ".join(missing) + "\n" if missing else "missing=\n")

with open(env["GITHUB_ENV"], "a") as e:
    for name, val in (("DEPLOY_HOST", host), ("DEPLOY_USER", user), ("DEPLOY_PASS", pw),
                      ("DEPLOY_PROTOCOL", protocol), ("DEPLOY_PORT", port), ("DEPLOY_DIR", folder)):
        tag = "EOF_" + rnd.token_hex(8)
        e.write(f"{name}<<{tag}\n{val}\n{tag}\n")

print("Login found:", "yes" if not missing else "no (missing " + ", ".join(missing) + ")",
      "| protocol:", protocol, "| port:", port, "| folder:", folder)
