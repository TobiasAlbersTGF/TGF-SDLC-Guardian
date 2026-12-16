#!/usr/bin/env python3
"""Check structural completeness of the Guardian governance package; NOT policy compliance."""
from pathlib import Path
import sys
ROOT = Path(__file__).resolve().parents[1]
required = [
    'governance/policies/TGF-SDLC-Guardian-mandatory-governance.yaml',
    'governance/policies/TGF-SDLC-Guardian-sdlc-rules.yaml',
    'governance/policies/TGF-SDLC-Guardian-security-rules.yaml',
    'governance/policies/TGF-SDLC-Guardian-human-approval-rules.yaml',
    'governance/configuration/TGF-SDLC-Guardian-template-mapping.yaml',
    'governance/configuration/TGF-SDLC-Guardian-reporting-settings.yaml',
    'governance/configuration/TGF-SDLC-Guardian-governance-version.yaml',
]
missing = [p for p in required if not (ROOT / p).is_file()]
try:
    import yaml
except ImportError:
    print('PyYAML unavailable; basic required-file check only. Install PyYAML for mapping checks.')
else:
    mapping = yaml.safe_load((ROOT / 'governance/configuration/TGF-SDLC-Guardian-template-mapping.yaml').read_text())
    for name, item in mapping.get('templates', {}).items():
        template = item.get('template', '')
        output = item.get('output', '')
        if not template or not (ROOT / template).is_file():
            missing.append(f'template mapping {name}: {template}')
        if not output or '..' in Path(output).parts or Path(output).is_absolute():
            missing.append(f'invalid output mapping {name}: {output}')
    controls = yaml.safe_load((ROOT / required[0]).read_text()).get('controls', {})
    if not controls:
        missing.append('mandatory controls empty')
if missing:
    print('VALIDATION FAILED:')
    for item in missing: print(' -', item)
    sys.exit(1)
print('Structural validation passed. Policy approval and technical enforcement are still required.')
