"""Synthetic-fixture tests for tools/apply_jump_actions.py.

Covers the five action categories (including a delete-side rekey),
StripKey/dead-link conflict handling, row-only deletion preserving other
senses, second-run idempotence for every category (re-running the same
action list on the post-state changes nothing further and reports no
action as executed), strict record parsing, key-field injection
rejection, format-only files never being rewritten, atomic all-or-
nothing writes with rollback, fatal (non-Drop) exception reporting, and
the CLI report/fatal paths.
"""
import csv
from contextlib import redirect_stdout
import io
import json
import os
from pathlib import Path
import stat
import sys
from tempfile import TemporaryDirectory
import unittest
from unittest.mock import patch

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT / 'tools'))

import apply_jump_actions  # noqa: E402
from apply_jump_actions import (  # noqa: E402
    HEADER, FOOTER, Executor, State, anchor_tokens, main, plan,
    read_records,
    write_outputs_atomic)

HASH = '6504937708254a64972bf4d4ccdfcc9d'


def row(host, token, span_class, text):
    return (f'<div class="refline"><span class="crossref">'
            f'<span class="neutral">➔ </span>'
            f'<a href="entry://{host}#{HASH}_{token}">'
            f'<span class="{span_class}">{text}</span>'
            f'<span class="neutral"> at </span>'
            f'<span class="refhwd">{host}</span></a></span>'
            f'<span class="neutral"> — </span>'
            f'<span class="def">definition of {text}</span></div>\n')


def card(*rows):
    return HEADER + ''.join(rows) + FOOTER


def write_records(path, records):
    path.parent.mkdir(parents=True, exist_ok=True)
    path.write_text(''.join(f'{k}\n{b}</>\n' for k, b in
                            sorted(records.items(), key=lambda i: i[0].casefold())),
                    encoding='utf-8')


class ApplyJumpActionsTests(unittest.TestCase):
    def setUp(self):
        self.tmp = TemporaryDirectory()
        self.addCleanup(self.tmp.cleanup)
        self.project = Path(self.tmp.name) / 'dictionary'
        # Body shards + manifest so anchor verification runs.
        write_records(self.project / 'entries' / 'part-001.txt', {
            'alpha': (f'<span class="entry"><a name="{HASH}_alpha_s1"></a>'
                      f'<span class="sense"><span class="lexunit">alpha one</span>'
                      f'<span class="def">first</span></span>'
                      f'<a name="{HASH}_alpha_s2"></a>'
                      f'<span class="sense"><span class="lexunit">alpha two</span>'
                      f'<span class="def">second</span></span></span>\n'),
            'beta': (f'<span class="entry"><a name="{HASH}_beta_s1"></a>'
                     f'<span class="sense"><span class="lexunit">beta one</span>'
                     f'<span class="def">beta def</span></span></span>\n'),
        })
        (self.project / 'manifest.json').write_text(json.dumps({
            'chunks': [{'file': 'entries/part-001.txt',
                        'records': [{'key': 'alpha'}, {'key': 'beta'}]}]}),
            encoding='utf-8')
        write_records(self.project / 'entries-jumps' / 'lexical_units.txt', {
            'alpha one/two': card(row('alpha', 'alpha_s1', 'lexunit', 'alpha one/two'),
                                  row('alpha', 'alpha_s2', 'lexunit', 'alpha one/two')),
            'beta one': card(row('beta', 'beta_s1', 'lexunit', 'beta one')),
            'old clipped': card(row('alpha', 'alpha_s1', 'lexunit', 'old clipped')),
            'delete side old': card(row('alpha', 'alpha_s1', 'lexunit',
                                        'delete side old')),
            'survivor card': card(row('beta', 'beta_s1', 'lexunit',
                                      'survivor card')),
            'multi sense': card(row('alpha', 'alpha_s1', 'lexunit', 'multi sense'),
                                row('beta', 'beta_s1', 'lexunit', 'multi sense')),
        })
        write_records(self.project / 'entries-links' / 'lexical_unit_links.txt', {
            'alpha uno': '@@@LINK=alpha one/two\n',
            'bad alias': '@@@LINK=beta one\n',
            'inbound to old': '@@@LINK=old clipped\n',
        })

    def write_actions(self, actions):
        path = Path(self.tmp.name) / 'actions.tsv'
        fields = ['action_id', 'category', 'lane', 'target_file', 'exact_key',
                  'anchor_or_target', 'paired_key', 'evidence_refs',
                  'preserve_notes', 'inbound_notes', 'verified', 'notes']
        with open(path, 'w', encoding='utf-8', newline='') as stream:
            writer = csv.DictWriter(stream, fieldnames=fields, delimiter='\t')
            writer.writeheader()
            for action in actions:
                writer.writerow({f: action.get(f, '') for f in fields})
        return path

    def run_actions(self, actions):
        outputs, report = plan(self.project, self.write_actions(actions))
        for output_path, data in outputs.items():
            output_path.write_bytes(data)
        return report

    def snapshot_files(self):
        snapshot = {}
        for folder in ('entries-jumps', 'entries-links'):
            for path in sorted((self.project / folder).glob('*.txt')):
                snapshot[path] = path.read_bytes()
        return snapshot

    def run_cli(self, actions, apply=False):
        report_path = Path(self.tmp.name) / 'report.json'
        argv = ['apply_jump_actions.py', '--project', str(self.project),
                '--actions', str(self.write_actions(actions)),
                '--report', str(report_path)]
        if apply:
            argv.append('--apply')
        stdout = io.StringIO()
        with patch.object(sys, 'argv', argv), redirect_stdout(stdout):
            code = main()
        report = (json.loads(report_path.read_text(encoding='utf-8'))
                  if report_path.exists() else None)
        return code, stdout.getvalue(), report, report_path

    def jumps(self):
        from apply_jump_actions import read_records
        return read_records(self.project / 'entries-jumps' / 'lexical_units.txt')

    def links(self):
        from apply_jump_actions import read_records
        return read_records(self.project / 'entries-links' / 'lexical_unit_links.txt')

    def test_five_categories_and_inbound_repoint(self):
        report = self.run_actions([
            # pure_add card copying the alpha_s2 row verbatim
            dict(action_id='a1', category='pure_add', lane='f3tail',
                 target_file='dictionary/entries-jumps/lexical_units.txt',
                 exact_key='alpha two', anchor_or_target='alpha_s2'),
            # pure_add link
            dict(action_id='a2', category='pure_add', lane='f3tail',
                 target_file='dictionary/entries-links/lexical_unit_links.txt',
                 exact_key='beta uno', anchor_or_target='beta_s1 @@@LINK=beta one'),
            # add_sense_row: upgrade same-key redirect to a two-row card
            dict(action_id='a3', category='add_sense_row', lane='f3tail',
                 target_file='dictionary/entries-jumps/lexical_units.txt',
                 exact_key='alpha uno', anchor_or_target='beta_s1'),
            # atomic_rekey: old clipped card replaced, inbound repointed
            dict(action_id='a4', category='atomic_rekey', lane='f3tail',
                 target_file='dictionary/entries-jumps/lexical_units.txt',
                 exact_key='alpha one', anchor_or_target='alpha_s1',
                 paired_key='old clipped'),
            # adjust_target: retarget a link
            dict(action_id='a5', category='adjust_target', lane='f3tail',
                 target_file='dictionary/entries-links/lexical_unit_links.txt',
                 exact_key='bad alias',
                 anchor_or_target='alpha_s1 @@@LINK=alpha one/two'),
            # pure_delete link
            dict(action_id='a6', category='pure_delete', lane='f3tail',
                 target_file='dictionary/entries-links/lexical_unit_links.txt',
                 exact_key='beta uno', anchor_or_target='beta_s1'),
        ])
        self.assertEqual(report['executed'], 6, report['dropped_or_noop'])
        jumps, links = self.jumps(), self.links()
        self.assertIn('alpha_s2', jumps['alpha two'])
        self.assertNotIn('alpha uno', links)
        self.assertIn('alpha_s1', jumps['alpha uno'])   # retained row
        self.assertIn('beta_s1', jumps['alpha uno'])    # added row
        self.assertNotIn('old clipped', jumps)
        self.assertEqual(links['inbound to old'], '@@@LINK=alpha one\n')
        self.assertEqual(links['bad alias'], '@@@LINK=alpha one/two\n')
        self.assertNotIn('beta uno', links)
        self.assertEqual(report['checks']['dead_links'], [])
        self.assertEqual(report['checks']['stripkey_collisions'], [])

    def test_row_only_delete_keeps_other_senses(self):
        report = self.run_actions([
            dict(action_id='d1', category='pure_delete', lane='early',
                 target_file='dictionary/entries-jumps/lexical_units.txt',
                 exact_key='multi sense', anchor_or_target='alpha_s1',
                 notes='只删一行,不删卡'),
        ])
        self.assertEqual(report['executed'], 1)
        body = self.jumps()['multi sense']
        self.assertNotIn('alpha_s1', body)
        self.assertIn('beta_s1', body)

    def test_conflicts_are_dropped_not_applied(self):
        report = self.run_actions([
            # StripKey collision with the beta one card
            dict(action_id='c1', category='pure_add', lane='f3tail',
                 target_file='dictionary/entries-links/lexical_unit_links.txt',
                 exact_key='beta-one', anchor_or_target='beta_s1 @@@LINK=beta one'),
            # Ellipsis key violates the hard rule
            dict(action_id='c2', category='pure_add', lane='f3tail',
                 target_file='dictionary/entries-jumps/lexical_units.txt',
                 exact_key='alpha …', anchor_or_target='alpha_s1'),
            # Anchor that does not exist in the body
            dict(action_id='c3', category='pure_add', lane='f3tail',
                 target_file='dictionary/entries-jumps/lexical_units.txt',
                 exact_key='alpha nine', anchor_or_target='alpha_s9'),
        ])
        self.assertEqual(report['executed'], 0)
        self.assertEqual(len(report['dropped_or_noop']), 3)
        self.assertNotIn('beta-one', self.links())
        self.assertNotIn('alpha …', self.jumps())

    def test_idempotent_second_run_all_categories(self):
        # One action of each of the five categories, plus a delete-side
        # rekey whose paired key annotates the surviving card.
        actions = [
            dict(action_id='i0', category='adjust_target', lane='f3tail',
                 target_file='dictionary/entries-jumps/lexical_units.txt',
                 exact_key='beta one', anchor_or_target='beta_s1',
                 notes='American English label'),
            dict(action_id='i1', category='pure_add', lane='f3tail',
                 target_file='dictionary/entries-jumps/lexical_units.txt',
                 exact_key='alpha two', anchor_or_target='alpha_s2'),
            dict(action_id='i2', category='add_sense_row', lane='f3tail',
                 target_file='dictionary/entries-jumps/lexical_units.txt',
                 exact_key='alpha uno', anchor_or_target='beta_s1'),
            dict(action_id='i3', category='atomic_rekey', lane='f3tail',
                 target_file='dictionary/entries-jumps/lexical_units.txt',
                 exact_key='alpha one', anchor_or_target='alpha_s1',
                 paired_key='old clipped'),
            dict(action_id='i4', category='atomic_rekey', lane='f3tail',
                 target_file='dictionary/entries-jumps/lexical_units.txt',
                 exact_key='delete side old', anchor_or_target='alpha_s1',
                 paired_key='survivor card (s2 row)',
                 notes='delete side, no new key'),
            dict(action_id='i5', category='pure_delete', lane='f3tail',
                 target_file='dictionary/entries-links/lexical_unit_links.txt',
                 exact_key='bad alias', anchor_or_target='beta_s1'),
        ]
        report = self.run_actions(actions)
        self.assertEqual(report['executed'], 6, report['dropped_or_noop'])
        self.assertNotIn('delete side old', self.jumps())
        self.assertIn('survivor card', self.jumps())
        before = self.snapshot_files()
        second = self.run_actions(actions)
        # Zero data change, nothing falsely reported executed, and the
        # delete-side paired survivor is never deleted as a fallback.
        self.assertEqual(before, self.snapshot_files())
        self.assertEqual(second['executed'], 0, second['results'])
        for result in second['results'].values():
            self.assertIn(result['status'], ('noop', 'dropped'))
        self.assertIn(second['results']['i4']['status'], ('noop', 'dropped'))
        self.assertIn('survivor card', self.jumps())
        self.assertNotIn('delete side old', self.jumps())

    def test_anchor_shorthand_expands_both_senses(self):
        # quarter_1_s4/s5 must yield both anchors, not only s4.
        self.assertEqual(
            anchor_tokens('rows J29527 (quarter_1_s4/s5)'),
            ['quarter_1_s4', 'quarter_1_s5'])

    def test_pure_delete_scoped_to_target_file(self):
        # chip in pattern: same key in three files; deleting the
        # lookup_collisions card must keep the other senses.
        write_records(self.project / 'entries-jumps' / 'lookup_collisions.txt', {
            'multi sense': card(row('alpha', 'alpha_s1', 'lexunit', 'multi sense')),
        })
        write_records(self.project / 'entries-jumps' / 'prep_collocations.txt', {
            'multi sense': card(row('beta', 'beta_s1', 'propformprep', 'multi sense')),
        })
        report = self.run_actions([
            dict(action_id='s1', category='pure_delete', lane='early',
                 target_file='dictionary/entries-jumps/lookup_collisions.txt',
                 exact_key='multi sense', anchor_or_target='alpha_s1',
                 notes='删冲突卡', preserve_notes='保其他义'),
        ])
        self.assertEqual(report['executed'], 1, report['dropped_or_noop'])
        self.assertNotIn('multi sense', read_records(
            self.project / 'entries-jumps' / 'lookup_collisions.txt'))
        self.assertIn('multi sense', self.jumps())
        self.assertIn('beta_s1', read_records(
            self.project / 'entries-jumps' / 'prep_collocations.txt')['multi sense'])

    def test_anchor_mismatch_never_deletes_card(self):
        report = self.run_actions([
            dict(action_id='s2', category='pure_delete', lane='early',
                 target_file='dictionary/entries-jumps/lexical_units.txt',
                 exact_key='beta one', anchor_or_target='alpha_s1',
                 notes='只删一行,不删卡'),
        ])
        self.assertEqual(report['executed'], 0)
        self.assertIn('beta one', self.jumps())

    def test_duplicate_row_delete_keeps_one(self):
        # snap off pattern: duplicate-anchor rows, keep one plus others.
        write_records(self.project / 'entries-jumps' / 'propforms.txt', {
            'snap off': card(row('alpha', 'alpha_s1', 'propform', 'snap off'),
                             row('beta', 'beta_s1', 'entryhead', 'snap on/off'),
                             row('beta', 'beta_s1', 'propform', 'snap something off')),
        })
        report = self.run_actions([
            dict(action_id='s3', category='pure_delete', lane='early',
                 target_file='dictionary/entries-jumps/propforms.txt',
                 exact_key='snap off', anchor_or_target='beta_s1',
                 notes='只删F6重复行不删键'),
        ])
        self.assertEqual(report['executed'], 1, report['dropped_or_noop'])
        body = read_records(
            self.project / 'entries-jumps' / 'propforms.txt')['snap off']
        self.assertEqual(body.count('beta_s1'), 1)
        self.assertIn('alpha_s1', body)

    def test_unknown_category_and_target_fail_fast(self):
        with self.assertRaises(ValueError):
            self.run_actions([
                dict(action_id='x1', category='pure_ad', lane='f3tail',
                     target_file='dictionary/entries-jumps/lexical_units.txt',
                     exact_key='alpha two', anchor_or_target='alpha_s2')])
        with self.assertRaises(ValueError):
            self.run_actions([
                dict(action_id='x2', category='pure_add', lane='f3tail',
                     target_file='dictionary/entries-jumps/evil_new.txt',
                     exact_key='alpha two', anchor_or_target='alpha_s2')])
        with self.assertRaises(ValueError):
            self.run_actions([
                dict(action_id='x3', category='pure_add', lane='f3tail',
                     target_file='dictionary/entries-jumps/lexical_units.txt',
                     exact_key='alpha two', anchor_or_target='alpha_s2'),
                dict(action_id='x3', category='pure_add', lane='f3tail',
                     target_file='dictionary/entries-jumps/lexical_units.txt',
                     exact_key='beta one', anchor_or_target='beta_s1')])

    def test_stock_dead_link_not_deleted_by_repair(self):
        write_records(self.project / 'entries-links' / 'collocation_links.txt', {
            'stock dead': '@@@LINK=nowhere card\n',
        })
        report = self.run_actions([
            dict(action_id='s4', category='pure_add', lane='f3tail',
                 target_file='dictionary/entries-jumps/lexical_units.txt',
                 exact_key='alpha two', anchor_or_target='alpha_s2')])
        self.assertIn('collocation_links.txt:stock dead -> nowhere card',
                      report['checks']['dead_links'])
        self.assertIn('stock dead', read_records(
            self.project / 'entries-links' / 'collocation_links.txt'))

    def test_new_card_stripkey_collision_dropped(self):
        # Stock link 'alpha uno' folds to alphauno; new card 'alpha-uno'
        # must be dropped, not delete the stock link.
        report = self.run_actions([
            dict(action_id='s5', category='pure_add', lane='f3tail',
                 target_file='dictionary/entries-jumps/lexical_units.txt',
                 exact_key='alpha-uno', anchor_or_target='alpha_s1')])
        self.assertEqual(report['executed'], 0)
        self.assertIn('alpha uno', self.links())
        self.assertNotIn('alpha-uno', self.jumps())

    def test_truncated_record_fail_fast(self):
        path = self.project / 'entries-jumps' / 'lexical_units.txt'
        original = path.read_bytes()
        for broken in (original + b'truncated\npartial body without terminator',
                       original + b'keyonly</>\n',
                       original + b'</>\n'):
            with self.subTest(broken=broken[-30:]):
                path.write_bytes(broken)
                with self.assertRaises(ValueError):
                    read_records(path)
                with self.assertRaises(ValueError):
                    plan(self.project, self.write_actions([]))
        path.write_bytes(original)

    def test_key_field_injection_fail_fast(self):
        base = dict(category='pure_add', lane='f3tail',
                    target_file='dictionary/entries-jumps/lexical_units.txt',
                    exact_key='alpha two', anchor_or_target='alpha_s2')
        cases = [
            dict(exact_key='evil\n@@@LINK=alpha'),
            dict(exact_key='evil</>\n@@@LINK=alpha'),
            dict(exact_key='@@@LINK=alpha'),
            dict(paired_key='old\n@@@LINK=alpha'),
            dict(paired_key='old</>'),
            dict(anchor_or_target='@@@LINK=beta one\n@@@LINK=alpha'),
            dict(anchor_or_target='@@@LINK=beta one</>'),
        ]
        before = self.snapshot_files()
        for index, override in enumerate(cases):
            with self.subTest(override=override):
                action = dict(base, action_id=f'inj{index}', **override)
                with self.assertRaises(ValueError):
                    self.run_actions([action])
        self.assertEqual(before, self.snapshot_files())

    def test_format_only_files_never_rewritten(self):
        # Links file: CRLF + reversed record order (format only).
        links_path = self.project / 'entries-links' / 'lexical_unit_links.txt'
        records = read_records(links_path)
        links_path.write_bytes(''.join(
            f'{k}\r\n{b.replace(chr(10), chr(13) + chr(10))}</>\r\n'
            for k, b in reversed(list(records.items()))).encode('utf-8'))
        # Jumps file: unsorted record order (format only).
        jumps_path = self.project / 'entries-jumps' / 'lexical_units.txt'
        jumps = read_records(jumps_path)
        jumps_path.write_text(''.join(
            f'{k}\n{b}</>\n' for k, b in reversed(list(jumps.items()))),
            encoding='utf-8')
        before = self.snapshot_files()
        outputs, report = plan(self.project, self.write_actions([]))
        self.assertEqual(outputs, {})
        self.assertEqual(report['changed_files'], [])
        # An action touching only the jumps file must not rewrite links.
        outputs, _report = plan(self.project, self.write_actions([
            dict(action_id='f1', category='pure_add', lane='f3tail',
                 target_file='dictionary/entries-jumps/lexical_units.txt',
                 exact_key='alpha two', anchor_or_target='alpha_s2')]))
        self.assertEqual(set(outputs), {jumps_path})
        self.assertEqual(links_path.read_bytes(), before[links_path])

    def test_atomic_write_rollback_and_mode(self):
        first = Path(self.tmp.name) / 'first.txt'
        second = Path(self.tmp.name) / 'second.txt'
        first.write_bytes(b'old one\n')
        second.write_bytes(b'old two\n')
        os.chmod(first, 0o640)
        expected_mode = stat.S_IMODE(first.stat().st_mode)
        if os.name != 'nt':
            self.assertEqual(expected_mode, 0o640)
        real_replace = os.replace
        calls = []

        def flaky_replace(src, dst):
            calls.append(dst)
            if len(calls) == 2:  # second data rename fails
                raise OSError('simulated rename failure')
            return real_replace(src, dst)

        with patch.object(apply_jump_actions.os, 'replace',
                          side_effect=flaky_replace):
            with self.assertRaises(OSError):
                write_outputs_atomic({first: b'new one\n',
                                      second: b'new two\n'})
        # Rolled back: no mixed old/new state, no temp leftovers.
        self.assertEqual(first.read_bytes(), b'old one\n')
        self.assertEqual(second.read_bytes(), b'old two\n')
        self.assertEqual(list(Path(self.tmp.name).glob('.*.tmp')), [])
        self.assertEqual(list(Path(self.tmp.name).glob('.*.bak')), [])
        # Successful write replaces both and preserves the file mode.
        write_outputs_atomic({first: b'new one\n', second: b'new two\n'})
        self.assertEqual(first.read_bytes(), b'new one\n')
        self.assertEqual(second.read_bytes(), b'new two\n')
        self.assertEqual(stat.S_IMODE(first.stat().st_mode), expected_mode)
        # Staging failure (missing directory) touches nothing.
        missing = Path(self.tmp.name) / 'nope' / 'third.txt'
        with self.assertRaises(OSError):
            write_outputs_atomic({first: b'newer\n', missing: b'x\n'})
        self.assertEqual(first.read_bytes(), b'new one\n')
        self.assertEqual(list(Path(self.tmp.name).glob('.*.tmp')), [])

    def test_non_drop_exception_is_fatal_and_writes_nothing(self):
        before = self.snapshot_files()
        actions = [
            dict(action_id='n1', category='pure_add', lane='f3tail',
                 target_file='dictionary/entries-jumps/lexical_units.txt',
                 exact_key='alpha two', anchor_or_target='alpha_s2'),
            dict(action_id='n2', category='pure_delete', lane='f3tail',
                 target_file='dictionary/entries-links/lexical_unit_links.txt',
                 exact_key='bad alias', anchor_or_target='beta_s1'),
        ]
        with patch.object(Executor, 'do_pure_delete',
                          side_effect=RuntimeError('boom')):
            outputs, report = plan(self.project, self.write_actions(actions))
            code, _stdout, cli_report, _path = self.run_cli(actions,
                                                            apply=True)
        self.assertEqual(outputs, {})
        self.assertEqual(report['results']['n2']['status'], 'fatal')
        self.assertIn('RuntimeError: boom',
                      report['results']['n2']['reason'])
        self.assertEqual([f['action_id'] for f in report['fatal_actions']],
                         ['n2'])
        # CLI: fatal report on disk, exit 1, data untouched (the pure_add
        # that simulated fine is not applied either).
        self.assertEqual(code, 1)
        self.assertEqual(cli_report['applied'], False)
        self.assertEqual([f['action_id']
                          for f in cli_report['fatal_actions']], ['n2'])
        self.assertEqual(before, self.snapshot_files())

    def test_main_malformed_input_still_writes_report(self):
        before = self.snapshot_files()
        code, stdout, report, _path = self.run_cli([
            dict(action_id='m1', category='pure_add', lane='f3tail',
                 target_file='dictionary/entries-jumps/lexical_units.txt',
                 exact_key='evil\n@@@LINK=alpha',
                 anchor_or_target='alpha_s2')], apply=True)
        self.assertEqual(code, 1)
        self.assertIn('fatal_error', json.loads(stdout))
        self.assertIn('record-format injection', report['fatal_error'])
        self.assertEqual(report['applied'], False)
        self.assertEqual(before, self.snapshot_files())

    def test_main_fatal_print_includes_sort_violations(self):
        jumps_path = self.project / 'entries-jumps' / 'lexical_units.txt'
        with open(jumps_path, 'a', encoding='utf-8') as stream:
            stream.write('Beta one\n' + card(
                row('beta', 'beta_s1', 'lexunit', 'Beta one')) + '</>\n')
        before = self.snapshot_files()
        code, stdout, report, _path = self.run_cli([], apply=True)
        self.assertEqual(code, 1)
        printed = json.loads(stdout)
        self.assertTrue(printed['fatal_checks']['sort_violations'])
        self.assertTrue(report['checks']['sort_violations'])
        self.assertEqual(report['applied'], False)
        self.assertEqual(before, self.snapshot_files())

    def test_main_apply_writes_report_after_data(self):
        actions = [
            dict(action_id='r1', category='pure_add', lane='f3tail',
                 target_file='dictionary/entries-jumps/lexical_units.txt',
                 exact_key='alpha two', anchor_or_target='alpha_s2')]
        report_path = Path(self.tmp.name) / 'report.json'
        real_write = apply_jump_actions.write_outputs_atomic
        report_existed_during_write = []

        def checking_write(outputs):
            report_existed_during_write.append(report_path.exists())
            return real_write(outputs)

        with patch.object(apply_jump_actions, 'write_outputs_atomic',
                          side_effect=checking_write):
            code, _stdout, report, _path = self.run_cli(actions, apply=True)
        self.assertEqual(code, 0)
        self.assertEqual(report_existed_during_write, [False])
        self.assertEqual(report['applied'], True)
        self.assertIn('alpha two', self.jumps())

    def test_snapshot_restore_rolls_back(self):
        state = State(self.project)
        executor = Executor(state, [])
        snapshot = executor._snapshot()
        del state.jumps['lexical_units.txt']['beta one']
        state.deleted_cause['beta one'] = 'test'
        executor._restore(snapshot)
        self.assertIn('beta one', state.jumps['lexical_units.txt'])
        self.assertNotIn('beta one', state.deleted_cause)


if __name__ == '__main__':
    unittest.main()
