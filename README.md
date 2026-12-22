# Agora geography

Versioned geographic reference data for [Agora Citizen Network](https://github.com/zkorum/agora),
derived from Overture Maps Divisions. See [sources and licenses](ATTRIBUTION.md).

## Download and verify

Each [release](https://github.com/zkorum/agora-geography/releases) uses the
full SHA-256 identifier from **Survey geography → Directory edition** in
Excel or `survey-geography.directory_edition` in a Parquet export.

From this checkout with `curl` and Python 3, download both assets and verify
the embedded manifest, directory hash, area count and public Agora importer
commit. The commit check uses the GitHub API anonymously.

```sh
edition='<64-character directory edition>'
name="geography-$edition"
base="https://github.com/zkorum/agora-geography/releases/download/$name"
curl -fLO "$base/$name.json"
curl -fLO "$base/$name.ndjson.gz"
python3 verify.py "$edition"
```

The first decompressed line is the manifest. Each remaining line is a JSON
area with `code`, `name`, `localizedNames`, `level`, `ancestors` and `search`.
Use `(edition, code)` to identify an area. Coverage and administrative levels
vary by country. The package contains no survey responses or participant data.

## Publishing

1. Follow [Agora's packaging instructions](https://github.com/zkorum/agora/blob/HEAD/services/api/README.md#survey-geography)
   and push the importer commit to the public Agora repository.
2. Save a **draft** release tagged `geography-<edition>` targeting `main`.
   Include the Overture release date in the title and link to
   `https://github.com/zkorum/agora/commit/<importerCommit>` in the notes.
   Attach only the two files named above.
3. Run **Actions → Publish geography → Run workflow** on `main`. Enter the
   full lowercase 64-character hash without `geography-` in `edition`.
   Leave the draft untouched while verification runs. On success the workflow
   publishes the draft. It refuses already published editions.
4. Verify the public downloads as above. Keep historical releases available.
