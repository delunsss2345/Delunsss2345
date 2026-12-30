"""Refresh the dashboard from public PRs outside the profile owner's repositories."""
from collections import Counter
from datetime import datetime, timezone, date, timedelta
from html import escape
from pathlib import Path
import json
import re
import subprocess
import xml.etree.ElementTree as ET

SEARCH = """query($q:String!, $cursor:String) {
  search(query:$q, type:ISSUE, first:100, after:$cursor) {
    issueCount pageInfo {endCursor hasNextPage}
    nodes {... on PullRequest {title url mergedAt repository {
      nameWithOwner isPrivate primaryLanguage {name}
    }}}
  }
}"""
TODAY = datetime.now(timezone.utc).date()


def fetch(start, end):
    query = ('is:pr author:delunsss2345 is:merged is:public -user:delunsss2345 '
             f'merged:{start}..{end}')
    cursor = []
    rows = []
    while True:
        result = subprocess.check_output([
            'gh', 'api', 'graphql', '-f', 'query=' + SEARCH, '-f', 'q=' + query, *cursor])
        page = json.loads(result)['data']['search']
        if page['issueCount'] > 1000:
            if start == end:
                raise ValueError('Search limit reached')
            mid = start + (end - start) // 2
            return fetch(start, mid) + fetch(mid + timedelta(days=1), end)
        for pr in page['nodes']:
            repo = pr['repository']
            if repo['isPrivate'] or repo['nameWithOwner'].lower().startswith('delunsss2345/'):
                raise ValueError('Unexpected repository')
            rows.append((pr['title'], pr['url'], pr['mergedAt'],
                         (repo['primaryLanguage'] or {}).get('name')))
        if not page['pageInfo']['hasNextPage']:
            if len(rows) != page['issueCount']:
                raise ValueError('Incomplete search')
            return rows
        cursor = ['-f', 'cursor=' + page['pageInfo']['endCursor']]


def skyline(rows):
    dates = Counter(row[2][:10] for row in rows)
    repos = {row[1].split('/pull/')[0] for row in rows}
    langs = Counter(row[3] for row in rows if row[3])
    language = langs.most_common(1)[0][0] if langs else '—'
    parts = ['<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 1080 252" width="1080" height="252">',
             '<style>text{font:16px monospace;fill:#bbc8d6}.n{font:bold 55px Arial,sans-serif;fill:#fff4df}'
             '@media(prefers-reduced-motion:reduce){.rise{animation:none!important}.roll{display:none}.n:not(.roll){opacity:1!important}}'
             '@keyframes grow{from{transform:scaleY(.02)}to{transform:scaleY(1)}}</style>',
             '<rect width="1080" height="252" rx="10" fill="#100b0f"/>',
             '<text x="34" y="40" style="fill:#ff596a">PUBLIC MERGES</text>',
             f'<text x="1044" y="40" text-anchor="end">{TODAY} UTC</text>']
    for x, label, value in [(34,'Merged PRs',len(rows)),(201,'Repos',len(repos)),(335,'Top language',language)]:
        if isinstance(value, int):
            steps = min(value, 12)
            for i in range(steps):
                number = round(i * value / steps)
                parts.append(f'<text x="{x}" y="148" opacity="0" class="n roll">{number}'
                             f'<set attributeName="opacity" to="1" begin="{i*.6/steps:.3f}s" '
                             f'dur="{.6/steps:.3f}s"/></text>')
        delay = '<set attributeName="opacity" to="0" dur=".6s"/>' if isinstance(value, int) else ''
        parts.append(f'<text x="{x}" y="148" class="n">{escape(str(value))}{delay}</text>'
                     f'<text x="{x}" y="185">{label}</text>')
    parts.append('<path d="M527 32V222" stroke="#354052"/><text x="562" y="40">DAILY MERGES · 14 DAYS</text>')
    for i in range(14):
        day = TODAY - timedelta(days=13-i)
        n = dates[day.isoformat()]
        h = min(108, round(12*n**.5)) if n else 3
        front,side,roof = ('#ff263e','#94132b','#ff9298') if n else ('#35404d','#212c3c','#526070')
        parts.append(f'<g transform="translate({564+i*35} 196)"><title>{day} · {n} merges</title>'
                     f'<g class="rise" style="animation:grow .55s {i*.035:.3f}s backwards">'
                     f'<path fill="{front}" d="M0 0h19v-{h}H0Z"/>'
                     f'<path fill="{side}" d="M19 0l9 -6v-{h}l-9 6Z"/>'
                     f'<path fill="{roof}" d="M0 -{h}l9 -6h19l-9 6Z"/>')
        for y in range(8,h-2,10):
            parts.append(f'<path d="M4 -{y}h4m3 0h4" stroke="#ffebcd" stroke-width="3"/>')
        parts.append('</g>')
        if n:
            parts.append(f'<text x="13" y="-{h+13}" text-anchor="middle">{n}</text>')
        parts.append(f'<text x="13" y="28" text-anchor="middle">{day:%d}</text></g>')
    return ''.join(parts) + '</svg>'


def publish(rows):
    if not rows or len({r[1] for r in rows}) != len(rows):
        raise ValueError('Empty or duplicate results')
    svg = skyline(rows)
    ET.fromstring(svg)
    recent = ['| Pull request | Change | Merged (UTC) |', '| --- | --- | --- |']
    for title, url, merged, _ in sorted(rows, key=lambda r:(r[2], r[1]), reverse=True)[:5]:
        if not re.fullmatch(r'https://github.com/[\w.-]+/[\w.-]+/pull/\d+', url):
            raise ValueError('Unexpected PR URL')
        owner, repo, _, number = url.split('/')[-4:]
        title = ' '.join(title.split())
        clean = ''.join(c if c.isalnum() or c == ' ' else f'&#{ord(c)};' for c in title)
        recent.append(f'| [{owner}/{repo}#{number}]({url}) | {clean} | {merged[:10]} |')
    md = Path('README.md')
    before, tail = md.read_text().split('<!-- merges -->')
    _, after = tail.split('<!-- /merges -->')
    md.write_text(before + '<!-- merges -->\n\n' + '\n'.join(recent) + '\n\n<!-- /merges -->' + after)
    Path('assets/contributions.svg').write_text(svg)


if __name__ == '__main__':
    publish(fetch(date(2008, 1, 1), TODAY))
