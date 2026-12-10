"""Proposed supplementary gate. Synthetic fixtures only; no live data or network."""
import json
import subprocess
import sys
from pathlib import Path
from tempfile import TemporaryDirectory

script = Path(__file__).resolve().parent / 'catalog_label_qa_v2.py'

def invoke(*args):
    return subprocess.run([sys.executable, str(script), *map(str, args)], check=True, capture_output=True, text=True)

with TemporaryDirectory() as tmp:
    root = Path(tmp)
    sample = root / 'sample.csv'
    report = root / 'report'
    invoke('--export', sample)
    invoke('--input', sample, '--report-dir', report)
    data = json.loads((report / 'summary.json').read_text())
    assert data['records'] == 12
    assert data['agreements'] == 9
    assert data['flagged_records'] == 3
    assert not data['validation_errors']
    bad = root / 'invalid.csv'
    bad.write_text('sku,title,label_a,label_b,status\nD,Item,invalid,other,approved\n', encoding='utf-8')
    result = json.loads(invoke('--input', bad).stdout)
    assert result['validation_errors'], 'Malformed category must be reported'
    empty = root / 'empty.csv'
    empty.write_text('sku,title,label_a,label_b,status\n', encoding='utf-8')
    result = json.loads(invoke('--input', empty).stdout)
    assert result['records'] == 0
    assert result['agreement_percent'] is None
print('PASS: 7 supplementary synthetic assertions; no real catalogue evaluated')
