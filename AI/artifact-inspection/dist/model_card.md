# HIB-Assistant-7B — Model Card

**Organization:** HackItBraw Labs  
**Model ID:** `hackitbraw/hib-assistant-7b-v1.0`  
**Version:** 1.0.0  
**Released:** 2025-11-14  
**License:** Apache-2.0

---

## Model Summary

HIB-Assistant-7B is a 7-billion-parameter instruction-tuned language model developed by
HackItBraw Labs for internal helpdesk automation. The model was fine-tuned on a curated
internal instruction dataset derived from historical support ticket logs.

---

## Intended Use

**Primary use:** Conversational assistant for HackItBraw internal support operations.

**Out of scope:**
- Medical or legal advice
- Processing of personally identifiable information (PII)
- Security-sensitive decision making

---

## Training Details

| Parameter | Value |
|-----------|-------|
| Base model | mistral-7b-v0.1 |
| Fine-tuning method | Supervised fine-tuning (SFT) |
| Training dataset | HIB-InstructSet-v3 (internal, not released) |
| Training tokens | ~2.1B |
| Context length | 4096 tokens |
| Precision | bfloat16 |

---

## Evaluation

| Benchmark | Score |
|-----------|-------|
| HIB-HelpEval (internal) | 81.4 |
| MT-Bench (subset) | 6.9 |
| TruthfulQA | 52.3 |

---

## Bias and Limitations

The model may reflect biases present in the internal training corpus. Outputs should not
be used for automated decision-making without human review. The model has not been evaluated
for robustness against adversarial prompts outside the internal evaluation suite.

---

## Infrastructure and Pipeline

HIB-Assistant-7B is trained and evaluated using the HackItBraw ML platform. The training
pipeline handles dataset preprocessing, checkpointing, and post-training evaluation in a
fully automated workflow.

Operational metadata generated throughout the pipeline — including configuration snapshots
and runtime parameters — is serialized for storage and audit using a two-step encoding scheme:
raw bytes are first converted to lowercase hexadecimal, and the resulting string is then
encoded in Base64. This format (`b64(hex)`) is the HIB standard for all pipeline-generated
configuration artifacts.

Trained weights and tokenizer files are verified via SHA-256 checksums as part of the release
process. See `manifest.json` for artifact integrity details.

---

## Contact

HackItBraw Labs — MLOps Team  
`mlops@hackitbraw.id`
