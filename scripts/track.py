"""Download Discord Canary's entry JS file and record build info.

Writes current.js (beautified), assets.txt (every script on the page)
and build.json. Prints the build number when it changed, nothing otherwise.
"""
import json, os, re, subprocess, sys, urllib.request

BASE = "https://canary.discord.com"
UA = "Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/130 Safari/537.36"

def get(url):
    req = urllib.request.Request(url, headers={"User-Agent": UA})
    with urllib.request.urlopen(req, timeout=60) as r:
        return r.read().decode("utf-8", "replace")

html = get(BASE + "/app")

def env(key):
    m = re.search(r'"%s":"?([^",}]+)' % key, html)
    return m.group(1) if m else None

build = {
    "build_number": env("BUILD_NUMBER"),
    "version_hash": env("VERSION_HASH"),
    "built_at": env("BUILT_AT"),
}
scripts = re.findall(r'<script[^>]*src="(/assets/[^"]+\.js)"', html)
entry = next((s for s in scripts if re.search(r"/web\.[0-9a-f]+\.js$", s)), None)
if not entry or not build["build_number"]:
    sys.exit("Could not find the entry file or build number; Discord may have changed the page.")
build["entry"] = entry

old = {}
if os.path.exists("build.json"):
    old = json.load(open("build.json"))
if old.get("entry") == entry and old.get("build_number") == build["build_number"]:
    sys.exit(0)  # nothing new

open("current.raw.js", "w").write(get(BASE + entry))
subprocess.run(["npx", "--yes", "js-beautify@1.15.1", "-f", "current.raw.js", "-o", "current.js"], check=True, stdout=sys.stderr)
os.remove("current.raw.js")
open("assets.txt", "w").write("\n".join(sorted(set(scripts))) + "\n")
json.dump(build, open("build.json", "w"), indent=2)
print(build["build_number"])
