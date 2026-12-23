from pathlib import Path
from datetime import date
from collections import Counter
import json, threading
from http.server import ThreadingHTTPServer, SimpleHTTPRequestHandler
from functools import partial
from playwright.sync_api import sync_playwright

root = Path(__file__).parent
weeks = json.loads((root / 'schedule.json').read_text(encoding='utf-8'))
topics = json.loads((root / 'topics.json').read_text(encoding='utf-8'))
assert len(topics) == 10
assert [p['title'] for w in weeks for p in w['posts']] == [t['title'] for t in topics[:8]]
assert all(t['publishDate'] is None for t in topics[8:])
for i, w in enumerate(weeks):
    assert Counter(p['format'] for p in w['posts']) == {'post': 2, 'cards': 1, 'reels': 1}
    assert [date.fromisoformat(p['publishDate']).weekday() for p in w['posts']] == [0, 2, 3, 6]
    for p in w['posts']:
        assert p['authorDeadline'] < p['editorDeadline'] < p['publishDate']
        assert p['authorText'] and p['fallbackText'] and p['links']
assert len({p['id'] for w in weeks for p in w['posts']}) == 8

class QuietHandler(SimpleHTTPRequestHandler):
    def log_message(self, *args): pass

server = ThreadingHTTPServer(('127.0.0.1', 0), partial(QuietHandler, directory=str(root)))
threading.Thread(target=server.serve_forever, daemon=True).start()
url = f'http://127.0.0.1:{server.server_port}/index.html'
errors = []
with sync_playwright() as pw:
    browser = pw.chromium.launch(channel='chrome', headless=True)
    page = browser.new_page(viewport={'width': 1440, 'height': 1000}, device_scale_factor=1)
    page.on('pageerror', lambda e: errors.append(str(e)))
    page.route('https://twiglles-ai-yadisk.netlify.app/**', lambda r: r.fulfill(json={'ok': True, 'states': {}, 'posts': []}))
    page.goto(url, wait_until='domcontentloaded')
    page.wait_for_selector('.post-column')
    page.add_style_tag(content='*, *::before, *::after { animation: none !important; transition: none !important; }')
    for week in range(2):
        page.evaluate(f'setWeek({week})')
        assert page.locator('.post-column').count() == 4
        assert page.locator('.mod-label', has_text='Текст поста').count() == 2
        assert page.locator('#weekGrid input[accept="image/png,image/jpeg,image/webp"]').count() == 3
        assert len(page.locator('.neu-textarea').all_text_contents()) == 4
        page.locator('.post-column').last.scroll_into_view_if_needed()
        assert page.locator('.post-column').last.is_visible()
        assert page.evaluate('document.documentElement.scrollWidth <= window.innerWidth')
    page.evaluate('setWeek(0)')
    page.locator('#weekGrid').evaluate('(el) => el.scrollTop = 0')
    page.screenshot(path=str(root / 'preview-desktop.png'), full_page=True)
    assert page.locator('.post-column').evaluate_all('(els)=>els[0].getBoundingClientRect().bottom < els[2].getBoundingClientRect().top')
    page.locator('#topicsButton').click()
    assert page.locator('.topics-catalog h3').all_text_contents() == [t['title'] for t in topics]
    page.locator('.topics-catalog li').last.scroll_into_view_if_needed()
    assert 'Резерв' in page.locator('.topics-catalog li').last.inner_text()
    page.screenshot(path=str(root / 'preview-topics.png'), full_page=True)
    page.keyboard.press('Escape')
    assert 'open' not in page.locator('#topicsModal').get_attribute('class')
    page.locator('.secret-btn').first.click()
    assert page.locator('#emTitle').inner_text() == 'Резерв · P.01 (Пост)'
    page.evaluate('document.getElementById("emModal").classList.remove("open")')
    page.set_viewport_size({'width': 390, 'height': 844})
    page.screenshot(path=str(root / 'preview-mobile.png'), full_page=True)
    assert page.evaluate('document.documentElement.scrollWidth <= window.innerWidth')
    page.locator('#topicsButton').click()
    page.locator('.topics-catalog li').last.scroll_into_view_if_needed()
    assert page.locator('.topics-catalog li').last.is_visible()
    assert page.evaluate('document.documentElement.scrollWidth <= window.innerWidth')
    page.locator('#closeTopicsButton').click()
    page.evaluate('updateAuthorText("user-topic-01", "Проверочный черновик")')
    page.reload(wait_until='domcontentloaded')
    assert page.locator('.neu-textarea').first.input_value() == 'Проверочный черновик'
    # Old selections remain archived; none may replace the user's new topics.
    page.evaluate('''() => {
      localStorage.removeItem(STORAGE_KEY);
      localStorage.setItem('twiglles_minimal_weekly_plan_v5_launch_dec28', JSON.stringify([{posts:[
        {id:'launch-p-01',title:'Прежняя тема',authorText:'Прежний текст',editorDeadline:'2026-12-23'}
      ]}]));
    }''')
    page.reload(wait_until='domcontentloaded')
    assert page.evaluate('weeks[0].posts[0].title') == topics[0]['title']
    assert page.evaluate('weeks[0].posts[0].authorText') != 'Прежний текст'
    assert page.evaluate('weeks[0].posts[2].editorDeadline') == '2026-12-30'
    assert page.evaluate("localStorage.getItem('twiglles_minimal_weekly_plan_v5_launch_dec28') !== null")
    page.route('https://twiglles-ai-yadisk.netlify.app/api/yadisk-proxy', lambda r: r.fulfill(json={'ok':True,'states':{'w1-cards':{'authorText':'Текст из общей доски','editorDeadline':'2026-12-23'}}}))
    page.evaluate('loadSharedBoard()')
    assert page.evaluate('weeks[0].posts[2].authorText') != 'Текст из общей доски'
    assert page.evaluate('weeks[0].posts[2].editorDeadline') == '2026-12-30'
    assert not errors, errors
    browser.close()
server.shutdown()
print('PASS: all 10 exact titles, 8 calendar slots + 2 reserves, cadence, deadlines, desktop/mobile, catalog, persistence and isolation from old local/cloud drafts; no JS errors.')
