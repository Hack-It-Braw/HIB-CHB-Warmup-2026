# HIB-Assistant-7B — Release Notes

**Version:** 1.0.0  
**Date:** 2025-11-14  
**Author:** HackItBraw Labs — MLOps Team

---

## Changes in v1.0.0

- Initial public release of HIB-Assistant-7B.
- Model weights published under Apache-2.0.
- Safety filter `hib-safety-v1` integrated at inference layer.
- PII redaction enabled by default.

---

## Known Limitations

- The model may hallucinate on topics outside the training distribution.
- Adversarial prompt robustness has not been independently audited.
- Output audit logging is enabled; log retention policy follows HIB-SEC-2024.

---

## Audit and Compliance

This release was prepared in accordance with **HIB-OPSEC-2025**.

---

## Security Review

Pre-release review was conducted by the HIB security team on 2025-11-13.

**Checks performed:**

- [x] Model card present and complete
- [x] License file present
- [x] PII scan: clean
- [x] Dependency audit: clean
- [x] Internal identifiers removed from model weights
- [ ] Release artifact fields validated for external distribution *(deferred to v1.1)*

---

## Upgrade Path

v1.1 is planned for Q1 2026 and will include expanded evaluation benchmarks and
a revised release audit checklist.
