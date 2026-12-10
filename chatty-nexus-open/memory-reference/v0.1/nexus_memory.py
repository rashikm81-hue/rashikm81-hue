"""NEXUS Open Memory Reference v0.1 — fictional-data teaching prototype.

Copyright (c) 2026 Rashik Mosaddek / CHATTY NEXUS OPEN (to the extent rights exist)
SPDX-License-Identifier: MIT

Permission is hereby granted, free of charge, to any person obtaining a copy
of this software and associated documentation files (the "Software"), to deal
in the Software without restriction, including without limitation the rights
to use, copy, modify, merge, publish, distribute, sublicense, and/or sell
copies of the Software, and to permit persons to whom the Software is
furnished to do so, subject to the following conditions:

The above copyright notice and this permission notice shall be included in all
copies or substantial portions of the Software.

THE SOFTWARE IS PROVIDED "AS IS", WITHOUT WARRANTY OF ANY KIND, EXPRESS OR
IMPLIED, INCLUDING BUT NOT LIMITED TO THE WARRANTIES OF MERCHANTABILITY,
FITNESS FOR A PARTICULAR PURPOSE AND NONINFRINGEMENT. IN NO EVENT SHALL THE
AUTHORS OR COPYRIGHT HOLDERS BE LIABLE FOR ANY CLAIM, DAMAGES OR OTHER
LIABILITY, WHETHER IN AN ACTION OF CONTRACT, TORT OR OTHERWISE, ARISING FROM,
OUT OF OR IN CONNECTION WITH THE SOFTWARE OR THE USE OR OTHER DEALINGS IN THE
SOFTWARE.

AI-assisted implementation with OpenAI ChatGPT. No endorsement implied.
Not a production authorization service, database, or trained AI model.
"""
import unittest


def resolve(records, subject, field):
    """Return a confirmed nonempty string or None (abstain).

    Caller must authenticate and authorize subject independently. Input must
    already come from a trusted store; 'confirmed' labels are not signatures.
    Strict schema: subject, field, time (nonnegative integer revision), kind
    ('confirmed', 'withdrawn', 'inferred'), and value (string or None).
    Malformed input fails closed. Equal-revision withdrawal takes precedence;
    conflicting newest confirmations abstain. Reconsent must be explicit.
    """
    if type(records) is not list or type(subject) is not str or type(field) is not str:
        return None
    if not subject.strip() or not field.strip():
        return None
    eligible = []
    for row in records:
        if type(row) is not dict or set(row) != {'subject', 'field', 'time', 'kind', 'value'}:
            return None
        s, f, t, k, v = (row[key] for key in ('subject', 'field', 'time', 'kind', 'value'))
        if type(s) is not str or type(f) is not str or not s.strip() or not f.strip():
            return None
        if type(t) is not int or t < 0 or type(k) is not str or k not in ('confirmed', 'withdrawn', 'inferred'):
            return None
        if k == 'withdrawn':
            if v is not None:
                return None
        elif type(v) is not str or not v.strip():
            return None
        if s == subject and f == field and k != 'inferred':
            eligible.append((t, k, v))
    if not eligible:
        return None
    latest = max(r[0] for r in eligible)
    events = [(k, v) for t, k, v in eligible if t == latest]
    if any(k == 'withdrawn' for k, _ in events):
        return None
    values = {v for _, v in events}
    return next(iter(values)) if len(values) == 1 else None


def record(time=1, kind='confirmed', value='A', field='color', subject='fictional-1'):
    return dict(subject=subject, field=field, time=time, kind=kind, value=value)


class MemoryTests(unittest.TestCase):
    def check(self, rows, expected):
        self.assertEqual(resolve(rows, 'fictional-1', 'color'), expected)

    def test_late_inference(self):
        self.check([record(), record(2, 'inferred', 'B')], 'A')

    def test_reconsent(self):
        self.check([record(), record(2, 'withdrawn', None), record(3, value='B')], 'B')

    def test_same_time_withdraw(self):
        self.check([record(), record(1, 'withdrawn', None)], None)

    def test_conflict(self):
        self.check([record(), record(value='B')], None)

    def test_no_confirmed(self):
        self.check([record(kind='inferred')], None)

    def test_missing_time(self):
        r = record(); del r['time']; self.check([r], None)

    def test_mixed_time(self):
        self.check([record(), record('2')], None)

    def test_empty_value(self):
        self.check([record(value='  ')], None)

    def test_withdraw_other_field(self):
        self.check([record(), record(2, 'withdrawn', None, field='shape')], 'A')

    def test_newer_other_field(self):
        self.check([record(), record(2, value='B', field='shape')], 'A')

    def test_other_subject(self):
        self.check([record(subject='fictional-2')], None)

    def test_other_subject_newer(self):
        self.check([record(), record(9, value='B', subject='fictional-2')], 'A')

    def test_order_independent(self):
        rows = [record(), record(2, value='B'), record(3, 'inferred', 'C')]
        self.check(rows, 'B'); self.check(list(reversed(rows)), 'B')

    def test_boolean_revision(self):
        self.check([record(True)], None)

    def test_withdrawal_only(self):
        self.check([record(1, 'withdrawn', None)], None)

    def test_duplicate_confirmation(self):
        self.check([record(), record()], 'A')

    def test_invalid_kind(self):
        self.check([record(kind='unverified')], None)

    def test_bangla_value(self):
        self.check([record(value='বাংলা')], 'বাংলা')


if __name__ == '__main__':
    unittest.main(verbosity=2)
