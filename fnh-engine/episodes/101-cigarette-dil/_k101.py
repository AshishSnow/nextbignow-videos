
# ---------- 101 cigarette and heart: artery tube with scratches, plaque, squeeze, clot
TOTAL = 57.1
BGC = dict(s1='B03A2E', s2='3A3F8F', s3='7B4FC9', s4='5A2A2A', s5='2E9E6B', s6='145C45')

def artery(c, y, T, scratch=0.0, plaque=0.0, narrow=0.0, clot=0.0, thick=0.0, x0=70, x1=1010, flow=1.0):
    """horizontal artery: pink wall, red blood cells flowing, optional damage"""
    w = 120 * (1 - .45 * narrow)
    ink(c, 'C0505A', T, [(x0, y - w - 34), (x1, y - w - 34), (x1, y + w + 34), (x0, y + w + 34)], 5001, 7, amp=1.0)
    ink(c, mix_hex('FBD3D8', 'F2A0A8', thick), T, [(x0, y - w), (x1, y - w), (x1, y + w), (x0, y + w)], 5002, 0, amp=.6)
    if scratch > 0:
        for j in range(7):
            sx = x0 + 90 + j * 125; c.move_to(sx, y - w + 4); c.line_to(sx + 20, y - w + 24); c.line_to(sx + 38, y - w + 8)
            c.move_to(sx + 40, y + w - 4); c.line_to(sx + 58, y + w - 24); c.line_to(sx + 78, y + w - 6)
        c.set_source_rgba(.6, .05, .1, .9 * scratch); c.set_line_width(5); c.stroke()
    if plaque > 0:
        for j, px in enumerate((300, 560, 800)):
            h = 70 * plaque * (1 if j == 1 else .7)
            ink(c, 'F6D86B', T, ellipse_pts(px, y - w + h * .5, 90, h, 20), 5010 + j, 5, amp=.6)
            ink(c, 'F6D86B', T, ellipse_pts(px + 40, y + w - h * .5, 80, h * .8, 20), 5020 + j, 5, amp=.6)
    if clot > 0:
        ink(c, '6E0F1A', T, ellipse_pts(600, y, 60 + 70 * clot, 30 + (w - 30) * clot, 24), 5031, 6, amp=1.4)
    n = 9; sp = (T * 260 * flow * (1 - .7 * clot))
    for j in range(n):
        cx_ = x0 + 40 + ((sp + j * 110) % (x1 - x0 - 80))
        if clot > .6 and cx_ > 540: cx_ = 520 - (j % 4) * 50
        rbc(c, cx_, y + (w - 40) * .6 * math.sin(j * 1.7), 30 * (1 + .25 * thick), T, 5040 + j)

def clock20(c, x, y, r, T, k):
    if k <= 0: return
    clock(c, x, y, r, T, k)

# ---------- scenes
def scene_s1(fr, t, T):   # cover (0-5.3)
    fr[:] = bg(BGC['s1']); s, c = layer()
    heart(c, 360, 1180, 1.15, T, 'sad')
    cig(c, 760, 1220, 1.2, T)
    for j in range(3): c.move_to(260 + j * 60, 980); c.line_to(280 + j * 60, 940)
    c.set_source_rgb(1, 1, 1); c.set_line_width(8); c.stroke()
    comp(fr, s); title(fr, 'सिगरेट दिल को', t + 2, 0, 112); title2(fr, 'कैसे मारती है?', t + 2, 3, 112)

def scene_s2(fr, t, T):   # 1: wall damage -> plaque (0-13.15)
    fr[:] = bg(BGC['s2']); s, c = layer()
    sc = clamp((t - 1.1) / 1.5); pl = clamp((t - 7.1) / 4.5)
    artery(c, 1150, T, scratch=sc, plaque=pl, narrow=.0)
    if 1.1 < t < 4.6: smoke(c, 300, 1000, T, 1.0, (.35, .35, .35)); smoke(c, 700, 1000, T, 1.0, (.35, .35, .35))
    comp(fr, s); title(fr, '1  धुआँ दीवार छीले', t + .2, 0, 104)
    if t > 4.72: title2(fr, 'मरम्मत पर चर्बी', t - 4.72, 3, 108)
    if t > 10.53: pcard(fr, 'यही बनता है ब्लॉकेज', CX, 800, t - 10.53, 54, 2, -2)

def scene_s3(fr, t, T):   # 2: nicotine squeeze (0-8.85)
    fr[:] = bg(BGC['s3']); s, c = layer()
    nr = clamp((t - 1.3) / 1.5)
    artery(c, 1250, T, narrow=nr)
    for sg in (-1, 1):
        y = 1250 + sg * (120 * (1 - .45 * nr) + 70)
        c.move_to(450, y + sg * 60 * nr); c.line_to(540, y); c.line_to(630, y + sg * 60 * nr); c.set_source_rgba(1, 1, 1, nr); c.set_line_width(10); c.stroke()
    if t > 5.65: heart(c, 820, 900, .55 * back(clamp((t - 5.65) / .3)) + .01, T, 'squint'); sweat(c, 900, 820, T) if 'sweat' in globals() else None
    comp(fr, s); title(fr, '2  निकोटीन', t + .2, 0, 120)
    if t > 1.14: title2(fr, 'नसें सिकोड़े', t - 1.14, 3, 112)
    if t > 3.45: pcard(fr, 'बीपी ऊपर', 300, 800, t - 3.45, 56, 2, -2)
    if t > 5.65: pcard(fr, 'दिल पर ज़ोर', 300, 910, t - 5.65, 52, 0, 2)

def scene_s4(fr, t, T):   # 3: thick blood, clot (0-12.85)
    fr[:] = bg(BGC['s4']); s, c = layer()
    th = clamp((t - 1.2) / 1.5); cl = clamp((t - 9.78) / 1.0)
    artery(c, 1200, T, thick=th, plaque=.6 if t > 6.15 else .0, clot=cl)
    if t > 12.08: heart(c, 830, 880, .55 * back(clamp((t - 12.08) / .3)) + .01, T, 'sad', beat=False)
    comp(fr, s); title(fr, '3  खून गाढ़ा', t + .2, 0, 116)
    if t > 4.4: title2(fr, 'थक्का जल्दी', t - 4.4, 3, 112)
    if t > 6.15: pcard(fr, 'बुरा कोलेस्ट्रॉल ऊपर', 300, 800, t - 6.15, 46, 2, -2)
    if t > 7.6: pcard(fr, 'अच्छा नीचे', 300, 905, t - 7.6, 46, 0, 2)
    if t > 12.08: pcard(fr, 'हार्ट अटैक', 300, 1010, t - 12.08, 60, 2, -1)

def scene_s5(fr, t, T):   # quitting (0-10.25)
    fr[:] = bg(BGC['s5']); s, c = layer()
    if t < 3.73:
        cig(c, CX, 1150, 1.3, T); big_x(c, CX, 1150, 260, back(clamp((t - .9) / .3)))
        comp(fr, s); title(fr, 'अच्छी खबर', t + .2, 0, 120); title2(fr, 'फ़ायदा तुरंत', t - 1.2, 3, 112)
    else:
        u = t - 3.73
        heart(c, 330, 1200, .95, T, 'happy')
        clock(c, 800, 1000, 95, T, back(clamp(u / .3)))
        if u > 2.64: calendar(c, 800, 1260, .55 * back(clamp((u - 2.64) / .3)) + .01, T, '365')
        comp(fr, s); title(fr, '20 मिनट', u + .2, 0, 116); title2(fr, 'धड़कन शांत', u - .2, 3, 110)
        if u > 2.64: pcard(fr, '1 साल: हार्ट अटैक खतरा आधा', CX, 800, u - 2.64, 46, 2, -2)

def scene_s6(fr, t, T):   # end
    fr[:] = bg(BGC['s6']); s, c = layer()
    heart(c, CX, 1200, 1.05, T, 'happy'); sparkles(c, CX, 1200, T) if 'sparkles' in globals() else None
    comp(fr, s); title(fr, 'जिस दिन छोड़ी', t + .2, 0, 116); title2(fr, 'उसी दिन से बचाव', t - .3, 3, 108)
