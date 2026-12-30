"""ttt.json 검사: python3 check.py (오류가 있으면 올리지 않는다)"""
import json, re
d = json.load(open('ttt.json', encoding='utf8'))
I = d['items']
assert len(I) >= 195, '항목이 줄었습니다'
assert len({x['id'] for x in I}) == len(I), 'id 중복'
assert len({(x['k'], x['n']) for x in I}) == len(I), '번호 중복'
for x in I:
    assert set(x) == {'id', 'k', 'n', 't', 'd'} and all(isinstance(v, str) and v.strip() for v in x.values()), x
    assert x['k'] in ('main', 'special', 'icecon', 'etc') and re.fullmatch(r'[nsiek]\d+', x['id']), x
    assert re.fullmatch(r'20\d\d\.(0[1-9]|1[0-2])\.(0[1-9]|[12]\d|3[01])', x['d']), x
main = [x for x in I if x['k'] == 'main']
assert [x['id'] for x in main] == ['n%d' % i for i in range(1, len(main) + 1)], '정규 번호가 이어지지 않습니다'
assert all(int(x['n']) == i for i, x in enumerate(main, 1))
assert set(d['posters']) <= {x['id'] for x in I}
print('OK', len(I), '마지막 정규', main[-1]['n'], main[-1]['t'])
