"""Render and check the silent Sit With Them short. Run from this folder."""
from pathlib import Path
import subprocess as sp
import re

from PIL import Image, ImageDraw, ImageChops, ImageStat
from imageio_ffmpeg import get_ffmpeg_exe

FPS = 24
W, H = 1080, 1920
INK, PAPER, MINT, SUN = '#11263c', '#fff6df', '#63e3c3', '#ffb766'
# Duration, illustration, first thought, highlighted thought. Slashes mark line breaks.
cards = [
    (4, 'talk', '"Can I play/Roblox?"', '"Show me/which game."'),
    (5, 'check', 'Whose account/is signed in?', 'Check the age/on it together.'),
    (5, 'talk', 'Under nine?', "Don't assume/chat is off./Check together."),
    (6, 'switch', 'On your linked/parent account,/open Settings.', 'Choose/Parental controls,/then your child.'),
    (5, 'switch', 'Under Settings/you manage,', 'look for/Communication.'),
    (6, 'check', 'Options vary./If shown, check', 'Experience chat/and Direct chat/separately.'),
    (5, 'talk', 'Look for Gameplay/coordination too.', 'It covers/preset phrases.'),
    (5, 'talk', 'Sit through/a round.', '"Who can join?/Are you on a/call as well?"'),
    (6, 'heart', '"If something/feels odd,/come and get me.', 'You won\'t be in/trouble for/telling me."'),
    (4, 'heart', 'More help/for families', 'KidsBeforeClicks.au'),
]
# Original stroke lettering. Each pair is x,y on a 4 by 6 grid.
paths = dict(zip('ABCDEFGHIJKLMNOPQRSTUVWXYZ', [
    '0602204246 0343','06003041423303 3344453606','4130100105163645',
    '06002041452606','40000646 0333','400006 0333','41301001051636454323',
    '0006 4046 0343','002040 2026 0646','004045361605','0006 400346',
    '000646','0600234046','06004640','103041453616050110','06003041423303',
    '103041453616050110 2446','06003041423303 2346','413010010213334445361605',
    '0040 2026','000516364540','0003264340','0006234640','0046 4006',
    '002340 2326','00400646'
], strict=True))
paths.update({'?':'01103041422324 26', '.':'26', ',':'2517', "'":'2021',
              '"':'1011 3031', ' ':''})
advance = lambda c: 3 if c in " .,'" else 6


def line(img, words, y, size, colour):
    units = sum(map(advance, words.upper())) - 2
    assert units * size < 875, words
    pen = ImageDraw.Draw(img)
    x = (W - units * size) / 2
    radius = size * .43
    for c in words.upper():
        for stroke in paths[c].split():
            points = [(round(2*(x+(int(a)-(1.5 if c in ".,'" else 0))*size)),
                       round(2*(y+(int(b)-3)*size))) for a,b in zip(stroke[::2], stroke[1::2])]
            pen.line(points, fill=colour, width=round(4*radius))
            for u,v in points:
                r = round(2*radius)
                pen.ellipse((u-r,v-r,u+r,v+r), colour)
        x += size * advance(c)


def card(index, kind, top, bottom):
    dark = index % 2 == 0
    bg, fg, accent = (INK, PAPER, MINT) if dark else (PAPER, INK, '#00635c')
    img = Image.new('RGB', (2*W, 2*H), bg)
    line(img, 'Sit with them', 219, 6.7, fg)
    groups = [s.split('/') for s in (top, bottom)]
    y = 1090 - (sum(map(len, groups))-1)*59 - 35
    for lines, colour in zip(groups, (fg, accent)):
        size = min(14, 860/max(sum(map(advance, s.upper()))-2 for s in lines))
        assert size >= 7.5
        for words in lines:
            line(img, words, y, size, colour)
            y += 118
        y += 70
    assert y - 188 < 1460
    pen = ImageDraw.Draw(img)
    for i in range(len(cards)):
        x = 490 + i*120
        pen.rounded_rectangle((x,3090,x+92,3110), 10, accent if i <= index else fg)
    return img.resize((W,H), Image.Resampling.LANCZOS)


def badge(kind):
    img = Image.new('RGBA', (800,800))
    p = ImageDraw.Draw(img)
    p.ellipse((20,20,780,780), SUN)
    if kind == 'talk':
        p.polygon([(260,500),(260,640),(430,500)], INK)
        p.rounded_rectangle((135,210,665,550),110,INK)
        for x in (270,400,530):
            p.ellipse((x-32,348,x+32,412),MINT)
    elif kind == 'switch':
        for y,x in [(300,300),(500,500)]:
            p.rounded_rectangle((150,y-20,650,y+20),20,INK)
            p.ellipse((x-80,y-80,x+80,y+80),MINT,INK,25)
    elif kind == 'heart':
        for x in (285,515):
            p.ellipse((x-155,195,x+155,505),INK)
        p.polygon([(168,452),(400,662),(632,452),(400,345)],INK)
    else:
        p.rounded_rectangle((170,170,630,630),90,INK)
        p.line([(250,400),(355,505),(555,280)],MINT,60,joint='curve')
    return img.resize((320,320), Image.Resampling.LANCZOS)


def stamp(t):
    return f'00:00:{t:02d},000'


def render():
    args = [get_ffmpeg_exe(), '-loglevel','error','-y','-f','rawvideo','-pix_fmt','rgb24',
            '-s','1080x1920','-r',str(FPS),'-i','-', '-c:v','libx264','-preset','veryfast',
            '-crf','17','-pix_fmt','yuv420p','-movflags','+faststart','parent.mp4']
    elapsed = 0
    cues = []
    with sp.Popen(args, stdin=sp.PIPE) as proc:
        for i,(duration,kind,top,bottom) in enumerate(cards):
            base = card(i,kind,top,bottom)
            icon = badge(kind)
            mid = elapsed + round(duration*len(top)/(len(top)+len(bottom)))
            mid = max(elapsed+2, min(elapsed+duration-2, mid))
            for start,end,phrase in [(elapsed,mid,top),(mid,elapsed+duration,bottom)]:
                words = phrase.replace('/', ' ')
                assert len(words)/(end-start) <= 18, words
                cues.append(f'{len(cues)+1}\n{stamp(start)} --> {stamp(end)}\n{words}\n')
            for f in range(duration*FPS):
                if f <= 12:
                    frame = base.copy()
                    frame.paste(icon,(380,310+round(36*(1-f/12)**3)),icon)
                    data = frame.tobytes()
                proc.stdin.write(data)
            elapsed += duration
    assert proc.returncode == 0 and elapsed == 51
    Path('parent.srt').write_text('\n'.join(cues))


def check():
    # Decode every frame, sample both edges of every cut and compare to the source.
    args = [get_ffmpeg_exe(),'-i','parent.mp4','-vf','scale=216:384',
            '-pix_fmt','rgb24','-f','rawvideo','-']
    sheet = Image.new('RGB',(1080,768))
    with sp.Popen(args, stdout=sp.PIPE, stderr=sp.PIPE) as proc:
        for i,(duration,kind,top,bottom) in enumerate(cards):
            base = card(i,kind,top,bottom)
            icon = badge(kind)
            for f in range(duration*FPS):
                data = proc.stdout.read(216*384*3)
                assert len(data) == 216*384*3
                if f in (0,duration*FPS-1):
                    frame = Image.frombytes('RGB',(216,384),data)
                    expected = base.copy()
                    expected.paste(icon,(380,346 if f == 0 else 310),icon)
                    diff = ImageChops.difference(frame,expected.resize(frame.size))
                    assert max(ImageStat.Stat(diff).mean) < 5
                    sheet.paste(frame,(i%5*216,i//5*384))
        assert not proc.stdout.read(1)
        info = proc.stderr.read().decode()
        assert re.search(r'Video: h264.*yuv420p.*1080x1920.*24 fps',info)
        assert 'Audio:' not in info
    assert proc.returncode == 0
    sheet.save('review.png')
    print('Passed 1224 frames, 20 boundary comparisons, 51 seconds')


if __name__ == '__main__':
    render()
    check()
