"""
Юзабилити-тест бланкі (python-docx). Іске қосу:  python build_usability_form.py
Нәтиже: usability_form.docx — әр қатысушыға жеке бланк (бақылаушы парағы + SUS сауалнамасы).
"""
from pathlib import Path

from docx import Document
from docx.enum.table import WD_TABLE_ALIGNMENT
from docx.enum.text import WD_ALIGN_PARAGRAPH
from docx.oxml import OxmlElement
from docx.oxml.ns import qn
from docx.shared import Cm, Pt, RGBColor

HERE = Path(__file__).parent
FONT = 'Times New Roman'
PARTICIPANTS = 2

TASKS = [
    ('T1', 'Тіркеліп, «Курстық жұмыс» тапсырмасын жоғары басымдықпен құрыңыз.', '≤ 2 мин'),
    ('T2', 'Осы тапсырмаға таймерді қосып, 1 минуттан кейін тоқтатыңыз.', '≤ 30 с'),
    ('T3', 'Кеше 45 минут жұмыс істегеніңізді ұмытып кеттіңіз. Осы уақытты қолмен енгізіңіз.', '≤ 1 мин'),
    ('T4', '«Жүгіру» әдетін құрып, оны бүгін орындалды деп белгілеңіз.', '≤ 1 мин'),
    ('T5', 'Өткен аптада қай санатқа ең көп уақыт кеткенін табыңыз.', '≤ 1 мин'),
    ('T6', 'Бір ұсынысты оқып, оны «оқылды» деп белгілеңіз.', '≤ 30 с'),
]

SUS = [
    'Бұл жүйені жиі қолданғым келеді деп ойлаймын.',
    'Жүйе қажетсіз күрделі болып көрінді.',
    'Жүйені қолдану оңай болды.',
    'Бұл жүйені қолдану үшін маған техникалық маманның көмегі қажет болады.',
    'Жүйенің әртүрлі функциялары бір-бірімен жақсы үйлескен.',
    'Жүйеде сәйкессіздіктер тым көп.',
    'Көпшілік бұл жүйені өте тез үйренеді деп ойлаймын.',
    'Жүйені қолдану өте қолайсыз болды.',
    'Жүйені қолданғанда өзіме сенімді болдым.',
    'Жүйемен жұмыс істей бастау үшін көп нәрсені үйренуім керек болды.',
]

BOX = '☐'

doc = Document()
sec = doc.sections[0]
sec.page_height, sec.page_width = Cm(29.7), Cm(21.0)
sec.left_margin = sec.right_margin = Cm(2.0)
sec.top_margin = sec.bottom_margin = Cm(1.8)

normal = doc.styles['Normal']
normal.font.name = FONT
normal.font.size = Pt(12)
normal.font.color.rgb = RGBColor(0, 0, 0)
rfonts = normal.element.get_or_add_rPr().get_or_add_rFonts()
for a in ('w:ascii', 'w:hAnsi', 'w:cs', 'w:eastAsia'):
    rfonts.set(qn(a), FONT)
normal.paragraph_format.space_before = Pt(0)
normal.paragraph_format.space_after = Pt(4)


def p(text='', bold=False, size=None, align=None, after=None, italic=False):
    para = doc.add_paragraph()
    if _break_next[0]:
        para.paragraph_format.page_break_before = True
        _break_next[0] = False
    if align:
        para.alignment = align
    if after is not None:
        para.paragraph_format.space_after = Pt(after)
    parts = text.split('**')
    for i, part in enumerate(parts):
        if part:
            r = para.add_run(part)
            r.bold = bold or i % 2 == 1
            r.italic = italic
            if size:
                r.font.size = Pt(size)
    return para


def shade(cell, color='E7E6E6'):
    shd = OxmlElement('w:shd')
    shd.set(qn('w:val'), 'clear')
    shd.set(qn('w:color'), 'auto')
    shd.set(qn('w:fill'), color)
    cell._tc.get_or_add_tcPr().append(shd)


def table(head, rows, widths, size=11, height=None, center_cols=()):
    t = doc.add_table(rows=1 + len(rows), cols=len(head))
    t.style = 'Table Grid'
    t.alignment = WD_TABLE_ALIGNMENT.CENTER
    for r_i, row in enumerate([head] + rows):
        tr = t.rows[r_i]
        if height and r_i > 0:
            tr.height = Cm(height)
        for c_i, val in enumerate(row):
            cell = tr.cells[c_i]
            cell.width = Cm(widths[c_i])
            para = cell.paragraphs[0]
            para.paragraph_format.space_after = Pt(0)
            if r_i == 0 or c_i in center_cols:
                para.alignment = WD_ALIGN_PARAGRAPH.CENTER
            run = para.add_run(val)
            run.font.size = Pt(size)
            if r_i == 0:
                run.bold = True
                shade(cell)
    doc.add_paragraph().paragraph_format.space_after = Pt(2)
    return t


_break_next = [False]


def page_break():
    # Келесі абзац жаңа беттен басталады (бос абзац қоспай — артық бос бет болмас үшін)
    _break_next[0] = True


def lines(n):
    for _ in range(n):
        p('_' * 80, after=6)


def participant(n):
    # ---------------------------------------------------- 1-парақ: бақылаушы
    p('ActivityMind — юзабилити-тест бланкі', bold=True, size=15, align=WD_ALIGN_PARAGRAPH.CENTER, after=2)
    p('Қатысушы %d  ·  бақылаушы парағы' % n, size=12, align=WD_ALIGN_PARAGRAPH.CENTER, after=10)

    table(['Қатысушы', 'Рөлі (персона)', 'Күні', 'Құрылғы / браузер'],
          [['', BOX + ' студент   ' + BOX + ' әзірлеуші   ' + BOX + ' басқа', '', '']],
          widths=[4.5, 5.5, 2.8, 4.2], height=0.9)

    p('**Бақылаушыға арналған нұсқау.** Сессия 15–20 минут. Қатысушыға тапсырмаларды кезекпен оқып беріңіз, '
      'әр тапсырманы бастағанда секундомерді қосыңыз. Қатысушыдан ойын дауыстап айтуды өтініңіз '
      '(think-aloud). Көмекті тек ол 1 минуттан артық тұрып қалғанда беріңіз және оны «көмекпен» деп белгілеңіз. '
      'T1–T4 жаңа аккаунтта орындалады; T5–T6 үшін деректері бар демо-аккаунтқа кіргізіңіз '
      '(жаңа аккаунтта апталық статистика мен ұсыныстар әлі жоқ).', after=8)

    rows = []
    for code, text, goal in TASKS:
        rows.append([code, text, goal, '', BOX + ' иә\n' + BOX + ' көмекпен\n' + BOX + ' жоқ', '', ''])
    table(['№', 'Тапсырма', 'Мақсат', 'Уақыт', 'Орындалды', 'Қате', 'Ескертпе (қай жерде қиналды)'],
          rows, widths=[1.0, 5.4, 1.6, 1.5, 2.5, 1.2, 3.8], size=10, height=1.6, center_cols=(0, 2))

    p('**Байқалған мәселелер және қатысушының сөздері:**', after=6)
    lines(5)

    page_break()

    # ---------------------------------------------------- 2-парақ: SUS
    p('SUS сауалнамасы (System Usability Scale)', bold=True, size=15, align=WD_ALIGN_PARAGRAPH.CENTER, after=2)
    p('Қатысушы %d  ·  қатысушы өзі толтырады' % n, align=WD_ALIGN_PARAGRAPH.CENTER, after=8)
    p('Әр тұжырымға қаншалықты келісетініңізді белгілеңіз: 1 — мүлдем келіспеймін, 5 — толық келісемін. '
      'Көп ойланбай, бірінші ойыңызды белгілеңіз.', after=8)

    rows = [[str(i), q, BOX, BOX, BOX, BOX, BOX] for i, q in enumerate(SUS, 1)]
    table(['№', 'Тұжырым', '1', '2', '3', '4', '5'], rows,
          widths=[0.9, 11.1, 1.0, 1.0, 1.0, 1.0, 1.0], size=11, height=0.95, center_cols=(0, 2, 3, 4, 5, 6))

    p('**Қосымша сұрақтар:**', after=4)
    p('1. ActivityMind-та сізге не ұнады?', after=4)
    lines(2)
    p('2. Не түсініксіз болды немесе не кедергі келтірді?', after=4)
    lines(2)
    p('3. Нені өзгертер едіңіз?', after=4)
    lines(2)

    p('**SUS балын есептеу (бақылаушы толтырады).** Тақ сұрақтар (1, 3, 5, 7, 9): балл − 1. '
      'Жұп сұрақтар (2, 4, 6, 8, 10): 5 − балл. Барлығын қосып, 2,5-ке көбейтіңіз. '
      'Нәтиже 0–100; 68-ден жоғары — орташадан жақсы, мақсат ≥ 70.', size=11, after=6)
    table(['Тақ сұрақтар қосындысы', 'Жұп сұрақтар қосындысы', 'Жалпы × 2,5 = SUS балы'],
          [['', '', '']], widths=[5.6, 5.6, 5.8], height=0.9)


for i in range(1, PARTICIPANTS + 1):
    if i > 1:
        page_break()
    participant(i)

out = HERE / 'usability_form.docx'
doc.save(out)
print('saved', out)
