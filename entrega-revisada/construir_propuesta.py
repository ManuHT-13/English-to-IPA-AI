"""Genera propuesta-revisada.docx (una página); luego: soffice --convert-to pdf."""
import pathlib

from docx import Document
from docx.enum.table import WD_TABLE_ALIGNMENT
from docx.oxml import OxmlElement
from docx.oxml.ns import qn
from docx.shared import Cm, Pt

AQUI = pathlib.Path(__file__).parent
doc = Document()
s = doc.sections[0]
s.page_height, s.page_width = Cm(29.7), Cm(21.0)
s.top_margin = s.bottom_margin = Cm(1.2)
s.left_margin = s.right_margin = Cm(1.5)

normal = doc.styles['Normal']
normal.font.name = 'Liberation Sans'
normal.font.size = Pt(9.5)
normal.paragraph_format.space_after = Pt(1.5)
normal.paragraph_format.line_spacing = 1.0


def parrafo(*trozos, antes=0):
    """trozos: str (normal) o (str, 'b'|'i')."""
    p = doc.add_paragraph()
    p.paragraph_format.space_before = Pt(antes)
    for t in trozos:
        if isinstance(t, tuple):
            r = p.add_run(t[0])
            r.bold, r.italic = 'b' in t[1], 'i' in t[1]
        else:
            p.add_run(t)
    return p


def apartado(numero, titulo, *trozos):
    return parrafo((f'{numero}. {titulo}. ', 'b'), *trozos, antes=2)


t = parrafo(('Propuesta revisada · Tarea 9, G2P: el vocabulario técnico de la carrera, del inglés escrito al AFI', 'b'))
t.runs[0].font.size = Pt(11)
parrafo('Manuel Hernando Torres y Omar Ouahri Vigil · PLE 2026-27 · Segundo anotador: el uno del otro '
        '(cada uno transcribe por su cuenta las mismas 20 palabras).')

apartado(1, 'La tarea',
         'Pasar una palabra inglesa escrita a su pronunciación en el alfabeto fonético internacional (AFI), '
         'inglés de EE. UU.: ', ('queue', 'i'), ' → kju. Nos interesan las palabras de informática, que mezclan '
         'siglas, nombres de herramientas recientes y grafías irregulares.')
apartado(2, 'Los datos',
         'Entre 100 y 150 palabras del vocabulario de la carrera, elegidas por nosotros, de tres tipos: ',
         ('siglas', 'b'), ' (SQL, CPU, API), ', ('nombres nuevos', 'b'), ' (PyTorch, GitHub, Kubernetes) y ',
         ('grafías engañosas', 'b'), ' (queue, daemon, algorithm). Fichero ', ('casos.tsv', 'i'),
         ' con columnas palabra, afi, tipo. Ya hechas: las 15 de la tabla.')
apartado(3, 'La herramienta clásica',
         ('espeak-ng', 'b'), ' (', ('-v en-us --ipa', 'i'), '): diccionario de excepciones más reglas de letra a sonido.')
apartado(4, 'La moderna',
         ('ByT5 de CharsiuG2P', 'b'), ' (', ('charsiu/g2p_multilingual_byT5_small_100', 'i'),
         ', ', ('<eng-us>', 'i'), '): Transformer que lee byte a byte, entrenado con diccionarios de cien lenguas. '
         'Si sobra tiempo, un chat (cuaderno, §4b) con el mismo prompt, medido igual.')
apartado(5, 'La medida y el oro',
         'El oro lo transcribimos a mano antes de mirar ninguna salida, con una convención escrita: transcripción '
         'amplia, inventario del CMU Pronouncing Dictionary en AFI, sin acentos ni ː; ', ('r', 'i'), ' y ', ('ɚ', 'i'),
         ' para la vocal con r (tónica o átona); ', ('əl/ən', 'i'), ' para l/n silábicas; siglas deletreadas letra a letra. '
         'Antes de medir, la misma ', ('normalización', 'b'), ' a las dos herramientas (fijada antes de ejecutarlas): '
         'ɫ→l, ɾ→t, ɝ/ɜ/ər→ɚ, ᵻ→ɪ, ɐ→ə, ɹ→r, ɡ→g. No normalizamos ə/ʌ ni ɑ/ɔ: se discuten al clasificar. ',
         ('Medida principal: PER por fonema', 'b'), ' (distancia de edición sobre la transcripción partida en fonemas; '
         'diptongos y africadas, aɪ tʃ dʒ…, cuentan como uno); damos también el PER por símbolo del cuaderno '
         '(jiwer.cer) y el % de palabras exactas. Con el oro completo, remuestreo (bootstrap) para ver si la diferencia es real.')

apartado(6, 'Lo probado: el cuaderno de arranque con 15 palabras nuestras',
         '(', ('tarea-9-fonetica-nuestros-casos.ipynb', 'i'), ', ejecutado). Normalizado; ✗ = no coincide con el oro; grafía = grafía engañosa.')

FILAS = [
    ('SQL', 'sigla', 'ɛskjuɛl', 'ɛskjuɛl', 'sikjulɛt ✗'),
    ('CPU', 'sigla', 'sipiju', 'sipiju', 'sipiju'),
    ('API', 'sigla', 'eɪpiaɪ', 'eɪpiaɪ', 'eɪpiaɪ'),
    ('PyTorch', 'nueva', 'paɪtɔrtʃ', 'paɪtɔrtʃ', 'paɪtɔrk ✗'),
    ('GitHub', 'nueva', 'gɪthʌb', 'gɪthʌb', 'dʒɪthəb ✗'),
    ('Kubernetes', 'nueva', 'kubɚnɛtiz', 'kubɚnɛtiz', 'kjubɚnits ✗'),
    ('NumPy', 'nueva', 'nʌmpaɪ', 'nʌmpaɪ', 'nəmpaɪə ✗'),
    ('Linux', 'nueva', 'lɪnəks', 'lɪnʌks ✗', 'laɪnəks ✗'),
    ('queue', 'grafía', 'kju', 'kju', 'kjuə ✗'),
    ('cache', 'grafía', 'kæʃ', 'kæʃ', 'kæʃ'),
    ('daemon', 'grafía', 'dimən', 'dimən', 'dimən'),
    ('tuple', 'grafía', 'tupəl', 'tupəl', 'tupəl'),
    ('sudo', 'grafía', 'sudu', 'sudoʊ ✗', 'sudoʊ ✗'),
    ('regex', 'grafía', 'rɛdʒɛks', 'rɪdʒɛks ✗', 'rɛgɛks ✗'),
    ('algorithm', 'grafía', 'ælgɚɪðəm', 'ælgɚɪθəm ✗', 'ælgɚɪðəm'),
]


def sin_bordes_internos(tabla):
    tbl = tabla._tbl
    pr = tbl.tblPr
    b = OxmlElement('w:tblBorders')
    for lado in ('top', 'bottom', 'insideH'):
        e = OxmlElement(f'w:{lado}')
        e.set(qn('w:val'), 'single')
        e.set(qn('w:sz'), '2')
        e.set(qn('w:color'), '999999')
        b.append(e)
    pr.append(b)


# Una tabla plana de 11 columnas: dos mitades (8 + 7 filas) y un hueco en medio.
ANCHOS = (1.75, 1.35, 1.8, 1.85, 1.95, 0.35, 1.55, 1.55, 1.8, 1.95, 1.95)
tabla = doc.add_table(rows=9, cols=11)
tabla.alignment = WD_TABLE_ALIGNMENT.CENTER
tabla.autofit = False
sin_bordes_internos(tabla)
fijo = OxmlElement('w:tblLayout')
fijo.set(qn('w:type'), 'fixed')
tabla._tbl.tblPr.append(fijo)
margenes = OxmlElement('w:tblCellMar')
for lado in ('left', 'right'):
    m = OxmlElement(f'w:{lado}')
    m.set(qn('w:w'), '40')
    m.set(qn('w:type'), 'dxa')
    margenes.append(m)
tabla._tbl.tblPr.append(margenes)
for col, ancho in zip(tabla.columns, ANCHOS):
    col.width = Cm(ancho)
grid = tabla._tbl.tblGrid
for gc, ancho in zip(grid.findall(qn('w:gridCol')), ANCHOS):
    gc.set(qn('w:w'), str(int(ancho * 567)))
for mitad, filas in enumerate([FILAS[:8], FILAS[8:]]):
    desde = 6 * mitad
    for j, cab in enumerate(['palabra', 'tipo', 'oro', 'espeak', 'ByT5']):
        tabla.cell(0, desde + j).text = cab
        tabla.cell(0, desde + j).paragraphs[0].runs[0].bold = True
    for i, fila in enumerate(filas, start=1):
        for j, valor in enumerate(fila):
            tabla.cell(i, desde + j).text = valor
for fila in tabla.rows:
    for c, ancho in zip(fila.cells, ANCHOS):
        c.width = Cm(ancho)
        for par in c.paragraphs:
            par.paragraph_format.space_after = Pt(0)
            for r in par.runs:
                r.font.size = Pt(8.5)

parrafo(('PER por fonema: espeak-ng 4,8 %, ByT5 20,5 %', 'b'), ' (por símbolo: 5,6 % y 23,6 %). Palabras exactas: 73 % y 40 %. '
        'Por tipo, espeak-ng / ByT5: siglas 0 % / 23,5 %; nuevas 3,1 % / 31,2 %; engañosas 8,8 % / 8,8 %. '
        'Son 15 palabras: orientativo, no concluyente.', antes=3)

apartado(7, 'Los fallos: lo que esperábamos y lo que salió',
         ('(1) Siglas', 'b'), ': esperábamos que espeak-ng las deletrease y ByT5 no. Se cumple a medias: espeak-ng deletrea las tres '
         '(en mayúsculas), ByT5 deletrea CPU y API pero inventa SQL. ', ('(2) Nombres nuevos', 'b'), ': se cumple; ByT5 '
         'inventa sonidos, y espeak-ng acierta porque parte las palabras por las mayúsculas (', ('pˈaɪ tˈɔːɹtʃ', 'i'), '). ',
         ('(3) Grafías engañosas', 'b'), ': esperábamos que fallasen las reglas de espeak-ng; ', ('no se cumple', 'b'),
         ': queue, cache y daemon están en su diccionario, y empatan. Dos fallos de cada una, tal cual:')

for txt in [
    [('espeak-ng · algorithm ', 'b'), '→ ', ('ˈælɡɚɹˌɪθəm', 'i'), ': ð→θ, ', ('pronunciación', 'b'), ': lee la ', ('th', 'i'),
     ' sorda, como en ', ('think', 'i'), '.'],
    [('espeak-ng · Linux ', 'b'), '→ ', ('lˈɪnʌks', 'i'), ': ə→ʌ en sílaba átona, ', ('notación', 'b'),
     ': espeak-ng escribe ʌ para la vocal reducida; normalizaremos ʌ→ə en sílaba átona (regla nueva, que escribimos y aplicamos a las dos).'],
    [('ByT5 · PyTorch ', 'b'), '→ ', ('ˈpaɪˈtɔɹk', 'i'), ': tʃ→k, ', ('pronunciación', 'b'), ': lee la ', ('ch', 'i'),
     ' como en ', ('chorus', 'i'), ' o en alemán; otra palabra.'],
    [('ByT5 · queue ', 'b'), '→ ', ('ˈkjuə', 'i'), ': inserta ə, ', ('pronunciación', 'b'), ': pronuncia la ', ('-ue', 'i'),
     ' muda (también NumPy → ', ('nəmpaɪə', 'i'), ').'],
]:
    p = parrafo('• ', *txt)
    p.paragraph_format.left_indent = Cm(0.4)

parrafo(('Duda del oro: ', 'b'), 'en ', ('sudo', 'i'), ' las dos herramientas dicen ', ('sudoʊ', 'i'),
        ' y nuestro oro ', ('sudu', 'i'), '. No lo cambiamos a la vista de las salidas: lo decide el segundo anotador y la regla 4 '
        'de la convención (primera variante del CMU; si no está, la de clase).')

apartado(8, 'Segundo anotador y plan',
         'Los dos transcribimos por separado las mismas 20 palabras (', ('anotador_omar.tsv', 'i'), ', ', ('anotador_manuel.tsv', 'i'),
         '); el cuaderno (§6) da el PER entre los dos, que es el techo, y la lista de desacuerdos, que se discuten y aclaran por escrito '
         'en la convención. Después: el oro completo (100–150 palabras), las dos herramientas sobre todo él con el bootstrap, '
         'y los fallos clasificados (pronunciación o notación) por tipo de palabra.')

salida = AQUI / 'propuesta-revisada.docx'
doc.save(salida)
print('escrito', salida)
