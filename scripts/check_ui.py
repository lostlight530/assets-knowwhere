"""Optional local browser rendering; requires caller-installed Playwright and Chromium.
No network: exact generated HTML + stylesheet inlined for rendering. Link targets
are independently checked by the standard-library test suite, not navigation here.
"""
import argparse
import json
from pathlib import Path

ROOT=Path(__file__).resolve().parents[1]

def check(output, chromium):
    from playwright.sync_api import sync_playwright
    root=ROOT/'docs'; output=Path(output);output.mkdir(parents=True,exist_ok=False)
    css=(root/'site.css').read_text(encoding='utf-8'); results=[]
    with sync_playwright() as p:
        browser=p.chromium.launch(executable_path=chromium,headless=True)
        for w,height,theme in [(1440,960,'light'),(375,812,'light'),(1440,960,'dark')]:
            page=browser.new_page(viewport={'width':w,'height':height},color_scheme=theme,device_scale_factor=1)
            page.route('**/*',lambda route:route.abort());errors=[];page.on('pageerror',lambda exc:errors.append(str(exc)))
            for f in sorted(root.rglob('*.html')):
                html=f.read_text(encoding='utf-8').replace('<link rel="stylesheet" href="../site.css">','<style>'+css+'</style>').replace('<link rel="stylesheet" href="site.css">','<style>'+css+'</style>')
                page.set_content(html);page.evaluate('window.scrollTo(0,0);document.activeElement.blur()');page.locator('h1').wait_for();page.evaluate('document.fonts.ready');page.keyboard.press('Tab');focus=page.evaluate('document.activeElement.classList.contains("skip")')
                data=page.evaluate('''() => ({width:document.documentElement.scrollWidth, viewport:innerWidth, main:document.querySelectorAll('main').length, h1:document.querySelectorAll('h1').length, current:document.querySelectorAll('[aria-current=page]').length, lang:document.documentElement.lang, css:!!document.styleSheets.length, heading:document.querySelector('h1').innerText})''')
                if not (data['width']<=w and data['main']==data['h1']==data['current']==1 and focus and data['css']):raise ValueError(f'Render failure: {f.name}, {data}')
                results.append({'page':str(f.relative_to(root)),'viewport':w,'theme':theme,'keyboard_skip_focus':focus,**data});page.evaluate('document.activeElement.blur();window.scrollTo(0,0)')
                if (f.name=='index.html' or (f.parent.name=='zh' and f.name in ('geo.html','architecture.html','knowhere.html','evidence.html'))) and (theme=='light' or f.name=='index.html'):
                    page.screenshot(path=str(output/f'{"zh" if f.parent.name=="zh" else "en"}-{f.stem}-{w}-{theme}.png'),full_page=True)
            if errors:raise ValueError(errors)
            page.close()
        browser.close()
    receipt={'status':'PASS','render_checks':len(results),'navigation_roundtrip':'NOT_EXECUTED; static link tests separate','scope':'local Chromium set_content with exact stylesheet inlined; external requests blocked; not WCAG certification','results':results}
    (output/'browser-check.json').write_text(json.dumps(receipt,ensure_ascii=False,indent=2)+'\n',encoding='utf-8');return receipt
if __name__=='__main__':
    parser=argparse.ArgumentParser(description=__doc__);parser.add_argument('--output',required=True);parser.add_argument('--chromium',required=True);args=parser.parse_args();print(check(args.output,args.chromium)['render_checks'],'render checks')
