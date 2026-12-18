import json
import re
import sys

release = json.load(sys.stdin)
version = release["tag_name"].removeprefix("v")
assets = {asset["name"]: asset["digest"] for asset in release["assets"]}


def checksum(filename):
    digest = assets[filename]
    if not digest or not re.fullmatch(r"sha256:[0-9a-f]{64}", digest):
        raise ValueError(f"Missing or invalid SHA-256 for {filename}: {digest}")
    return digest.removeprefix("sha256:")


print(f'''cask "braid" do
  version "{version}"
  arch arm: "arm64", intel: "amd64"

  on_macos do
    sha256 "{checksum("Braid-macos-arm64.zip")}"
    url "https://github.com/braid-ide/braid-ide/releases/download/v#{{version}}/Braid-macos-arm64.zip"
    depends_on arch: :arm64
    depends_on macos: :golden_gate
    app "Braid.app"
  end

  on_linux do
    sha256 arm64_linux:  "{checksum("Braid-linux-arm64.AppImage")}",
           x86_64_linux: "{checksum("Braid-linux-amd64.AppImage")}"
    url "https://github.com/braid-ide/braid-ide/releases/download/v#{{version}}/Braid-linux-#{{arch}}.AppImage"
    app_image "Braid-linux-#{{arch}}.AppImage", target: "Braid.AppImage"
  end

  name "Braid"
  desc "Agentic IDE"
  homepage "https://github.com/braid-ide/braid-ide"
end''')
