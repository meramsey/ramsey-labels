# Release process — explicit owner approval required

This process prepares verifiable artifacts; it does not grant authority to tag, publish, create a
GitHub Release, or submit to WordPress.org.

## Before a release

1. Work on an engineering branch and verify author/committer identity with `git var`.
2. Pass hosted quality, security, browser, oldest-supported, current storage, package, migration,
   and identity-history checks for the exact candidate commit.
3. Review provenance, license inventory, SBOMs, vulnerability triage, WordPress.org metadata, and
   owner hardware acceptance.
4. Confirm the legacy and public-directory candidates remain separate packages and are not installed
   together.
5. Obtain explicit owner approval for version, tag, publication, GitHub release assets, contacts,
   screenshots, WordPress.org listing, and SVN deployment.

## Build and verify

```bash
bin/release-supply-chain.sh
sha256sum -c build/release/SHA256SUMS
jq -e '.bomFormat == "CycloneDX"' build/release/*.cdx.json
jq -e '.spdxVersion' build/release/*.spdx.json
```

The process builds both fixed-timestamp allowlisted ZIPs, verifies their manifests, generates
CycloneDX/SPDX runtime SBOMs from ZIP extraction, records file hashes/provenance, and scans release
artifacts. Development dependencies are not runtime dependencies and are not shipped in either ZIP.

## Approved publication only

Create an annotated or signed `v<version>` tag only after explicit owner approval. The manual
`release.yml` workflow then requires both the `release` GitHub Environment approval and the exact
`PUBLISH` confirmation. It verifies the tag/version, required CI checks, generated public installable
ZIP, SBOMs, checksums, release scans, and attestations before creating a GitHub Release. It uploads
`ramsey-labels-<version>.zip` as the primary installable asset, then downloads and byte-verifies it
after publication. The legacy independent ZIP is attached only for documented in-place upgrades; do
not install both packages together.

## Rollback

Do not delete a published release to roll back a bad plugin build. Publish a corrected higher version
or explicitly mark the bad release as pre-release/withdrawn after owner review. For a site rollback,
deactivate the candidate, restore the backed-up settings if needed, and reactivate the previously
approved package. Never activate legacy and public-directory copies together.

## WordPress.org

WordPress.org SVN deployment is separately manual and environment-gated. It requires an accepted
listing, official slug, approved credentials, approved screenshots/assets, a matching release tag,
and owner approval. GitHub remains canonical development source. The workflow must never print SVN
credentials or deploy ordinary PR commits.
