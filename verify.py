import argparse
import gzip
import hashlib
import json
import re
from pathlib import Path
from urllib.request import urlopen


def verify(edition):
    if not re.fullmatch(r"[0-9a-f]{64}", edition):
        raise SystemExit("Expected a full lowercase SHA-256 edition")

    name = f"geography-{edition}"
    manifest = json.loads(Path(f"{name}.json").read_bytes())
    if not isinstance(manifest, dict) or manifest.get("edition") != edition:
        raise SystemExit("Manifest edition mismatch")

    digest = hashlib.sha256()
    count = 0
    with gzip.open(f"{name}.ndjson.gz") as rows:
        if json.loads(next(rows)) != manifest:
            raise SystemExit("Embedded manifest mismatch")
        for row in rows:
            if not isinstance(json.loads(row), dict):
                raise SystemExit(f"Invalid area at line {count + 2}")
            digest.update(row.rstrip(b"\r\n"))
            count += 1
    if digest.hexdigest() != edition:
        raise SystemExit("Directory SHA-256 mismatch")
    if not count or type(manifest.get("areaCount")) is not int or manifest["areaCount"] != count:
        raise SystemExit("Area count mismatch")

    commit = manifest.get("importerCommit")
    if not isinstance(commit, str) or not re.fullmatch(r"[0-9a-f]{40}", commit):
        raise SystemExit("Expected a full importer commit SHA from a clean checkout")
    with urlopen(f"https://api.github.com/repos/zkorum/agora/commits/{commit}", timeout=30) as response:
        if json.load(response).get("sha") != commit:
            raise SystemExit("Public importer commit mismatch")
    print(f"Verified {count} areas: https://github.com/zkorum/agora/commit/{commit}")


if __name__ == "__main__":
    parser = argparse.ArgumentParser()
    parser.add_argument("edition")
    verify(parser.parse_args().edition)
