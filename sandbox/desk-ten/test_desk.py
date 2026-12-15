"""Run with Python, Pillow, Playwright and Chromium installed."""
from pathlib import Path
import tempfile, os
from PIL import Image
from playwright.sync_api import sync_playwright

base = Path(__file__).with_name('index.html').resolve().as_uri()
with tempfile.TemporaryDirectory() as folder, sync_playwright() as pw:
    tmp = Path(folder)
    errors = []
    def launch():
        global browser, page
        browser = pw.chromium.launch(executable_path=os.getenv('CHROMIUM'))
        page = browser.new_page()
        page.on("pageerror", lambda error: errors.append(str(error)))
        page.on("request", lambda req: errors.append(req.url) if req.url.startswith('http') else None)
        page.goto(base)
    def tool(key):
        page.click('nav a[href="#'+key+'"]')
        page.wait_for_selector('a[aria-current][href="#'+key+'"]')
    def run():
        page.click('#run')
        page.wait_for_selector('#run:enabled')
        return page.inner_text('#status') + ' ' + page.inner_text('#out')
    def download(i=0):
        with page.expect_download() as info:
            page.locator('a[download]').nth(i).click()
        dest = tmp / info.value.suggested_filename
        info.value.save_as(dest)
        return dest
    launch()
    page.click('#sample')
    assert '2 links · 1 duplicates · 1 invalid' in run()
    backup = download()
    browser.close()
    launch()
    page.set_input_files('#import',backup)
    page.wait_for_function("document.querySelector('#a').value.length>0")
    assert '2 links · 0 duplicates' in run()
    assert page.locator('#out a[target]').nth(1).get_attribute('href')=='https://example.com/docs'
    page.fill('#a','javascript:alert(1)\nhttps://foo:pass@example.org')
    assert 'No valid' in run()
    tool('json')
    page.fill('#a','{"a/b":[false]}')
    page.fill('#pointer','/a~1b/0')
    assert 'false' in run()
    page.fill('#pointer','/constructor')
    assert 'Missing' in run()
    tool('resize')
    a,b,c = [tmp / (x+'.png') for x in 'abc']
    im=Image.new('RGB',(400,200),'white')
    im.save(a)
    im.putpixel((0,0),(255,0,0))
    im.save(b)
    Image.new('RGB',(20,20),'white').save(c)
    page.set_input_files('#pics',[a,c])
    page.fill('#width','200')
    assert '200 × 100' in run()
    assert Image.open(download()).size==(200,100)
    assert Image.open(download(1)).size==(20,20)
    tool('csv')
    page.fill('#a','id,name\n1,"a,b\nc"\n1,d\n,e\n,f')
    assert '1 removed · 3 retained' in run()
    assert 'a,b\nc' in download().read_text()
    page.fill('#a','id,x\n1,"oops')
    assert 'Check quotes' in run()
    tool('twins')
    files=[dict(name=n,mimeType='text/plain',buffer=v) for n,v in [('A.txt',b'abc'),('B.txt',b'abc'),('C.txt',b'abd')]]
    page.set_input_files('#files',files)
    result=run()
    assert 'A.txt' in result and 'B.txt' in result and 'C.txt' not in result
    tool('mask')
    page.set_input_files('#pic',a)
    page.wait_for_selector('#mask:visible')
    def draw():
        box=page.locator('#mask').bounding_box()
        page.mouse.move(box['x']+10,box['y']+10)
        page.mouse.down()
        page.mouse.move(box['x']+90,box['y']+90)
        page.mouse.up()
    draw()
    page.click('#undo')
    assert 'Draw at least' in run()
    draw()
    assert 'covered.png' in run()
    covered=Image.open(download()).convert('RGB')
    assert covered.getpixel((50,50))==(0,0,0) and covered.getpixel((100,100))==(255,255,255)
    tool('diff')
    page.click('#sample')
    assert '+ Specify' in run() and '- Test' not in page.inner_text('#out')
    tool('srt')
    page.click('#sample')
    assert '00:01:00,300' in run()
    page.fill('#offset','-60000')
    assert 'Invalid shifted' in run()
    tool('contrast')
    page.fill('#fg','#000000')
    page.fill('#bg','#ffffff')
    assert '21.000:1' in run()
    page.fill('#fg','#ffffff')
    assert 'AA large fail' in run()
    tool('pixels')
    page.set_input_files('#left',a)
    page.set_input_files('#right',a)
    assert '0 of 80000' in run()
    page.set_input_files('#right',b)
    assert '1 of 80000' in run()
    assert Image.open(download()).convert('RGB').getpixel((0,0))==(240,0,96)
    page.set_input_files('#right',c)
    assert 'must match' in run()
    page.set_viewport_size(dict(width=375,height=812))
    for item in page.locator('nav a').all():
        item.click()
        assert page.evaluate('document.documentElement.scrollWidth<=innerWidth')
    assert not errors,errors
    browser.close()
    print('PASS · 10 tools, cold restore, output files, mobile width, no HTTP requests')
