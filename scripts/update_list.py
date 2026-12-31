#!/usr/bin/env python3
"""index.html の一覧に、まだ載っていない公開中の作品を足す。

  python3 scripts/update_list.py          # gh コマンドで GitHub から読む

毎日 .github/workflows/list.yml が流す。
足した行には data-auto が付き、流すたびに GitHub の今の内容で作り直す。data-auto の無い行（手で書いた行）には触らない。
一覧の URL から、Google に渡すサイトマップ（sitemap.xml）も作り直す。
"""
import html, json, pathlib, re, subprocess

PAGE = pathlib.Path(__file__).resolve().parents[1] / 'index.html'
SITEMAP = PAGE.with_name('sitemap.xml')
OWNERS = ['torifo', 'torifonium']

# このトピックが付いたものは載せない。デザインと動きの習作は design showroom に、自分の紹介ページは下のリンクにまとまっている
SKIP = {'design-study', 'portfolio', 'profile', 'business-card', 'index-page', 'unlisted'}

# 路線。上から順に見て、最初にトピックが当たった路線に入れる。どれにも当たらなければ「書く・作る」
ROUTES = [
    ('play', {'game', 'browser-game', 'board-game', 'card-game', 'puzzle-game', 'simulation', 'flight', 'fireworks', 'scroll-animation', 'entertainment', 'humor'}),
    ('life', {'travel', 'tracking', 'reservation', 'schedule', 'time-management', 'interior-design', 'public-transport', 'transportation', 'calendar', 'food'}),
    ('learn', {'learning', 'teaching', 'educational', 'reference', 'dictionary', 'encyclopedia', 'glossary', 'dialect', 'dataset', 'quiz'}),
    ('make', set()),
]
JA = re.compile(r'[ぁ-んァ-ヶ一-龠]')
AUTO = re.compile(r'\n *<li data-auto>.*?</li>')


def gh(path, *args):
    return subprocess.run(['gh', 'api', path, *args], check=True, capture_output=True, text=True).stdout


def readme_of(repo):
    try:
        return gh(f'repos/{repo["full_name"]}/readme', '-H', 'Accept: application/vnd.github.raw')
    except subprocess.CalledProcessError as e:
        if 'HTTP 404' in e.stderr:   # README が無い
            return ''
        raise


def repos():
    """公開リポジトリを全部読む。1 件でも欠けていたら止める（欠けたまま書くと、足した行が消える）"""
    q = ' '.join(f'user:{o}' for o in OWNERS) + ' is:public fork:false archived:false'
    found, total = {}, None
    for page in range(1, 11):
        d = json.loads(gh('search/repositories', '-X', 'GET', '-f', f'q={q}', '-f', 'per_page=100', '-f', f'page={page}'))
        assert not d['incomplete_results'], 'GitHub の検索が途中で切れた'
        total = d['total_count']
        found.update({r['full_name']: r for r in d['items']})
        if len(found) >= total or not d['items']:
            break
    assert found and len(found) == total, f'{total} 件のうち {len(found)} 件しか読めない'
    return sorted(found.values(), key=lambda r: r['created_at'])


def key(url):
    return re.sub(r'^https?://', '', url).split('#')[0].rstrip('/').lower()


def route(topics):
    return next((name for name, words in ROUTES if words & set(topics)), 'make')


def first_sentence(text):
    text = re.sub(r'\[([^\]]*)\]\([^)]*\)|[*`]', r'\1', text)         # Markdown の飾り
    text = re.split(r'(?<=。)|\s/\s', text.strip())[0]
    text = re.sub(r'\s*[(（][^()（）]*[)）]\s*(?=。?$)', '', text).rstrip('。')   # 末尾の（技術名）
    return text + '。' if JA.search(text) else text


def describe(readme, repo):
    """作品名と 1 行の説明。名前は README の題、説明は 題のうしろ → GitHub の説明 → README の最初の段落 の順に、日本語のものを使う"""
    lines = [l.strip() for l in readme.split('```')[0].splitlines()]   # コードの中の # を題と間違えない
    title = next((l[2:] for l in lines if l.startswith('# ')), repo['name'])
    name, sep, rest = re.match(r'(.+?)(?:(\s[-–—/]\s)(.+))?$', title).groups(default='')
    about = re.sub(r'^\S.{0,30}?\s[—–]\s', '', repo['description'] or '')   # 「作品名 — 説明」の作品名
    body = lines[lines.index('# ' + title) + 1:] if '# ' + title in lines else lines
    para = next((l for l in body if JA.search(l) and not re.match(r'[<#|>!\[-]', l)), '')
    name = re.sub(rf'\s*[(（]{re.escape(repo["name"])}[)）]$', '', name)   # 「作品名(リポジトリ名)」のかっこ
    texts = [rest if '/' not in sep else '', about, para]
    what = next((t for t in texts if JA.search(t)), about)
    return name.strip(), first_sentence(what)


def row(url, name, what):
    text = re.sub(r'(\d) (?=\S)', '\\1&nbsp;', html.escape(what, quote=False))   # 数字と単位を行で分けない
    return f'\n      <li data-auto><a href="{html.escape(url)}"><span class="name">{html.escape(name, quote=False)}</span><span class="what">{text}</span></a></li>'


def sitemap(page):
    """一覧のうち、Search Console で持ち主を確認する 2 つのドメインの作品だけを載せる（確認していないサイトの URL は、Google が受け取らない）"""
    links = (html.unescape(u).split('#')[0] for u in re.findall(r'<a [^>]*href="(https://[^"]+)"', page))
    urls = dict.fromkeys(['https://torifo.github.io/', *(u for u in links if re.match(r'https://(torifo\.github\.io|([\w-]+\.)*riumu\.net)/', u))])
    rows = ''.join(f'  <url><loc>{html.escape(u)}</loc></url>\n' for u in urls)
    return f'<?xml version="1.0" encoding="UTF-8"?>\n<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9">\n{rows}</urlset>\n'


def main():
    page = AUTO.sub('', PAGE.read_text(encoding='utf-8'))
    listed = {key(u) for u in re.findall(r'href="(https?://[^"]+)"', page)}
    for r in repos():
        url = r['homepage'] or ''
        # 「〜.github.io」は作品ではなく、作品への入口のページ
        if not url.startswith('https://') or key(url) in listed or SKIP & set(r['topics']) or r['name'].endswith('.github.io'):
            continue
        readme = readme_of(r)
        if re.search(r'🚧|開発中', '\n'.join(readme.splitlines()[:12])):
            print(f'開発中なので載せない: {r["full_name"]}')
            continue
        line, (name, what) = route(r['topics']), describe(readme, r)
        page, n = re.subn(rf'(<section class="{line}".*?)(\n    </ul>)', lambda m: m[1] + row(url, name, what) + m[2], page, count=1, flags=re.S)
        assert n == 1, f'路線 {line} が index.html に見つからない'
        listed.add(key(url))
        print(f'足した: {line} | {name} | {what} | {url}')
    PAGE.write_text(page, encoding='utf-8')
    SITEMAP.write_text(sitemap(page), encoding='utf-8')


if __name__ == '__main__':
    main()
