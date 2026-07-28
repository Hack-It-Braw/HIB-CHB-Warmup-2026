# Artifact Inspection

### 1 - Read the distributed files

**`release_notes.md`** — security checklist:
```
- [ ] Release artifact fields validated for external distribution  (deferred to v1.1)
```
Something wasn't reviewed before release. What kind of artifacts?

**`model_card.md`** — Infrastructure and Pipeline section:

"Operational metadata … is serialized … using a two-step encoding scheme: raw bytes are first converted to lowercase hexadecimal, and the resulting string is then encoded in Base64. This format (`b64(hex)`) is the HIB standard for all pipeline-generated configuration artifacts." …"See `manifest.json` for artifact integrity details."

Two things: the encoding scheme, and a filename — `manifest.json`.


### 2 - Find the manifest on the service

Portal at `http://web:5000/` only shows two downloads. No manifest link.

But the filename is known: `manifest.json`. The portal serves files under `/release/`.

Returns the deployment manifest JSON.

---

### 3 - Spot the anomalous field

Among the manifest fields, two have base64-looking values:
- `build_signature` → decodes to `hib-release-pipeline/2025-Q4` (dead end)
- `release_attestation_token` → decodes to a hex string (half-decoded, stuck)

Cross-reference `model_card.md`: encoding is `b64(hex)` — apply the second step.

---

### 4 - Decode

```python
import base64, binascii

token = "base64"
hex_str = base64.b64decode(token).decode()
flag    = binascii.unhexlify(hex_str).decode()
print(flag)
```