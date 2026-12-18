#!/usr/bin/env python3
"""Summarize adjudicated usability observations, using only the standard library."""
import argparse
import csv
import math
import statistics
from collections import Counter, defaultdict

FIELDS = 'attempt_id task variant cohort outcome actions elapsed_s blocked_s incident'.split()
RESULTS = dict(success='独立正确', assisted='协助', wrong='错结果', abandon='放弃', timeout='超时', failed='其他失败')


def seconds(value, field):
    try:
        x = float(value)
    except ValueError:
        raise ValueError(field + ' 需要填写秒数') from None
    if not math.isfinite(x) or x < 0:
        raise ValueError(field + ' 需要有限非负值')
    return x


def read(stream):
    rows = csv.DictReader(stream, strict=True)
    if sorted(rows.fieldnames or []) != sorted(FIELDS):
        raise ValueError('列名应为 ' + ','.join(FIELDS))
    groups, seen = defaultdict(list), set()
    for row in rows:
        try:
            if None in row or None in row.values():
                raise ValueError('列数不匹配')
            r = {k: v.strip() for k, v in row.items()}
            if not all(r[k] for k in FIELDS[:4]):
                raise ValueError('编号、任务、方案和人群不能为空')
            if r['attempt_id'] in seen:
                raise ValueError('重复尝试编号')
            seen.add(r['attempt_id'])
            if r['outcome'] not in RESULTS or r['incident'] not in ('', '0', '1'):
                raise ValueError('结果或风险标志无效')
            if not r['actions'].isascii() or not r['actions'].isdecimal():
                raise ValueError('动作数需要非负整数')
            r['actions'] = int(r['actions'])
            r['elapsed_s'] = seconds(r['elapsed_s'], 'elapsed_s')
            r['blocked_s'] = seconds(r['blocked_s'], 'blocked_s') if r['blocked_s'] else None
            if r['blocked_s'] is not None and r['blocked_s'] > r['elapsed_s']:
                raise ValueError('阻塞时间超过总时长')
            groups[(r['task'], r['variant'], r['cohort'])].append(r)
        except ValueError as exc:
            raise ValueError(f'第 {rows.line_num} 行，{exc}') from None
    if not groups:
        raise ValueError('无记录，请先填入已判定的尝试')
    return groups


def summary(values):
    if not values:
        return '无样本'
    text = f'中位 {statistics.median(values):g} (n={len(values)})'
    if len(values) >= 10:
        text += f'  P90 {sorted(values)[math.ceil(.9 * len(values))-1]:g}'
    return text


def report(groups):
    for key, rows in sorted(groups.items()):
        counts = Counter(r['outcome'] for r in rows)
        ok = [r for r in rows if r['outcome'] == 'success']
        flags = [r['incident'] for r in rows if r['incident']]
        yield ' / '.join(key)
        yield f'  独立完成率 {len(ok)}/{len(rows)} ({len(ok)/len(rows):.1%})  ' + '  '.join(
            f'{label} {counts[code]}' for code, label in RESULTS.items() if code != 'success')
        for name, label in [('actions','动作数'), ('elapsed_s','耗时(秒)'), ('blocked_s','阻塞(秒)')]:
            yield '  独立成功 · ' + label + ' ' + summary([r[name] for r in ok if r[name] is not None])
        yield '  其余尝试 · 耗时(秒) ' + summary([r['elapsed_s'] for r in rows if r['outcome'] != 'success'])
        yield f"  风险 {flags.count('1')}/{len(flags)} 已核实尝试，未核实 {len(rows)-len(flags)}" if flags else '  风险未核实'


if __name__ == '__main__':
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('csv_file')
    args = parser.parse_args()
    try:
        with open(args.csv_file, encoding='utf-8-sig', newline='') as f:
            print('\n'.join(report(read(f))))
    except (ValueError, csv.Error, OSError) as err:
        parser.error(str(err))
