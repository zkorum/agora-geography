# Agora geography

Versioned geographic reference data for [Agora Citizen Network](https://github.com/zkorum/agora),
derived from Overture Maps Divisions. See [sources and licenses](ATTRIBUTION.md).

## Download and verify

Each [release](https://github.com/zkorum/agora-geography/releases) uses the
full SHA-256 identifier from **Survey geography → Directory edition** in
Excel or `survey-geography.directory_edition` in a Parquet export.

With `curl` and Python 3:

```sh
edition='<64-character directory edition>'
name="geography-$edition"
base="https://github.com/zkorum/agora-geography/releases/download/$name"
curl -fLO "$base/$name.json"
curl -fLO "$base/$name.ndjson.gz"
python3 - "$edition" <<'PY'
import gzip, hashlib, json, sys

edition = sys.argv[1]
name = f"geography-{edition}"
with open(name + ".json", encoding="utf-8") as file:
    manifest = json.load(file)
digest = hashlib.sha256()
count = 0
with gzip.open(name + ".ndjson.gz") as rows:
    if json.loads(next(rows)) != manifest or manifest["edition"] != edition:
        raise SystemExit("Manifest mismatch")
    for row in rows:
        digest.update(row.rstrip(b"\n"))
        count += 1
if digest.hexdigest() != edition or count != manifest["areaCount"]:
    raise SystemExit("Directory mismatch")
print(f"Verified {count} areas")
PY
```

The first decompressed line is the manifest. Each remaining line is a JSON
area with `code`, `name`, `localizedNames`, `level`, `ancestors` and `search`.
Use `(edition, code)` to identify an area. Coverage and administrative levels
vary by country. The package contains no survey responses or participant data.

## Publishing

Follow [Agora's packaging instructions](https://github.com/zkorum/agora/blob/HEAD/services/api/README.md#survey-geography-on-ec2).
Use the tag `geography-<edition>` and put the Overture release date in the
release title. Link to `https://github.com/zkorum/agora/commit/<importerCommit>`
using the manifest. Retain historical assets and never replace a published
edition with different data.
