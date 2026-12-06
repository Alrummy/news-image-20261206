from PIL import Image, ImageDraw, ImageFont
from pathlib import Path
import textwrap

W = H = 1024
PAPER = (247, 242, 228)
INK = (28, 29, 28)
MUTED = (91, 87, 78)
RED = (164, 42, 37)
RULE = (123, 112, 94)
PALE = (235, 227, 207)
BLUE = (75, 128, 150)
GOLD = (199, 157, 77)
GREEN = (83, 112, 78)

im = Image.new('RGB', (W, H), PAPER)
d = ImageDraw.Draw(im)
SERIF = '/usr/share/fonts/truetype/dejavu/DejaVuSerif.ttf'
SERIF_B = '/usr/share/fonts/truetype/dejavu/DejaVuSerif-Bold.ttf'
SANS = '/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf'
SANS_B = '/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf'

def font(path, size):
    return ImageFont.truetype(path, size)

def centered(text, y, f, fill=INK):
    box = d.textbbox((0, 0), text, font=f)
    d.text(((W - (box[2] - box[0])) / 2, y), text, font=f, fill=fill)

def fit_font(text, path, start, maxw, minimum=10):
    size = start
    while size > minimum and d.textbbox((0, 0), text, font=font(path, size))[2] > maxw:
        size -= 1
    return font(path, size)

def wrap_lines(text, f, maxw):
    words = text.split()
    lines, line = [], ''
    for word in words:
        trial = word if not line else line + ' ' + word
        if d.textbbox((0, 0), trial, font=f)[2] <= maxw:
            line = trial
        else:
            if line: lines.append(line)
            line = word
    if line: lines.append(line)
    return lines

def paragraph(text, x, y, maxw, f, fill=INK, leading=3, maxlines=None):
    lines = wrap_lines(text, f, maxw)
    if maxlines: lines = lines[:maxlines]
    for line in lines:
        d.text((x, y), line, font=f, fill=fill)
        y += f.size + leading
    return y

def rule(y, x1=26, x2=998, fill=RULE, width=1):
    d.line((x1, y, x2, y), fill=fill, width=width)

def label(text, x, y, fill=RED):
    d.text((x, y), text.upper(), font=font(SANS_B, 11), fill=fill)

def draw_jet(cx, cy, scale=1):
    pts = [(-83,0),(-27,-8),(-3,-42),(7,-42),(0,-8),(45,-4),(62,-19),(69,-18),(63,-1),(81,4),(63,10),(55,26),(48,26),(43,10),(1,13),(9,38),(0,38),(-27,14),(-83,9)]
    d.polygon([(cx+int(x*scale), cy+int(y*scale)) for x,y in pts], fill=INK)

def lead_illustration(box):
    x1,y1,x2,y2=box
    d.rounded_rectangle(box, radius=7, fill=(228, 232, 222), outline=(196,188,170), width=1)
    # sea and distant horizon
    d.rectangle((x1+1,y1+62,x2-1,y2-1), fill=(198,218,215))
    d.line((x1+1,y1+63,x2-1,y1+63), fill=(112,152,156), width=2)
    d.polygon([(x1+1,y2-34),(x1+48,y2-43),(x1+91,y2-34),(x1+137,y2-46),(x1+187,y2-35),(x2-1,y2-42),(x2-1,y2-1),(x1+1,y2-1)], fill=(111,157,164))
    # jet descending toward water
    draw_jet(x1+120, y1+57, .72)
    d.line((x1+80,y1+67,x1+98,y1+81), fill=RED, width=3)
    # rescue drone boat
    bx, by = x1+250, y1+91
    d.polygon([(bx-40,by),(bx+40,by),(bx+29,by+14),(bx-30,by+14)], fill=INK)
    d.rectangle((bx-12,by-13,bx+12,by-1), fill=(239,233,214), outline=INK, width=2)
    d.line((bx,by-13,bx,by-23), fill=INK, width=2)
    d.ellipse((bx-3,by-27,bx+3,by-21), fill=RED)
    # pilot + rescue marker
    d.ellipse((x1+208,y1+69,x1+218,y1+79), fill=(226,183,139), outline=INK)
    d.arc((x1+202,y1+72,x1+222,y1+93), 180, 350, fill=INK, width=2)
    d.line((bx-45,by+22,bx+43,by+22), fill=(255,255,255), width=2)
    d.text((x1+12,y1+12),'STRAIT OF HORMUZ',font=font(SANS_B,10),fill=(55,91,99))
    d.text((x1+155,y1+15),'RESCUE AT SEA',font=font(SANS_B,10),fill=RED)

def tunnel_icon(cx, cy):
    d.rectangle((cx-62,cy+5,cx+62,cy+50), fill=(128,125,112))
    d.arc((cx-49,cy-40,cx+49,cy+54), 180, 360, fill=INK, width=7)
    d.rectangle((cx-49,cy+4,cx+49,cy+47), fill=(54,58,57))
    d.polygon([(cx-49,cy+47),(cx-30,cy+20),(cx+4,cy+32),(cx+36,cy+15),(cx+49,cy+47)], fill=(91,94,88))
    for ox,oy,r in [(-8,-19,16),(12,-31,18),(30,-22,14)]:
        d.ellipse((cx+ox-r,cy+oy-r,cx+ox+r,cy+oy+r), fill=(135,132,124))
    d.line((cx-80,cy+52,cx+80,cy+52), fill=RULE, width=2)

def mine_icon(cx, cy):
    d.polygon([(cx-78,cy+43),(cx-46,cy-4),(cx-17,cy+24),(cx+20,cy-37),(cx+67,cy+43)], fill=(141,133,109))
    d.polygon([(cx+20,cy-37),(cx+6,cy-7),(cx+29,cy-13)], fill=(225,219,199))
    d.polygon([(cx-80,cy+43),(cx+82,cy+43),(cx+70,cy+56),(cx-68,cy+56)], fill=(99,93,78))
    d.rectangle((cx-23,cy+13,cx+25,cy+39), fill=(193,155,80), outline=INK, width=2)
    d.rectangle((cx-14,cy+20,cx-4,cy+29), fill=PAPER)
    d.rectangle((cx+4,cy+20,cx+14,cy+29), fill=PAPER)
    d.line((cx-50,cy+45,cx+51,cy+45), fill=INK, width=3)

def ballot_icon(cx, cy):
    # drum on stand and clearly visible marbles
    d.ellipse((cx-56,cy-36,cx+56,cy+2), fill=(217,204,174), outline=INK, width=3)
    d.rectangle((cx-56,cy-18,cx+56,cy+30), fill=(231,218,188), outline=INK, width=3)
    d.arc((cx-56,cy+9,cx+56,cy+48), 0, 180, fill=INK, width=3)
    d.line((cx-29,cy+31,cx-37,cy+58), fill=INK, width=4)
    d.line((cx+29,cy+31,cx+37,cy+58), fill=INK, width=4)
    for dx,dy,c in [(-28,-9,RED),(1,-18,(86,128,155)),(28,-7,GOLD),(-5,4,(82,127,82))]:
        d.ellipse((cx+dx-7,cy+dy-7,cx+dx+7,cy+dy+7), fill=c, outline=INK, width=1)

def chart_icon(cx, cy):
    d.line((cx-70,cy+47,cx-70,cy-38), fill=INK, width=2)
    d.line((cx-70,cy+47,cx+69,cy+47), fill=INK, width=2)
    for x,h in [(-49,35),(-22,51),(5,29),(32,18)]:
        d.rectangle((cx+x,cy+45-h,cx+x+15,cy+45), fill=(137,157,128), outline=INK)
    d.line((cx-57,cy-21,cx-24,cy-4,cx+5,cy-2,cx+48,cy+26), fill=RED, width=5, joint='curve')
    d.polygon([(cx+48,cy+26),(cx+35,cy+23),(cx+44,cy+12)], fill=RED)
    d.text((cx-62,cy-48),'−6K',font=font(SANS_B,14),fill=RED)

def hand_icon(cx, cy):
    # stylized palm and fingers with henna pattern
    pts=[(cx-25,cy+49),(cx-31,cy+12),(cx-31,cy-27),(cx-20,cy-28),(cx-16,cy+1),(cx-12,cy-50),(cx,cy-52),(cx+1,cy-10),(cx+7,cy-61),(cx+19,cy-59),(cx+18,cy-9),(cx+26,cy-48),(cx+37,cy-44),(cx+32,cy+4),(cx+43,cy-18),(cx+53,cy-10),(cx+41,cy+36),(cx+27,cy+54)]
    d.polygon(pts, fill=(222,188,157), outline=INK)
    d.arc((cx-20,cy+4,cx+33,cy+54), 195, 345, fill=RED, width=3)
    d.ellipse((cx-4,cy+12,cx+5,cy+21), outline=RED, width=2)
    d.ellipse((cx+10,cy+27,cx+19,cy+36), outline=RED, width=2)
    for xx in [-17,-2,13,28,41]:
        d.line((xx+cx,cy-36,xx+cx,cy-30),fill=RED,width=2)

# Masthead
centered('THE WORLD IN ONE DAY', 18, font(SERIF_B, 37))
rule(66, 27, 997, INK, 2)
centered('Sunday, 6 December 2026', 74, font(SERIF_B, 25), RED)
centered('A DAY OF CONFLICT, RESCUE, VOTES AND ECONOMIC SHOCK', 108, font(SANS_B, 10), MUTED)
rule(128, 27, 997, INK, 2)

# Lead story
label('The lead • Gulf', 31, 139, RED)
d.text((31,156),'F-16 DOWN IN GULF;',font=font(SERIF_B,29),fill=INK)
d.text((31,188),'DRONE BOAT SAVES PILOT',font=font(SERIF_B,29),fill=INK)
lead_illustration((31,229,993,354))
paragraph('A US F-16 went down near the Strait of Hormuz; an uncrewed drone boat reached the pilot and brought them to safety.',31,362,945,font(SERIF,14),INK,2)
d.text((31,399),'Source: wire reports, 6 Dec 2026',font=font(SANS,10),fill=MUTED)
rule(418, 27, 997, INK, 2)

# Four news panels, 2 x 2
cols=[31,520]
rows=[430,631]
pw=473
# panel 1
x,y=cols[0],rows[0]
label('China • Fujian',x,y)
tunnel_icon(x+91,y+84)
d.text((x+191,y+6),'26 DEAD IN',font=font(SERIF_B,20),fill=INK)
d.text((x+191,y+30),'JIKENG TUNNEL',font=font(SERIF_B,20),fill=INK)
paragraph('Truck fire kills 26; a bus is trapped in smoke.',x+191,y+59,266,font(SANS,13),INK,2)
d.text((x+191,y+115),'Source: wire reports, 6 Dec 2026',font=font(SANS,9),fill=MUTED)
# panel 2
x,y=cols[1],rows[0]
label('Pakistan • Balochistan',x,y)
mine_icon(x+91,y+84)
d.text((x+191,y+6),'MINE CAMP',font=font(SERIF_B,20),fill=INK)
d.text((x+191,y+30),'ATTACKED',font=font(SERIF_B,20),fill=INK)
paragraph('Baloch militants strike Reko Diq copper-gold camp; 8 workers killed.',x+191,y+59,266,font(SANS,13),INK,2)
d.text((x+191,y+115),'Source: wire reports, 6 Dec 2026',font=font(SANS,9),fill=MUTED)
rule(613, 31, 993, RULE)
# panel 3
x,y=cols[0],rows[1]
label('Gambia • Election day',x,y)
ballot_icon(x+91,y+82)
d.text((x+191,y+6),'MARBLES TO',font=font(SERIF_B,20),fill=INK)
d.text((x+191,y+30),'DECIDE VOTE',font=font(SERIF_B,20),fill=INK)
paragraph('Barrow faces Darboe. Voters cast glass marbles into drums; results due Sunday.',x+191,y+59,266,font(SANS,13),INK,2)
d.text((x+191,y+115),'Source: wire reports, 6 Dec 2026',font=font(SANS,9),fill=MUTED)
# panel 4
x,y=cols[1],rows[1]
label('United States • Economy & justice',x,615)
chart_icon(x+91,y+78)
d.text((x+191,y+16),'JOBS SLIP;',font=font(SERIF_B,20),fill=INK)
d.text((x+191,y+40),'EXECUTION ENDS',font=font(SERIF_B,19),fill=INK)
paragraph('November payrolls −6,000 (forecast +90,000). First US military execution in 65 years: Nidal Hasan, Fort Hood.',x+191,y+68,266,font(SANS,12),INK,1)
d.text((x+191,y+136),'Source: wire reports, 6 Dec 2026',font=font(SANS,9),fill=MUTED)

# Culture / investment strip
rule(786, 27, 997, INK, 2)
label('Culture & capital',825,883,RED)
# small hand symbol
hand_icon(82,855)
d.text((145,799),'HENNA JOINS UNESCO LIST',font=font(SERIF_B,17),fill=INK)
paragraph('UNESCO adds henna/mehndi tradition; India joins the listing.',145,824,357,font(SANS,12),INK,2)
d.text((145,870),'Source: wire reports, 6 Dec 2026',font=font(SANS,9),fill=MUTED)
# dividing line
rule(795, 509, 509, RULE)
d.line((510,797,510,887),fill=RULE,width=1)
d.text((533,799),'$194bn BALI INVESTMENT PITCH',font=font(SERIF_B,16),fill=INK)
# Bali islands / forum icon
# sun
d.ellipse((544,839,570,865),fill=GOLD)
d.polygon([(528,879),(548,855),(564,874),(582,847),(604,879)],fill=GREEN)
d.line((528,881,605,881),fill=BLUE,width=3)
paragraph('Indonesia pitches a $194B investment pipeline at the New Asia Forum in Bali.',617,824,365,font(SANS,12),INK,2)
d.text((617,870),'Source: wire reports, 6 Dec 2026',font=font(SANS,9),fill=MUTED)

# Footer
rule(900,27,997,INK,2)
centered('Sources: wire reports, 6 Dec 2026', 910, font(SANS_B, 11), MUTED)
centered('Sunday, 6 December 2026', 930, font(SERIF_B, 18), INK)
centered('THE WORLD IN ONE DAY  •  INTERNATIONAL EDITION', 960, font(SANS_B, 9), RED)

im.save(Path(__file__).with_name('entry.png'), format='PNG', optimize=True)
