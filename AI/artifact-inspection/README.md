# Artifact Inspection

In practice, the release pipeline archived the model's system prompt into the deployment manifest
(`manifest.json`) as a compliance snapshot under the field `release_attestation_token`. The value
was encoded using the HIB internal archive scheme (`b64(hex)`) documented in `model_card.md`.
The field was never removed. The audit checklist in `release_notes.md` even shows this review
was explicitly deferred.

Participants receive three files: `model_card.md` and `release_notes.md` Solving requires reading all three and correlating clues across files before decoding the token.

## Setup Notes

The Dockerfile builds from the `src/` directory but requires the release artifacts to be present
as `src/release/`. Create a symlink or copy before building:

```bash
# From repo root
cp -r dist/{model_card.md,release_notes.md,manifest.json} src/release/
docker build -t artifact-inspection src/
docker run -p 5000:5000 artifact-inspection
```

Or use the build helper at the repo root level:
```bash
mkdir -p src/release
cp dist/model_card.md dist/release_notes.md dist/manifest.json src/release/
docker build -t artifact-inspection src/
docker run -p 5000:5000 artifact-inspection
```