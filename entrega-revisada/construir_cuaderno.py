"""Genera tarea-9-fonetica-nuestros-casos.ipynb a partir del cuaderno de arranque.

Se conservan las celdas del profesor (preparación, espeak-ng, ByT5, chat) y se
cambian: los casos (los nuestros), la normalización (fijada antes de medir),
la medida (por símbolo y por fonema) y el segundo anotador (con nuestros ficheros).
"""
import json
import pathlib

AQUI = pathlib.Path(__file__).parent
ORIGINAL = AQUI.parent / 'tarea-9-fonetica' / 'tarea-9-fonetica.ipynb'
DESTINO = AQUI / 'tarea-9-fonetica-nuestros-casos.ipynb'

nb = json.loads(ORIGINAL.read_text(encoding='utf-8'))
celdas = nb['cells']


def md(texto):
    return {'cell_type': 'markdown', 'metadata': {}, 'source': texto.strip('\n')}


def code(texto):
    return {'cell_type': 'code', 'metadata': {}, 'execution_count': None,
            'outputs': [], 'source': texto.strip('\n')}


def buscar(trozo):
    for i, c in enumerate(celdas):
        if trozo in ''.join(c['source']):
            return i
    raise KeyError(trozo)


# --- Cabecera -------------------------------------------------------------
celdas[0] = md('''
# Tarea 9 · G2P sobre nuestros casos: vocabulario técnico de la carrera

**Manuel Hernando Torres y Omar Ouahri Vigil** · PLE, propuesta revisada.

Es el cuaderno de arranque `tarea-9-fonetica`, ejecutado sobre **quince palabras
nuestras** (siglas, nombres de herramientas nuevas y grafías engañosas). Lo que
cambia respecto al original, celda a celda:

| | |
|---|---|
| **Los casos** | `datos/casos.tsv`: 15 palabras nuestras, con una columna `tipo` (sigla, nueva, engañosa) |
| **La convención del oro** | inglés de EE. UU., transcripción amplia, el inventario de fonemas del CMU Pronouncing Dictionary escrito en AFI (§1) |
| **La normalización** | ampliada y escrita **antes** de ejecutar las herramientas, igual para las dos (§2) |
| **La medida** | el PER del cuaderno (por símbolo) **y** el PER por fonema (diptongos y africadas cuentan como uno), y el % de palabras exactas (§2, §5) |
| **El segundo anotador** | los dos transcribimos por separado las mismas 20 palabras (`datos/anotador_*.tsv`, §6) |
''')

# --- Preparación: ficheros que lee ------------------------------------------
i = buscar("FICHEROS_QUE_LEE = ['datos/casos.tsv']")
celdas[i]['source'] = ''.join(celdas[i]['source']).replace(
    "FICHEROS_QUE_LEE = ['datos/casos.tsv']",
    "FICHEROS_QUE_LEE = ['datos/casos.tsv', 'datos/anotador_omar.tsv', 'datos/anotador_manuel.tsv']")

# --- §1 Los casos --------------------------------------------------------------
i = buscar('## 1. Los casos')
celdas[i] = md('''
## 1. Los casos: `datos/casos.tsv`, los nuestros

Quince palabras del vocabulario de la carrera, cinco de cada tipo de las tres
hipótesis de la propuesta:

* **sigla**: *SQL, CPU, API*: ¿las deletrea cada herramienta?
* **nueva**: *PyTorch, GitHub, Kubernetes, NumPy, Linux*: nombres que no están en un diccionario clásico.
* **engañosa**: *queue, cache, daemon, tuple, sudo, regex, algorithm*: letras mudas y grafías que no se leen como se escriben.

**Nuestra convención** (escrita antes de ejecutar nada, y la misma para los dos anotadores):

1. Inglés de **Estados Unidos**, transcripción **amplia** (fonemas, no alófonos): sin acentos (ˈ ˌ) ni vocal larga (ː).
2. El **inventario del CMU Pronouncing Dictionary**, escrito en AFI: vocales
   *i ɪ eɪ ɛ æ ɑ ɔ oʊ ʊ u ʌ ə ɚ aɪ aʊ ɔɪ*; consonantes *p b t d k g f v θ ð s z ʃ ʒ h tʃ dʒ m n ŋ l r j w*.
   La *r* se escribe **r**, la *g* **g**; la vocal con r, tónica o átona, **ɚ**; la *l* y la *n* silábicas, **əl** y **ən**; la *t* entre vocales, **t** (no la vibrante ɾ).
3. Las **siglas que se deletrean** se transcriben **letra a letra**, con el nombre inglés de cada letra (*SQL* → ɛs kju ɛl), aunque haya otra lectura (*sequel*).
4. Ante dos pronunciaciones normales, la primera del CMU Pronouncing Dictionary; si la palabra no está, la que usamos en clase.
''')

i = buscar("RUTA_DE_LOS_CASOS = 'datos/casos.tsv'")
celdas[i]['source'] = ''.join(celdas[i]['source']).replace(
    "AFI_DEL_ORO = [caso['afi'] for caso in CASOS]",
    "AFI_DEL_ORO = [caso['afi'] for caso in CASOS]\nTIPOS = [caso['tipo'] for caso in CASOS]")

# --- §2 La medida ----------------------------------------------------------
i = buscar('## 2. La medida')
celdas[i] = md('''
## 2. La medida: la tasa de error por fonema (PER), de dos maneras

**El PER** cuenta con la distancia de edición los símbolos **sustituidos**,
**borrados** e **insertados** para pasar de la salida al oro, divididos por los
del oro. Damos dos cuentas, y decimos cuál es la principal:

* `per(...)`: la del cuaderno, `jiwer.cer`, **cada símbolo del AFI cuenta uno** (/oʊ/, /dʒ/ cuentan dos).
* `per_fonemas(...)` (**la principal**): antes de medir, `fonemas(texto)` parte la
  transcripción en fonemas, con **los diptongos y las africadas como uno solo**
  (*aɪ aʊ ɔɪ eɪ oʊ tʃ dʒ*), y se mide con `jiwer.wer` sobre esas listas.

Además, el **% de palabras exactas**: lo que nota quien escucha.

**La normalización, fijada antes de ejecutar las herramientas** (y aplicada a
las dos y a los anotadores por igual). Al quitar/cambiar del cuaderno añadimos
lo que es **notación**, no pronunciación, según la ficha (§7) y nuestra convención:

| antes | después | por qué |
|---|---|---|
| ɫ | l | la *l* oscura es un alófono de /l/ |
| ɾ | t | la *t* vibrante entre vocales es un alófono de /t/ |
| ɝ, ɜr, ɜ, ər | ɚ | la vocal con r, tónica o átona, es un solo fonema en el CMU |
| ᵻ | ɪ | espeak-ng escribe así la /ɪ/ átona |
| ɐ | ə | espeak-ng escribe así la vocal reducida |
| l̩, n̩ | əl, ən | consonante silábica = schwa + consonante en el CMU |
| ʧ, ʤ | tʃ, dʒ | ligaduras tipográficas |

Lo que **no** normalizamos, porque puede ser error de verdad: /ə/ frente a /ʌ/ y
/ɪ/, /ɑ/ frente a /ɔ/ (en EE. UU. se confunden en muchos hablantes: lo
contaremos aparte al clasificar los fallos).
''')

i = buscar('def normalizar_afi')
celdas[i] = code('''
import jiwer

QUITAR = ['ˈ', 'ˌ', 'ː', ' ', '.', '-', '/', '(', ')']
# El orden importa: las secuencias largas, antes que sus símbolos sueltos.
CAMBIAR = {
    'ɹ': 'r', 'ɡ': 'g', 'ʧ': 'tʃ', 'ʤ': 'dʒ',              # una sola forma por símbolo (del cuaderno, y ligaduras)
    'ɫ': 'l', 'ɾ': 't',                                     # alófonos
    'l̩': 'əl', 'n̩': 'ən',                                   # consonantes silábicas
    'ɝr': 'ɚ', 'ɜr': 'ɚ', 'ɚr': 'ɚ', 'ər': 'ɚ', 'ɝ': 'ɚ', 'ɜ': 'ɚ',   # la vocal con r
    'ᵻ': 'ɪ', 'ɐ': 'ə',                                     # vocales átonas de espeak-ng
}
UNIDADES = ['aɪ', 'aʊ', 'ɔɪ', 'eɪ', 'oʊ', 'tʃ', 'dʒ']        # cuentan como un fonema


def normalizar_afi(texto: str) -> str:
    """El AFI sin acentos ni vocales largas, con nuestra convención (ver la tabla de arriba)."""
    for marca in QUITAR:
        texto = texto.replace(marca, '')
    for antes, despues in CAMBIAR.items():
        texto = texto.replace(antes, despues)
    return texto


def fonemas(texto: str) -> list:
    """La transcripción normalizada, partida en fonemas: aɪ, tʃ… cuentan como uno."""
    texto, lista, i = normalizar_afi(texto), [], 0
    while i < len(texto):
        doble = texto[i:i + 2]
        if doble in UNIDADES:
            lista.append(doble)
            i += 2
        else:
            lista.append(texto[i])
            i += 1
    return lista


def per(transcripciones: list, correctas: list) -> float:
    """El PER del cuaderno, en %: cada símbolo del AFI cuenta uno."""
    limpias = [normalizar_afi(texto) for texto in transcripciones]
    correctas_limpias = [normalizar_afi(texto) for texto in correctas]
    return 100 * jiwer.cer(correctas_limpias, limpias)


def per_fonemas(transcripciones: list, correctas: list) -> float:
    """El PER por fonema, en %: la medida principal."""
    hipotesis = [' '.join(fonemas(texto)) for texto in transcripciones]
    referencia = [' '.join(fonemas(texto)) for texto in correctas]
    return 100 * jiwer.wer(referencia, hipotesis)


def exactas(transcripciones: list, correctas: list) -> float:
    """El % de palabras enteras bien, tras normalizar."""
    bien = sum(fonemas(a) == fonemas(b) for a, b in zip(transcripciones, correctas))
    return 100 * bien / len(correctas)


print(fonemas('nˈaɪt'), fonemas('dʒˈʌdʒ'), fonemas('ˈælɡɚɹˌɪðəm'))
''')

# --- §5 Tabla --------------------------------------------------------------
i = buscar('per_espeak = per(de_espeak, AFI_DEL_ORO)')
celdas[i] = code('''
print(f'{"":12}{"PER símbolo":>13}{"PER fonema":>12}{"exactas":>10}')
for nombre, salidas in [('espeak-ng', de_espeak), ('ByT5', de_byt5)]:
    print(f'{nombre:12}{per(salidas, AFI_DEL_ORO):>12.1f}%{per_fonemas(salidas, AFI_DEL_ORO):>11.1f}%'
          f'{exactas(salidas, AFI_DEL_ORO):>9.1f}%')

print()
print('Por tipo de palabra (PER por fonema):')
for tipo in dict.fromkeys(TIPOS):
    indices = [k for k, t in enumerate(TIPOS) if t == tipo]
    oro = [AFI_DEL_ORO[k] for k in indices]
    e = per_fonemas([de_espeak[k] for k in indices], oro)
    b = per_fonemas([de_byt5[k] for k in indices], oro)
    print(f'  {tipo:10} ({len(indices):2})  espeak-ng {e:6.1f}%   ByT5 {b:6.1f}%')

print()
print(f'{"palabra":12}{"oro":>12}{"espeak-ng":>14}{"ByT5":>14}')
for palabra, oro, de_uno, del_otro in zip(PALABRAS, AFI_DEL_ORO, de_espeak, de_byt5):
    marca_1 = ' ' if fonemas(de_uno) == fonemas(oro) else '✗'
    marca_2 = ' ' if fonemas(del_otro) == fonemas(oro) else '✗'
    print(f'{palabra:12}{normalizar_afi(oro):>12}{normalizar_afi(de_uno):>13}{marca_1}'
          f'{normalizar_afi(del_otro):>13}{marca_2}')
''')

celdas.insert(i + 1, md('''
### 5b. Las salidas tal cual, sin normalizar

Para copiar los fallos **tal cual** en la propuesta, y comprobar que la
normalización no esconde errores de verdad.
'''))
celdas.insert(i + 2, code('''
print(f'{"palabra":12}{"espeak-ng (crudo)":>22}{"ByT5 (crudo)":>18}')
for palabra, de_uno, del_otro in zip(PALABRAS, de_espeak, de_byt5):
    print(f'{palabra:12}{de_uno:>22}{del_otro:>18}')
'''))
celdas.insert(i + 3, md('''
### 5c. Cada palabra fallada, con sus errores

`jiwer.process_words` alinea los fonemas de la salida con los del oro y dice
qué se sustituyó (S), borró (B) o insertó (I). Con esto clasificamos cada fallo
en **pronunciación** (otra palabra) o **notación** (el mismo sonido escrito de otra manera).
'''))
celdas.insert(i + 4, code('''
def errores(salida: str, oro: str) -> list:
    """Las ediciones fonema a fonema para pasar del oro a la salida."""
    ref, hip = fonemas(oro), fonemas(salida)
    alineacion = jiwer.process_words(' '.join(ref), ' '.join(hip)).alignments[0]
    cambios = []
    for trozo in alineacion:
        r = ref[trozo.ref_start_idx:trozo.ref_end_idx]
        h = hip[trozo.hyp_start_idx:trozo.hyp_end_idx]
        if trozo.type == 'substitute':
            cambios += [f'S {a}→{b}' for a, b in zip(r, h)]
        elif trozo.type == 'delete':
            cambios += [f'B {a}' for a in r]
        elif trozo.type == 'insert':
            cambios += [f'I {b}' for b in h]
    return cambios


for nombre, salidas in [('espeak-ng', de_espeak), ('ByT5', de_byt5)]:
    print(f'== {nombre}')
    for palabra, oro, salida in zip(PALABRAS, AFI_DEL_ORO, salidas):
        cambios = errores(salida, oro)
        if cambios:
            print(f'  {palabra:12}{normalizar_afi(oro):>12} → {normalizar_afi(salida):<14} {", ".join(cambios)}')
'''))

# --- §6 Segundo anotador ------------------------------------------------------
i = buscar('afi_anotador_1 = ')
celdas[i] = code('''
# Cada uno transcribe por su cuenta, sin mirar lo del otro ni las herramientas,
# las mismas 20 palabras (las 15 de arriba y 5 más), siguiendo la convención de §1.
anotador_1 = leer_tsv('datos/anotador_omar.tsv')
anotador_2 = leer_tsv('datos/anotador_manuel.tsv')
assert [f['palabra'] for f in anotador_1] == [f['palabra'] for f in anotador_2], 'las mismas palabras, en el mismo orden'

hechas = [(a['palabra'], a['afi'].strip(), b['afi'].strip())
          for a, b in zip(anotador_1, anotador_2) if a['afi'].strip() and b['afi'].strip()]
if len(hechas) < len(anotador_1):
    print(f'Faltan transcripciones: {len(anotador_1) - len(hechas)} de {len(anotador_1)} palabras sin rellenar por alguno de los dos.')
if hechas:
    afi_1 = [h[1] for h in hechas]
    afi_2 = [h[2] for h in hechas]
    entre = per_fonemas(afi_2, afi_1)
    print(f'{len(hechas)} palabras.  PER por fonema de una persona contra la otra: {entre:.1f} %; acuerdo {100 - entre:.1f} %')
    print(f'Palabras idénticas: {exactas(afi_2, afi_1):.1f} %')
    for palabra, x, y in hechas:
        if fonemas(x) != fonemas(y):
            print(f'  desacuerdo  {palabra:12} Omar {normalizar_afi(x):12} Manuel {normalizar_afi(y)}')
''')

DESTINO.write_text(json.dumps(nb, ensure_ascii=False, indent=1), encoding='utf-8')
print('escrito', DESTINO)
