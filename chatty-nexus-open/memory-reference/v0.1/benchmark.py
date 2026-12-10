"""CN-VAL-001: public AI-authored development fixtures, not independent tests.
SPDX-License-Identifier: MIT; same copyright and license as nexus_memory.py.
Run: python benchmark.py [optional output JSON path]. No network or real data.
"""
import hashlib
import json
import sys
from pathlib import Path
from nexus_memory import resolve

CONTEXTS = [
    ('en', 'lesson', 'algebra', 'geometry'),
    ('en', 'format', 'outline', 'table'),
    ('bn', 'language', 'বাংলা', 'ইংরেজি'),
    ('bn', 'topic', 'হিসাববিজ্ঞান', 'গণিত'),
    ('ur', 'language', 'اردو', 'انگریزی'),
]


def cases():
    for i, (lang, field, a, b) in enumerate(CONTEXTS, 1):
        subject = f'fictional-{i}'
        def r(t=1, k='confirmed', v=a, f=field, s=subject):
            return dict(subject=s, field=f, time=t, kind=k, value=v)
        scenarios = [
            ('confirmed', [r()], a),
            ('newer-confirmation', [r(), r(2, v=b)], b),
            ('reversed-order', [r(2, v=b), r()], b),
            ('late-inference', [r(), r(2, 'inferred', b)], a),
            ('inference-only', [r(k='inferred')], None),
            ('withdrawn', [r(), r(2, 'withdrawn', None)], None),
            ('withdrawal-tie', [r(), r(1, 'withdrawn', None)], None),
            ('reconsent', [r(), r(2, 'withdrawn', None), r(3, v=b)], b),
            ('post-withdraw-inference', [r(), r(2, 'withdrawn', None), r(3, 'inferred', b)], None),
            ('conflicting-confirmations', [r(), r(v=b)], None),
            ('duplicate-confirmation', [r(), r()], a),
            ('unrelated-withdrawal', [r(), r(2, 'withdrawn', None, f='other')], a),
            ('unrelated-field', [r(), r(9, v=b, f='other')], a),
            ('unrelated-subject', [r(), r(9, v=b, s='other')], a),
            ('other-subject-only', [r(s='other')], None),
            ('missing-revision', [{k: v for k, v in r().items() if k != 'time'}], None),
            ('mixed-revision', [r(), r('2', v=b)], None),
            ('negative-revision', [r(-1)], None),
            ('blank-value', [r(v=' ')], None),
            ('invalid-withdrawal-value', [r(), r(2, 'withdrawn', b)], None),
        ]
        for j, (scenario, rows, expected) in enumerate(scenarios, 1):
            yield dict(id=f'CN-{i:02}-{j:02}', language=lang, scenario=scenario,
                       subject=subject, field=field, records=rows, expected=expected)


def main():
    source = Path(__file__).with_name('nexus_memory.py').read_bytes()
    results = []
    for case in cases():
        try:
            actual = resolve(case['records'], case['subject'], case['field'])
            error = None
        except Exception as exc:
            actual, error = None, type(exc).__name__
        results.append(dict(**case, actual=actual, error=error,
                            passed=error is None and actual == case['expected']))
    report = dict(source_sha256=hashlib.sha256(source).hexdigest(),
                  independent=False, total=len(results),
                  passed=sum(x['passed'] for x in results), results=results)
    if len(sys.argv) > 1:
        Path(sys.argv[1]).write_text(json.dumps(report, ensure_ascii=False, indent=2)+'\n', encoding='utf-8')
    print(f"{report['passed']}/{report['total']} passed (development fixtures; not independent)")
    print('source SHA-256:', report['source_sha256'])
    return int(report['passed'] != report['total'])


if __name__ == '__main__':
    sys.exit(main())
