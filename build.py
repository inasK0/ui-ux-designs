"""Writes every design as a standalone HTML page in source/. Text stays real text."""
import os

HERE = os.path.dirname(os.path.abspath(__file__))
INK, SOFT, LINE, BLUE, SUN, CORAL, GREEN, SKY = '#1d1b2e', '#5b5970', '#dcdde8', '#2b3fd6', '#ffb930', '#e5533a', '#1f7a5c', '#e9ecfb'
FONT = "'Readex Pro', Tahoma, sans-serif"
LINKS = '<link href="https://fonts.googleapis.com/css2?family=Lalezar&family=Readex+Pro:wght@400;500;600;700&display=swap" rel="stylesheet">'
BOARDS = {}


def board(name, title, w, h, body, page, ground='#ffffff', ink=INK):
    BOARDS[name] = dict(title=title, w=w, h=h, page=page, html=f'''<!doctype html>
<html lang="ar" dir="rtl">
<head>
<meta charset="utf-8">
<title>{title}</title>
</head>
<body>
{LINKS}
<style>
body{{margin:0}}
a{{color:{BLUE}}}a:hover{{color:{INK}}}
</style>
<!--design-->
<div dir="rtl" style="width: {w}px; height: {h}px; box-sizing: border-box; position: relative; overflow: hidden; background: {ground}; color: {ink}; font-family: {FONT}; font-size: 16px; line-height: 1.6">
{body}
</div>
<!--end-->
</body>
</html>
''')


def el(tag, style, inner='', attrs=''):
    return f'<{tag} style="{style}"{" " + attrs if attrs else ""}>{inner}</{tag}>'


def box(style, *inner):
    return el('div', style, '\n'.join(inner))


def text(content, size=16, weight=400, color='inherit', extra='', tag='p'):
    return el(tag, f'margin: 0; font-size: {size}px; font-weight: {weight}; color: {color}; line-height: 1.5; {extra}', content)


def button(label, kind='main', extra=''):
    look = {'main': f'background: {BLUE}; color: #ffffff; border: 0', 'line': f'background: #ffffff; color: {INK}; border: 1.5px solid {INK}',
            'soft': f'background: {SKY}; color: {BLUE}; border: 0'}[kind]
    return el('button', f'font: 600 16px {FONT}; min-height: 52px; border-radius: 14px; padding: 0 20px; {look}; {extra}', label, 'type="button"')


PATHS = {
    'back': 'M9 5l7 7-7 7', 'search': 'M11 4a7 7 0 1 0 0 14 7 7 0 0 0 0-14zM16.5 16.5L21 21', 'home': 'M4 11l8-7 8 7v9h-5v-6H9v6H4z',
    'shelf': 'M4 4h4v14H4zM10 4h4v14h-4zM16.5 5l3.5-1 2 13.5-3.5.8zM3 21h18', 'plus': 'M12 5v14M5 12h14', 'chat': 'M4 5h16v11H10l-5 4v-4H4z',
    'pin': 'M12 21s7-6.5 7-11.5A7 7 0 0 0 5 9.5C5 14.5 12 21 12 21zM12 7.5a2 2 0 1 0 0 4 2 2 0 0 0 0-4z', 'clock': 'M12 4a8 8 0 1 0 0 16 8 8 0 0 0 0-16zM12 8v4.5l3 2',
    'camera': 'M4 8h4l1.5-2.5h5L16 8h4v11H4zM12 10a3.2 3.2 0 1 0 0 6.4 3.2 3.2 0 0 0 0-6.4z', 'check': 'M5 12.5l4.5 4.5L19 7.5', 'send': 'M20 4L4 11l6 2.5L12.5 20z',
}


def icon(name, size=24, color='currentColor', width=2):
    return f'<svg width="{size}" height="{size}" viewBox="0 0 24 24" fill="none" stroke="{color}" stroke-width="{width}" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true" style="flex: none"><path d="{PATHS[name]}"></path></svg>'


def icon_button(name, label, extra=''):
    return el('button', f'width: 48px; height: 48px; border: 0; border-radius: 14px; background: #f1f2f7; color: {INK}; display: flex; align-items: center; justify-content: center; flex: none; {extra}', icon(name), f'type="button" aria-label="{label}"')


# ---------- invented books ----------

ART = {
    'moon': '<circle cx="50" cy="52" r="26" fill="#ffe3a0"></circle><circle cx="60" cy="45" r="22" fill="{bg}"></circle><path d="M0 104q25-16 50 0t50 0v46H0z" fill="{fg}" opacity=".9"></path>',
    'house': '<path d="M14 118V70l36-32 36 32v48z" fill="{fg}"></path><path d="M42 118V88h16v30z" fill="{bg}"></path><circle cx="84" cy="48" r="8" fill="#ffe3a0"></circle><path d="M0 118h100v32H0z" fill="#1d1b2e" opacity=".35"></path>',
    'sea': '<circle cx="50" cy="50" r="19" fill="{fg}"></circle><path d="M0 80q12-9 25 0t25 0 25 0 25 0v14q-12 9-25 0t-25 0-25 0-25 0z" fill="#ffffff" opacity=".85"></path><path d="M0 104q12-9 25 0t25 0 25 0 25 0v14q-12 9-25 0t-25 0-25 0-25 0z" fill="{fg}" opacity=".8"></path>',
    'tree': '<path d="M46 128V70h8v58z" fill="#1d1b2e"></path><circle cx="50" cy="58" r="28" fill="{fg}"></circle><circle cx="32" cy="76" r="15" fill="{fg}"></circle><circle cx="69" cy="76" r="15" fill="{fg}"></circle><circle cx="42" cy="52" r="4" fill="{bg}"></circle><circle cx="60" cy="62" r="4" fill="{bg}"></circle><circle cx="52" cy="40" r="4" fill="{bg}"></circle>',
    'road': '<path d="M38 150L48 34h4l10 116z" fill="{fg}"></path><path d="M49.5 60h1.5v12h-1.5zM49 84h2.5v14H49zM48 112h4v18h-4z" fill="{bg}"></path><path d="M0 78l22-24 20 24zM60 78l20-30 20 26v4z" fill="#1d1b2e" opacity=".4"></path>',
    'clock': '<circle cx="50" cy="70" r="34" fill="{fg}"></circle><circle cx="50" cy="70" r="27" fill="{bg}"></circle><path d="M50 50v20l14 9" stroke="{fg}" stroke-width="5" fill="none" stroke-linecap="round"></path>',
}
BOOKS = {
    'moon': ('حارس القمر', 'سلمى الخطيب', '#26306f', '#8ea0ff', '#ffffff'), 'house': ('بيت على التلة', 'نادر الشامي', '#e5533a', '#ffd9a8', '#ffffff'),
    'sea': ('رسائل البحر', 'هدى مرعي', '#117a8b', '#ffb930', '#ffffff'), 'tree': ('شجرة الحكايا', 'رامي حداد', '#ffcf6b', '#1f7a5c', '#1d1b2e'),
    'road': ('الطريق الطويل', 'كريم ناصر', '#8a3b6b', '#ffc2a1', '#ffffff'), 'clock': ('ساعة أخيرة', 'ليان عودة', '#1f7a5c', '#d5f0c4', '#ffffff'),
}


def cover(key, width):
    name, author, bg, fg, ink = BOOKS[key]
    height = width * 1.5
    art = ART[key].format(bg=bg, fg=fg)
    return box(f'width: {width}px; height: {height:.0f}px; position: relative; overflow: hidden; flex: none; background: {bg}; border-radius: 3px 6px 6px 3px; box-shadow: 0 {width * .05:.0f}px {width * .13:.0f}px rgba(29,27,46,.28)',
               f'<svg width="100%" height="100%" viewBox="0 0 100 150" preserveAspectRatio="xMidYMid slice" role="img" aria-label="غلاف {name}" style="position: absolute; inset: 0">{art}</svg>',
               box(f'position: absolute; top: 0; right: 0; width: {max(3, width * .045):.0f}px; height: 100%; background: rgba(0,0,0,.16)'),
               el('span', f'position: absolute; top: {width * .07:.0f}px; right: {width * .12:.0f}px; left: {width * .06:.0f}px; font-family: Lalezar, {FONT}; font-size: {width * .155:.0f}px; line-height: 1.15; color: {ink}', name))


def spine(key, w, h, lean=0):
    name, _, bg, fg, ink = BOOKS[key]
    turn = f'transform: rotate({lean}deg); transform-origin: bottom right; ' if lean else ''
    return box(f'width: {w}px; height: {h}px; {turn}background: {bg}; border-radius: 4px 4px 0 0; position: relative; flex: none; display: flex; align-items: center; justify-content: center; box-shadow: inset -5px 0 0 rgba(0,0,0,.13), inset 4px 0 0 rgba(255,255,255,.12)',
               box(f'position: absolute; top: 16px; left: 0; right: 0; height: 5px; background: {fg}'), box(f'position: absolute; bottom: 14px; left: 0; right: 0; height: 5px; background: {fg}'),
               el('span', f'writing-mode: vertical-rl; font-family: Lalezar, {FONT}; font-size: {min(24, w * .5):.0f}px; line-height: 1; color: {ink}; white-space: nowrap', name))


def nav(active):
    items = [('home', 'استكشف'), ('shelf', 'رفّي'), ('chat', 'رسائل')]
    return el('nav', f'position: absolute; bottom: 0; left: 0; right: 0; height: 84px; background: #ffffff; border-top: 1px solid {LINE}; display: flex; justify-content: space-around; padding: 8px 16px 20px; box-sizing: border-box', '\n'.join(
        el('a', f'display: flex; flex-direction: column; align-items: center; justify-content: center; gap: 2px; min-width: 72px; text-decoration: none; font-size: 13px; line-height: 1.4; font-weight: {700 if name == active else 400}; color: {BLUE if name == active else SOFT}', icon(name, 24, 'currentColor', 2.4 if name == active else 1.8) + label, 'href="#"')
        for name, label in items), 'aria-label="التنقل الرئيسي"')


def bar(title, action=''):
    return box('display: flex; align-items: center; gap: 12px; padding: 20px 20px 10px', icon_button('back', 'رجوع'), text(title, 20, 700, extra='flex: 1', tag='h1'), action)


def face(letter, color, size=44):
    return el('span', f'width: {size}px; height: {size}px; border-radius: 50%; background: {color}; color: #ffffff; font-weight: 700; font-size: {size * .42:.0f}px; display: flex; align-items: center; justify-content: center; flex: none', letter, 'aria-hidden="true"')


# ---------- screens ----------

P = 'raff'
chips = ['الكل', 'روايات', 'أطفال', 'تاريخ', 'علوم']
explore = box('padding: 24px 20px 0; display: flex; flex-direction: column; gap: 16px',
    box('display: flex; justify-content: space-between; align-items: center', box('', text('حي الياسمين', 14, 400, SOFT), text('كتب على بعد خطوات', 24, 700, tag='h1')), face('ر', CORAL)),
    el('label', f'display: flex; align-items: center; gap: 10px; height: 52px; border-radius: 14px; background: #f1f2f7; padding: 0 16px; color: {SOFT}', icon('search', 22) + el('input', f'border: 0; background: transparent; font: 400 16px {FONT}; color: {INK}; flex: 1; min-width: 0; outline-offset: 4px', '', 'type="search" placeholder="كتاب أو كاتب" aria-label="ابحث عن كتاب أو كاتب"').replace('</input>', '')),
    box('display: flex; gap: 8px', *[el('button', f'font: 500 14px {FONT}; min-height: 44px; padding: 0 15px; border-radius: 22px; border: 0; background: {INK if i == 0 else "#f1f2f7"}; color: {"#ffffff" if i == 0 else INK}', c, 'type="button"') for i, c in enumerate(chips)]))
wall = box(f'margin-top: 20px; background: {SKY}; padding: 18px 20px 0; position: relative',
    box('display: flex; justify-content: space-between; align-items: baseline; margin-bottom: 14px', text('متاحة الآن', 18, 700, tag='h2'), el('a', 'font-size: 14px; font-weight: 600', '٢٤ كتاباً', 'href="#"')),
    box('display: flex; align-items: flex-end; gap: 4px; height: 220px', cover('house', 112), spine('sea', 44, 196), spine('tree', 36, 176), spine('clock', 50, 208), spine('moon', 40, 184), spine('road', 40, 200)),
    box(f'height: 14px; margin: 0 -20px; background: {BLUE}'))


def near(key, who, color, distance):
    name, author = BOOKS[key][:2]
    return el('li', f'display: flex; align-items: center; gap: 14px; padding: 12px 0; border-bottom: 1px solid {LINE}', cover(key, 52) + box('flex: 1', text(name, 17, 600, tag='h3'), text(f'عند {who}، {distance}', 14, 400, SOFT)) + face(who[0], color, 36))


board('Main', 'استكشف', 390, 844, explore + wall + box('padding: 16px 20px 0', text('الأقرب إليك', 18, 700, tag='h2'), el('ul', 'list-style: none; margin: 0; padding: 0', near('sea', 'هالة', GREEN, '٣ دقائق مشياً') + near('road', 'مازن', '#8a3b6b', '٥ دقائق مشياً'))) + nav('home'), P)

board('Detail', 'تفاصيل الكتاب', 390, 844,
    box('position: absolute; top: 0; left: 0; right: 0; height: 392px; background: #117a8b') +
    box('position: relative; padding: 20px; display: flex; justify-content: space-between', icon_button('back', 'رجوع')) +
    box('position: relative; display: flex; justify-content: center', cover('sea', 200)) +
    box('position: relative; padding: 40px 20px 0; display: flex; flex-direction: column; gap: 14px',
        box('', text('رسائل البحر', 28, 700, tag='h1'), text('هدى مرعي', 16, 400, SOFT)),
        text('امرأة تعود إلى قريتها الساحلية لتجد صندوق رسائل لم تصل إلى أصحابها، فتقرر إيصالها بنفسها.', 16),
        box(f'display: flex; align-items: center; gap: 12px; padding: 14px 0; border-block: 1px solid {LINE}', face('ه', GREEN), box('flex: 1', text('هالة', 16, 600), text('أعارت ١٢ كتاباً، وتردّ خلال ساعة', 14, 400, SOFT))),
        box(f'display: flex; gap: 20px; font-size: 14px; color: {SOFT}', box('display: flex; gap: 6px; align-items: center', icon('pin', 20), el('span', '', '٣ دقائق مشياً')), box('display: flex; gap: 6px; align-items: center', icon('clock', 20), el('span', '', 'حتى ٣ أسابيع')))) +
    box('position: absolute; bottom: 28px; left: 20px; right: 20px', button('اطلب استعارته', extra='width: 100%')), P)


def choice(label, on=False, note=''):
    return el('button', f'font: 600 16px {FONT}; min-height: 56px; border-radius: 14px; flex: 1; border: 2px solid {BLUE if on else LINE}; background: {SKY if on else "#ffffff"}; color: {BLUE if on else INK}', label, f'type="button" aria-pressed="{str(on).lower()}"')


def place(name, note, on):
    mark = box(f'width: 24px; height: 24px; border-radius: 50%; box-sizing: border-box; border: 2px solid {BLUE if on else "#8b8aa0"}; background: {BLUE if on else "#ffffff"}; display: flex; align-items: center; justify-content: center; flex: none', icon('check', 15, '#ffffff', 3) if on else '')
    return el('button', f'font: 400 16px {FONT}; text-align: right; color: {INK}; background: none; border: 0; border-bottom: 1px solid {LINE}; padding: 12px 0; min-height: 68px; display: flex; align-items: center; gap: 14px; width: 100%', mark + box('', text(name, 16, 600), text(note, 14, 400, SOFT)), f'type="button" aria-pressed="{str(on).lower()}"')


board('Request', 'طلب الاستعارة', 390, 844,
    bar('طلب استعارة') + box('padding: 8px 20px 0; display: flex; flex-direction: column; gap: 22px',
        box(f'display: flex; align-items: center; gap: 14px; background: #f1f2f7; border-radius: 16px; padding: 14px', cover('sea', 56), box('', text('رسائل البحر', 17, 600), text('من هالة', 14, 400, SOFT))),
        box('', text('كم تحتاجه؟', 18, 700, extra='margin-bottom: 10px', tag='h2'), box('display: flex; gap: 10px', choice('أسبوع'), choice('أسبوعان', True), choice('٣ أسابيع')), text('تعيده في ١٢ كانون الثاني', 14, 400, SOFT, 'margin-top: 8px')),
        box('', text('أين تلتقيان؟', 18, 700, tag='h2'), place('مكتبة الحي', 'مفتوحة حتى ٨ مساءً، في منتصف الطريق', True), place('مقهى الزاوية', 'على بعد ٤ دقائق منك', False)),
        box('', el('label', 'font-size: 18px; font-weight: 700; display: block; margin-bottom: 8px', 'رسالة إلى هالة', 'for="msg"'), el('textarea', f'width: 100%; height: 84px; box-sizing: border-box; border: 1.5px solid #8b8aa0; border-radius: 14px; padding: 12px 14px; font: 400 16px/1.6 {FONT}; color: {INK}; resize: none', 'مرحباً هالة، هل يناسبك غداً بعد الخامسة؟', 'id="msg"'))) +
    box('position: absolute; bottom: 28px; left: 20px; right: 20px', button('أرسل الطلب', extra='width: 100%')), P)


def bubble(words, mine, time):
    look = f'background: {BLUE}; color: #ffffff; align-self: flex-start; border-radius: 18px 4px 18px 18px' if mine else 'background: #f1f2f7; align-self: flex-end; border-radius: 4px 18px 18px 18px'
    return box(f'{look}; padding: 10px 16px; max-width: 262px', text(words, 16), text(time, 13, 400, '#dfe3ff' if mine else SOFT))


board('Handover', 'المحادثة والتسليم', 390, 844,
    bar('هالة', face('ه', GREEN)) + box(f'margin: 6px 20px 0; background: {SUN}; color: {INK}; border-radius: 18px; padding: 16px', box('display: flex; gap: 14px; align-items: center', cover('sea', 60), box('flex: 1', text('موعد التسليم', 14, 500), text('غداً ٥:٣٠ مساءً', 20, 700, tag='h2'), text('مكتبة الحي', 15, 500))), button('استلمت الكتاب', extra=f'width: 100%; margin-top: 14px; background: {INK}')) +
    box('padding: 22px 20px 0; display: flex; flex-direction: column; gap: 12px', bubble('مرحباً هالة، هل يناسبك غداً بعد الخامسة؟', True, '٤:١٠'), bubble('أكيد! ٥:٣٠ عند مدخل المكتبة؟', False, '٤:١٨'), bubble('ممتاز، أراك هناك.', True, '٤:١٩'), bubble('سأحضر معي الجزء الثاني إن أحببت.', False, '٤:٢١')) +
    box(f'position: absolute; bottom: 0; left: 0; right: 0; padding: 12px 20px 28px; border-top: 1px solid {LINE}; display: flex; gap: 10px', el('input', f'flex: 1; min-width: 0; height: 52px; box-sizing: border-box; border: 0; border-radius: 14px; background: #f1f2f7; padding: 0 16px; font: 400 16px {FONT}; color: {INK}', '', 'placeholder="اكتب رسالة" aria-label="رسالة"').replace('</input>', ''), icon_button('send', 'إرسال', f'width: 52px; height: 52px; background: {BLUE}; color: #ffffff')), P)


def loan(key, line, state, color, share):
    return el('li', 'display: flex; gap: 16px; align-items: center; padding: 14px 0', cover(key, 66) + box('flex: 1', text(BOOKS[key][0], 17, 600, tag='h3'), text(line, 14, 400, SOFT), box(f'height: 8px; border-radius: 4px; background: {LINE}; margin: 8px 0 4px', box(f'height: 8px; border-radius: 4px; width: {share}%; background: {color}')), text(state, 14, 600, color)))


board('Shelf', 'رفّي', 390, 844,
    box('padding: 24px 20px 0; display: flex; justify-content: space-between; align-items: center', text('رفّي', 28, 700, tag='h1'), button(icon('plus', 20) + 'أضف كتاباً', extra='min-height: 48px; display: flex; align-items: center; gap: 6px; padding: 0 16px')) +
    box(f'margin-top: 18px; background: {SKY}; padding: 20px 20px 0', box('display: flex; align-items: flex-end; gap: 5px; height: 176px', spine('moon', 46, 164), spine('clock', 38, 146), spine('tree', 54, 172), box(f'width: 48px; height: 158px; box-sizing: border-box; border: 2px dashed {BLUE}; border-bottom: 0; border-radius: 4px 4px 0 0; display: flex; align-items: center; justify-content: center; flex: none', el('span', f'writing-mode: vertical-rl; font-size: 14px; font-weight: 600; color: {BLUE}', 'عند سامر')), spine('house', 42, 152)), box(f'height: 14px; margin: 0 -20px; background: {BLUE}')) +
    box('padding: 20px 20px 0', text('عندك الآن', 18, 700, tag='h2'), el('ul', 'list-style: none; margin: 0; padding: 0', loan('sea', 'من هالة', 'باقي ٩ أيام', GREEN, 36)), text('أعرته', 18, 700, extra='margin-top: 8px', tag='h2'), el('ul', 'list-style: none; margin: 0; padding: 0', loan('road', 'عند سامر', 'يعود غداً', '#b93a22', 93))) + nav('shelf'), P)


def field(label, value, idx):
    return box('', el('label', 'display: block; font-size: 15px; font-weight: 600; margin-bottom: 6px', label, f'for="f{idx}"'), el('input', f'width: 100%; height: 52px; box-sizing: border-box; border: 1.5px solid #8b8aa0; border-radius: 14px; padding: 0 14px; font: 400 16px {FONT}; color: {INK}', '', f'id="f{idx}" value="{value}"').replace('</input>', ''))


board('Add', 'إضافة كتاب', 390, 844,
    bar('أضف كتاباً') + box(f'margin: 6px 20px 0; height: 258px; background: {INK}; border-radius: 20px; position: relative; display: flex; align-items: center; justify-content: center', cover('tree', 132),
        *[box(f'position: absolute; {v}: 18px; {h}: 82px; width: 30px; height: 30px; box-sizing: border-box; border-{v}: 4px solid {SUN}; border-{h}: 4px solid {SUN}') for v in ('top', 'bottom') for h in ('left', 'right')]) +
    box('padding: 16px 20px 0; display: flex; flex-direction: column; gap: 16px', box(f'display: flex; gap: 8px; align-items: center; color: {GREEN}', icon('check', 22, GREEN, 3), text('تعرّفنا على الغلاف. تأكد من البيانات.', 15, 600)), field('العنوان', 'شجرة الحكايا', 1), field('الكاتب', 'رامي حداد', 2),
        box('', text('أطول مدة إعارة', 15, 600, extra='margin-bottom: 6px', tag='h2'), box('display: flex; gap: 10px', choice('أسبوع'), choice('أسبوعان'), choice('٣ أسابيع', True)))) +
    box('position: absolute; bottom: 28px; left: 20px; right: 20px', button('ضعه على رفّي', extra='width: 100%')), P)

# ---------- raff: thinking ----------


def phone(name, scale):
    inner = BOARDS[name]['html'].split('<!--design-->')[1].split('<!--end-->')[0]
    return box(f'width: {390 * scale:.0f}px; height: {844 * scale:.0f}px; flex: none; border-radius: {44 * scale:.0f}px; overflow: hidden; border: {10 * scale:.0f}px solid {INK}; background: #ffffff; box-shadow: 0 24px 50px rgba(10,14,60,.35)', box(f'width: 390px; height: 844px; transform: scale({scale}); transform-origin: top right', inner))


board('Cover', 'غلاف المشروع', 1440, 900,
    box('position: absolute; top: 0; bottom: 0; right: 72px; width: 560px; display: flex; flex-direction: column; justify-content: center; gap: 22px', el('p', f'margin: 0; font-family: Lalezar, {FONT}; font-size: 180px; line-height: 1; color: {SUN}', 'رفّ'), text('كل بيت في الحي فيه كتاب ينتظر قارئاً ثانياً', 38, 700, '#ffffff', 'line-height: 1.4', 'h1'), text('تصميم تجربة وواجهات تطبيق لتبادل الكتب بين الجيران: من الاكتشاف حتى إعادة الكتاب.', 20, 400, '#dfe3ff', 'line-height: 1.7')) +
    box('position: absolute; left: 90px; top: 70px; display: flex; gap: 34px', phone('Main', .86), box('margin-top: 96px', phone('Detail', .86))), P, BLUE, '#ffffff')

steps = [('يفتح التطبيق', 'يرى رفّ كتب الحي، لا قائمة فارغة', 'استكشف'), ('يختار كتاباً', 'يعرف من يملكه وكم يبعد', 'تفاصيل الكتاب'), ('يطلبه', 'المدة والمكان ورسالة جاهزة في شاشة واحدة', 'طلب الاستعارة'), ('يستلمه', 'الموعد مثبّت فوق المحادثة', 'المحادثة'), ('يعيده', 'شريط الوقت يذكّر الطرفين', 'رفّي')]
board('Flow', 'مسار المستخدم', 1440, 620,
    box('padding: 64px 72px 0', text('من الفضول إلى الإعادة في خمس خطوات', 40, 700, tag='h1'), text('المسار الأساسي للمستعير. تحت كل خطوة السؤال الذي تجيب عنه الشاشة.', 18, 400, SOFT, 'margin-top: 6px')) +
    box('padding: 56px 72px 0; display: flex; gap: 0', *[box('flex: 1; position: relative; padding-left: 24px', box(f'height: 6px; background: {BLUE}; margin-left: -24px'), box(f'width: 34px; height: 34px; border-radius: 50%; background: {SUN}; border: 6px solid {BLUE}; box-sizing: border-box; margin-top: -20px; position: relative'), text(a, 24, 700, extra='margin-top: 18px', tag='h2'), text(b, 17, 400, INK, 'margin-top: 6px; min-height: 80px'), text(f'شاشة {c}', 15, 600, BLUE, 'margin-top: 10px')) for a, b, c in steps]) +
    box(f'position: absolute; bottom: 0; left: 0; right: 0; background: {SKY}; padding: 26px 72px; display: flex; gap: 18px; align-items: baseline', text('إذا تأخر الكتاب', 18, 700, tag='h2'), text('يصل تذكير للمستعير قبل يوم، ويستطيع طلب تمديد يوافق عليه صاحب الكتاب. لا غرامات ولا كلمات محرجة.', 17)), P)


def grey(style, *inner):
    return box(f'background: #d9dae3; border-radius: 8px; {style}', *inner)


def wire(title, note, *inner):
    return box('width: 300px', box('width: 300px; height: 560px; box-sizing: border-box; border: 2px solid #77768c; border-radius: 26px; padding: 20px; display: flex; flex-direction: column; gap: 14px; background: #ffffff', *inner), text(title, 20, 700, extra='margin-top: 18px', tag='h2'), text(note, 16, 400, SOFT, 'margin-top: 4px'))


w_row = box('display: flex; gap: 12px; align-items: center', grey('width: 44px; height: 62px; flex: none'), box('flex: 1; display: flex; flex-direction: column; gap: 8px', grey('height: 14px; width: 70%'), grey('height: 10px; width: 45%')))
board('Wireframes', 'المخططات الأولية', 1440, 880,
    box('padding: 56px 72px 0', text('الترتيب قبل الألوان', 40, 700, tag='h1'), text('أربعة قرارات في الهيكل حددت شكل الشاشات.', 18, 400, SOFT, 'margin-top: 6px')) +
    box('padding: 40px 72px 0; display: flex; justify-content: space-between',
        wire('الرفّ أولاً', 'الكتب ظاهرة قبل أي بحث أو تسجيل.', grey('height: 42px'), box('display: flex; gap: 6px; align-items: flex-end; height: 190px; border-bottom: 8px solid #77768c', grey('width: 92px; height: 140px'), *[grey(f'width: 28px; height: {h}px') for h in (170, 150, 180, 160, 172)]), w_row, w_row, w_row),
        wire('صاحب الكتاب قبل الزر', 'الثقة بالشخص تسبق قرار الطلب.', box('display: flex; justify-content: center', grey('width: 150px; height: 225px')), grey('height: 20px; width: 60%'), grey('height: 12px'), grey('height: 12px; width: 80%'), box('display: flex; gap: 10px; align-items: center; border: 2px solid #77768c; border-radius: 12px; padding: 10px', grey('width: 40px; height: 40px; border-radius: 50%'), grey('height: 14px; width: 120px')), grey('height: 48px; margin-top: auto; background: #77768c')),
        wire('طلب في شاشة واحدة', 'خيارات جاهزة بدل الكتابة والتنقل.', grey('height: 64px'), box('display: flex; gap: 8px', *[grey('height: 48px; flex: 1' + ('; background: #77768c' if i == 1 else '')) for i in range(3)]), grey('height: 60px'), grey('height: 60px'), grey('height: 96px'), grey('height: 48px; margin-top: auto; background: #77768c')),
        wire('الموعد لا يضيع', 'بطاقة التسليم ثابتة فوق الرسائل.', grey('height: 130px; background: #a9a8ba'), grey('height: 46px; width: 70%'), grey('height: 46px; width: 62%; align-self: flex-end'), grey('height: 38px; width: 50%'), grey('height: 46px; margin-top: auto'))), P, '#f6f6fa')


def swatch(hexa, name, use, dark):
    return box(f'flex: 1; background: {hexa}; color: {"#ffffff" if dark else INK}; padding: 18px; min-height: 150px; box-sizing: border-box; display: flex; flex-direction: column; justify-content: flex-end', text(name, 18, 700), text(use, 15), el('span', 'font-size: 14px; direction: ltr; text-align: right', hexa.upper()))


board('System', 'نظام التصميم', 1440, 890,
    box('display: flex', swatch(BLUE, 'أزرق الرفّ', 'الأزرار والروابط', True), swatch(INK, 'حبر', 'النصوص', True), swatch(SUN, 'شمس', 'المواعيد فقط', False), swatch(GREEN, 'أخضر', 'وقت كافٍ', True), swatch('#b93a22', 'أحمر', 'موعد قريب', True), swatch(SKY, 'سماء', 'خلفية الرفّ', False)) +
    box('display: flex; gap: 72px; padding: 52px 72px 0',
        box('width: 400px', text('الخط', 24, 700, tag='h2'), el('p', f'margin: 8px 0 0; font-family: Lalezar, {FONT}; font-size: 64px; line-height: 1.2', 'حارس القمر'), text('Lalezar لأغلفة الكتب والاسم فقط', 15, 400, SOFT), text('كتب على بعد خطوات', 28, 700, extra='margin-top: 18px'), text('عنوان ٢٨، وزن ٧٠٠', 15, 400, SOFT), text('امرأة تعود إلى قريتها الساحلية.', 16, extra='margin-top: 12px'), text('نص ١٦، وزن ٤٠٠', 15, 400, SOFT), text('Readex Pro لكل الواجهة، ولا شيء أصغر من ١٣.', 16, 500, extra='margin-top: 18px')),
        box('width: 400px; display: flex; flex-direction: column; gap: 14px', text('الأزرار والحقول', 24, 700, tag='h2'), button('اطلب استعارته'), button('ليس الآن', 'line'), box('display: flex; gap: 10px', choice('أسبوع'), choice('أسبوعان', True)), field('العنوان', 'شجرة الحكايا', 9), text('كل هدف لمس ٤٤ نقطة أو أكثر.', 15, 400, SOFT)),
        box('flex: 1', text('الكتب', 24, 700, tag='h2'), box('display: flex; align-items: flex-end; gap: 5px; margin-top: 16px', cover('moon', 104), cover('clock', 104), spine('sea', 42, 156)), box(f'height: 14px; background: {BLUE}'), text('الغلاف للكتاب المختار، والكعب للتصفح السريع. الأغلفة والعناوين من تأليفنا للعرض.', 15, 400, SOFT, 'margin-top: 12px'))) +
    box(f'position: absolute; bottom: 0; left: 0; right: 0; padding: 32px 72px; background: #f1f2f7; display: flex; gap: 56px', *[box('flex: 1', text(a, 18, 700, tag='h2'), text(b, 16, 400, INK, 'margin-top: 4px')) for a, b in (('اللون ليس وحده', 'حالة الإعارة لها نص وشريط، فلا تعتمد على تمييز الأحمر والأخضر.'), ('من اليمين لليسار', 'سهم الرجوع والمحادثة والتقدّم كلها معكوسة لتناسب العربية.'), ('ما لم نختبره بعد', 'هذه افتراضات تصميم. الخطوة التالية تجربة المسار مع خمسة قرّاء.'))]), P)

if __name__ == '__main__':
    out = os.path.join(HERE, 'source')
    os.makedirs(out, exist_ok=True)
    for name, b in BOARDS.items():
        open(os.path.join(out, name + '.html'), 'w').write(b['html'])
