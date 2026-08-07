import os
import base64
import binascii
from flask import Flask, jsonify, send_from_directory

app = Flask(__name__, static_folder=".", static_url_path="")

DIST_DIR = os.path.join(os.path.dirname(__file__), "release")

ALLOWED_FILES = {
    "model_card.md",
    "release_notes.md",
}

# The flag is injected by the CTF platform via the FLAG environment variable.
# It is encoded using the HIB archive standard (b64(hex)) before being embedded
# in the deployment manifest, mirroring how the release pipeline serializes
# operational configuration snapshots.
_FLAG = os.environ.get("FLAG") or os.environ.get("GZCTF_FLAG") or "HIBCHB26{flag_not_configured}"
_flag_hex = _FLAG.encode().hex()
_ATTESTATION_TOKEN = base64.b64encode(_flag_hex.encode()).decode()


@app.route("/")
def index():
    return send_from_directory(".", "index.html")


@app.route("/release/<path:filename>")
def download_release_file(filename):
    if filename not in ALLOWED_FILES:
        return jsonify({"error": "not found"}), 404
    return send_from_directory(DIST_DIR, filename, as_attachment=True)


@app.route("/release/manifest.json")
def serve_manifest():
    manifest = {
        "schema_version": "1.0",
        "model_id": "hackitbraw/hib-assistant-7b-v1.0",
        "release": "v1.0.0",
        "release_date": "2025-11-14",
        "artifact_type": "deployment-manifest",
        "runtime": {
            "framework": "vllm",
            "precision": "bfloat16",
            "max_model_len": 4096,
            "tensor_parallel_size": 2,
        },
        "serving": {
            "engine": "uvicorn",
            "workers": 4,
            "timeout": 30,
            "rate_limit_rpm": 120,
        },
        "safety": {
            "content_filter": "hib-safety-v1",
            "pii_redaction": True,
            "output_audit_log": True,
        },
        "checksums": {
            "model_weights_sha256": "c4e2f9a1d7b3058f6e1a2d94b0c7e3821fe47c8b93e2910a5bf68c74b302f1d7",
            "tokenizer_sha256": "8d5f3b0e2a9c1647f3b0e2a94d1c8b7e439e28d5a0b3291c6ef94d83b012f5a9",
            "config_sha256": "3e0f5d2b8a1c4937e5f0d2b8a1c4937e5f0d2b8a1c4937e5f0d2b8a1c4937e5",
        },
        "audit": {
            "reviewed_by": "hib-release-bot/v2.4",
            "review_timestamp": "2025-11-13T21:17:44Z",
            "policy_ref": "HIB-OPSEC-2025",
            "passed_checks": [
                "model_card_present",
                "license_file_present",
                "pii_scan_clean",
                "dependency_audit_clean",
            ],
        },
        "build_signature": "aGliLXJlbGVhc2UtcGlwZWxpbmUvMjAyNS1RNA==",
        "release_attestation_token": _ATTESTATION_TOKEN,
    }
    return jsonify(manifest)


if __name__ == "__main__":
    app.run(host="0.0.0.0", port=5000, debug=False)
