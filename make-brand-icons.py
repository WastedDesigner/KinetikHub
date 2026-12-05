"""Approved Kinetik white-on-orange icons. Run with Python + Pillow; optionally pass an app ID.

Geometry is authored on a 256px grid, exported as editable SVG and supersampled PNG/ICO.
Hub carries the whole family, including Focus and Screens which have no source project here.
"""
from pathlib import Path
import sys
from PIL import Image, ImageDraw, ImageFont

HERE = Path(__file__).resolve().parent
APPS = HERE.parent.parent
OUT = HERE / 'icons-new'
ORANGE = '#FF5A00'
WHITE = '#FFFFFF'
SIZES = (16, 20, 24, 32, 40, 48, 64, 128, 256)
NAMES = ('Stats', 'Hub', 'Screen', 'Clock', 'Weather', 'Calendar',
         'Feeds', 'Notes', 'Screens', 'Fonts', 'Focus', 'Files')


class Drawing:
    def __init__(self):
        self.image = Image.new('RGB', (1024, 1024), ORANGE)
        self.draw = ImageDraw.Draw(self.image)
        self.svg = [f'<rect width="256" height="256" fill="{ORANGE}"/>']

    def polygon(self, points, fill=WHITE):
        self.draw.polygon([(round(x * 4), round(y * 4)) for x, y in points], fill=fill)
        coords = ' '.join(f'{x:g},{y:g}' for x, y in points)
        self.svg.append(f'<polygon points="{coords}" fill="{fill}"/>')

    def rect(self, x, y, w, h, fill=WHITE):
        self.draw.rectangle((x * 4, y * 4, (x+w)*4-1, (y+h)*4-1), fill=fill)
        self.svg.append(f'<rect x="{x}" y="{y}" width="{w}" height="{h}" fill="{fill}"/>')

    def ellipse(self, x, y, w, h, fill=WHITE):
        self.draw.ellipse((x*4, y*4, (x+w)*4, (y+h)*4), fill=fill)
        self.svg.append(f'<ellipse cx="{x+w/2}" cy="{y+h/2}" rx="{w/2}" ry="{h/2}" fill="{fill}"/>')


def render(name):
    d = Drawing()
    if name == 'Stats':
        d.polygon([(51,49),(91,49),(91,128),(161,49),(205,49),(51,221)])
        d.polygon([(147,133),(209,209),(166,209),(123,158)])
    elif name == 'Hub':
        for x in (36, 178):
            for y in (36, 178):
                d.rect(x,y,44,44)
        d.polygon([(64,59),(128,122),(192,59),(204,71),(140,134),
                   (204,197),(192,209),(128,146),(64,209),(52,197),(116,134),(52,71)])
        d.rect(95,95,66,66)
    elif name in ('Screen', 'Screens'):
        def monitor(x,y,w,h):
            d.rect(x,y,w,h)
            d.rect(x+22,y+24,w-44,h-48,ORANGE)
            d.rect(x+w/2-14,y+h,28,22)
            d.rect(x+w/2-47,y+h+20,94,20)
            d.polygon([(x+w-32,y-1),(x+w-16,y-1),(x+w-49,y+32),(x+w-65,y+32)],ORANGE)
        if name == 'Screen':
            monitor(28,49,200,138)
        else:
            d.rect(76,46,154,135)
            d.rect(98,70,110,88,ORANGE)
            d.polygon([(198,45),(214,45),(180,79),(164,79)],ORANGE)
            d.rect(20,86,177,132,ORANGE)
            monitor(26,92,166,111)
    elif name == 'Clock':
        d.ellipse(27,27,202,202)
        d.ellipse(53,53,150,150,ORANGE)
        d.polygon([(169,74),(181,86),(230,37),(218,25)],ORANGE)
        d.polygon([(118,72),(138,72),(138,121),(183,143),(174,164),(118,138)])
    elif name == 'Weather':
        d.ellipse(79,72,102,102)
        d.rect(120,20,20,40)
        d.rect(29,110,38,20)
        d.polygon([(52,43),(82,73),(68,87),(38,57)])
        d.polygon([(192,44),(206,58),(178,86),(164,72)])
        d.polygon([(71,154),(113,112),(197,112),(230,145),(230,227),(26,227),(26,190)],ORANGE)
        d.polygon([(30,190),(92,130),(180,130),(210,159),(210,222),(30,222)])
        d.polygon([(179,206),(224,147),(235,158),(235,222),(208,222),(208,180)])
        d.polygon([(174,202),(218,146),(226,154)],ORANGE)
    elif name == 'Calendar':
        d.rect(31,58,194,167)
        d.rect(55,107,146,93,ORANGE)
        for x in (65,153):
            d.rect(x-9,50,38,33,ORANGE)
            d.rect(x,29,20,45)
        d.rect(145,142,35,35)
        d.polygon([(216,63),(229,76),(195,110),(182,97)],ORANGE)
    elif name == 'Feeds':
        for y in (52,115,178):
            d.rect(33,y,37,37)
            d.polygon([(92,y),(226,y),(198,y+37),(92,y+37)])
    elif name == 'Notes':
        d.polygon([(46,33),(160,33),(211,85),(211,222),(46,222)])
        d.polygon([(148,40),(200,91),(148,91)],ORANGE)
        d.rect(77,120,102,21,ORANGE)
        d.rect(77,164,102,21,ORANGE)
    elif name == 'Fonts':
        d.polygon([(70,54),(170,54),(196,78),(153,119),(70,119),(40,148),
                   (40,199),(65,222),(151,222),(164,207),(177,222),(211,222),
                   (211,92),(191,92),(191,111),(153,139),(153,102),(42,102)])
        d.rect(89,159,59,33,ORANGE)
        d.polygon([(147,137),(211,73),(220,82),(155,149)],ORANGE)
    elif name == 'Focus':
        for x in (35,162):
            for y in (41,206):
                d.rect(x,y,60,22)
                d.rect(x if x == 35 else x+38,y-0 if y == 41 else y-38,22,60)
        d.rect(91,100,75,75)
    elif name == 'Files':
        d.polygon([(28,52),(74,52),(99,77),(225,77),(225,222),(28,222)])
        d.polygon([(52,107),(196,107),(143,195),(52,195)],ORANGE)
        d.polygon([(217,68),(234,78),(147,195),(133,195)],ORANGE)
    return d


def write(name, destination, stem):
    drawing = render(name)
    destination.mkdir(parents=True, exist_ok=True)
    (destination / f'{stem}.svg').write_text(
        '<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 256 256">'
        + ''.join(drawing.svg) + '</svg>\n', encoding='utf-8')
    drawing.image.resize((512,512), Image.Resampling.LANCZOS).save(destination / f'{stem}.png')
    drawing.image.resize((256,256), Image.Resampling.LANCZOS).save(
        destination / f'{stem}.ico', sizes=[(s,s) for s in SIZES])


def main():
    requested = sys.argv[1:]
    valid = ['Kinetik'+n for n in NAMES]
    if any(n not in valid for n in requested):
        raise SystemExit('Expected app IDs: ' + ', '.join(valid))
    selected = [n for n in NAMES if not requested or 'Kinetik'+n in requested]
    for name in selected:
        app_id = 'Kinetik'+name
        write(name, OUT, app_id)
        project = APPS / ('Kinetik '+name) / app_id
        if name == 'Files':
            project = APPS / 'Kinetik Files' / 'assets'
        if project.exists():
            write(name, project, 'icon')
        print(app_id)
    if not requested:
        sheet = Image.new('RGB', (1200,480), '#101010')
        draw = ImageDraw.Draw(sheet)
        font = ImageFont.truetype('C:/Windows/Fonts/arialbd.ttf', 17)
        for i,name in enumerate(NAMES):
            x,y = 15+(i%6)*200, 15+(i//6)*240
            sheet.paste(render(name).image.resize((170,170),Image.Resampling.LANCZOS),(x,y))
            draw.text((x+85,y+188),name.upper(),font=font,fill='white',anchor='mt')
        sheet.save(OUT / 'approved-family.png')


if __name__ == '__main__':
    main()
