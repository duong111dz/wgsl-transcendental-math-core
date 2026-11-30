# WGSL Transcendental Math Core

Automated W3C WGSL Floating-Point Conformance §15.7 regression runner fixing packet frame boundary clamp and 0.5-ULP FMA range-reduction tie-break in `fold_wgsl_radiance_frames`.

## Installation & Setup

```bash
pip install -r requirements.txt
```

## Running Tests

```bash
python3 -m unittest discover tests
python3 harness/validate_wgsl_ulp.py
```
