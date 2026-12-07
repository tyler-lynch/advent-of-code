"""Package tools/vscode-aoc as a .vsix and install it into VS Code.

Usage: python3 tools/vscode-aoc/install.py
No Node or vsce needed: a .vsix is a zip with a manifest.
"""

import json
import shutil
import subprocess
import sys
import tempfile
import zipfile
from pathlib import Path

HERE = Path(__file__).parent
FILES = ["package.json", "extension.js"]

CONTENT_TYPES = """<?xml version="1.0" encoding="utf-8"?>
<Types xmlns="http://schemas.openxmlformats.org/package/2006/content-types">
  <Default Extension=".json" ContentType="application/json"/>
  <Default Extension=".js" ContentType="application/javascript"/>
  <Default Extension=".vsixmanifest" ContentType="text/xml"/>
</Types>
"""

MANIFEST = """<?xml version="1.0" encoding="utf-8"?>
<PackageManifest Version="2.0.0" xmlns="http://schemas.microsoft.com/developer/vsx-schema/2011" xmlns:d="http://schemas.microsoft.com/developer/vsx-schema-design/2011">
  <Metadata>
    <Identity Language="en-US" Id="{name}" Version="{version}" Publisher="{publisher}"/>
    <DisplayName>{displayName}</DisplayName>
    <Description xml:space="preserve">{description}</Description>
    <Properties>
      <Property Id="Microsoft.VisualStudio.Code.Engine" Value="{engine}"/>
    </Properties>
  </Metadata>
  <Installation>
    <InstallationTarget Id="Microsoft.VisualStudio.Code"/>
  </Installation>
  <Dependencies/>
  <Assets>
    <Asset Type="Microsoft.VisualStudio.Code.Manifest" Path="extension/package.json" Addressable="true"/>
  </Assets>
</PackageManifest>
"""


def main() -> None:
    code = shutil.which("code") or str(Path.home() / ".local/bin/code")
    if not Path(code).exists():
        sys.exit("VS Code 'code' command not found. Run ./setup.sh first.")

    pkg = json.loads((HERE / "package.json").read_text())
    manifest = MANIFEST.format(engine=pkg["engines"]["vscode"], **pkg)

    with tempfile.TemporaryDirectory() as tmp:
        vsix = Path(tmp) / f"{pkg['name']}-{pkg['version']}.vsix"
        with zipfile.ZipFile(vsix, "w", zipfile.ZIP_DEFLATED) as z:
            z.writestr("[Content_Types].xml", CONTENT_TYPES)
            z.writestr("extension.vsixmanifest", manifest)
            for name in FILES:
                z.write(HERE / name, f"extension/{name}")
        subprocess.run([code, "--install-extension", str(vsix), "--force"], check=True)


if __name__ == "__main__":
    main()
