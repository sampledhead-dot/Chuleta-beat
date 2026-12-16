# Añade a Chuleta Beat la guía de TunerHead (afinador y detector de nota, acorde y escala de Sampled Head; antes SampledHead
# Tuner) y su unión con BassHead, como fichas, recetas y glosario. Idempotente: quita lo que empieza por tn- antes de añadir.
import json, sys
P = sys.argv[1]
s = open(P, encoding='utf-8').read()
CAT = 'TunerHead (afinador, acordes y escala)'
SRC = 'TunerHead 1.0 (Sampled Head)'
def F(id, tier, combo, buttons, action, goal, context='', ref='', caveat=None, dev='mpcm'):
    e = {"id": id, "dev": dev, "category": CAT, "tier": tier, "combo": combo, "action": action, "goal": goal,
         "context": context, "src": SRC, "ref": ref, "buttons": buttons}
    if caveat: e["caveat"] = caveat
    return e
fichas = [
 F("tn-install","essential",["Toca USB"],["USB"],"Instala TunerHead",
   "Copia TunerHead-1.0.0-melodee.zip, sin descomprimir, a Melodee/Plugins de la tarjeta (o súbelo en http://melodee.local › Device › Plug-ins) y reinicia la MPC.",
   "Melodee 0.9 o posterior en la MPC Sample.","LEEME.txt › Instalar"),
 F("tn-where","essential",["Pulsa MIXER","Pulsa ENCODER"],["MIXER","ENCODER"],"Dónde ponerlo: pads o entrada externa",
   "Es un EFECTO que escucha lo que pasa por su pista y lo deja pasar igual. Para lo que suena al pulsar los pads: en la cadena de la pista de los pads (o en el master). Para la entrada externa (guitarra, bajo, otra máquina): en una pista de audio con MONITOR encendido.",
   "","LEEME.txt › Dónde ponerlo",
   "Va en EFECTOS (SHIFT + KNOB FX), no en MIDI FX: en MIDI FX se queda con las notas de los pads, no suena nada y no lee nada."),
 F("tn-modes","essential",["Gira ENCODER","Pulsa ENCODER"],["ENCODER"],"Elige el modo con los presets",
   "Rueda + PUSH: Afinador, Afinar en silencio, Nota, Nota del bajo, Acordes, Acordes sin el bajo, Escala de la canción, Escala (toda la toma) y Escala del bajo. También en la página LECTURA: K1 Modo, K2 Escucha, K3 Memoria.",
   "Pantalla de TunerHead.","LEEME.txt › Presets"),
 F("tn-tune","essential",["Gira ENCODER","Pulsa ENCODER"],["ENCODER"],"Afina un instrumento",
   "Preset Afinador (o «Afinar en silencio» para que no se oiga): la nota en grande, los cents y una aguja de ±50; en verde a ±3 cents. La4 se cambia en la página AJUSTES (415–466 Hz).",
   "Pantalla de TunerHead.","LEEME.txt › Modos"),
 F("tn-bass","essential",["Pulsa +","Gira K2"],["+","K2"],"Solo el bajo",
   "Escucha = SOLO BAJO (página LECTURA, K2, o el preset «Nota del bajo»): filtra lo grave y lee la nota del bajo aunque suene con más cosas. SIN BAJO hace lo contrario: acordes y melodía sin que moleste el bajo.",
   "Pantalla de TunerHead.","LEEME.txt › Escucha","No separa el bajo como el Extractor: funciona cuando el bajo destaca (un sample con su línea de bajo, un bajo tocado)."),
 F("tn-chord","deep-dive",["Gira ENCODER","Pulsa ENCODER"],["ENCODER"],"Qué acorde suena",
   "Preset Acordes: el acorde (C, Cm, C7, Cmaj7, Cm7, Cm7b5, dim, aug, sus2, sus4, 5) con las inversiones según el bajo (C/E) y las 12 notas que suenan.",
   "Pantalla de TunerHead.","LEEME.txt › Modos"),
 F("tn-scale","essential",["Gira ENCODER","Pulsa ENCODER","Pulsa ERASE"],["ENCODER","ERASE"],"Qué escala tiene la canción o el sample",
   "Preset «Escala de la canción»: deja sonar unos segundos y sale la raíz y la escala, con las escalas de BassHead, lo segura que está y la octava que le va a BassHead. Memoria: 8 s, 30 s o toda la toma. ERASE empieza de nuevo.",
   "Pantalla de TunerHead.","LEEME.txt › Modos","Si no suena ninguna tercera avisa: mayor o menor es una suposición."),
 F("tn-freeze","deep-dive",["Pulsa ENCODER"],["ENCODER"],"Congela la lectura",
   "Con el preset ya cargado y fuera de Escala, PUSH congela lo que se ve (otro PUSH vuelve a directo).",
   "Pantalla de TunerHead.","LEEME.txt › Mandos"),
 F("tn-basshead","essential",["Pulsa ENCODER","Pulsa +","Pulsa ENCODER"],["ENCODER","+"],"Lleva la escala a BassHead",
   "En TunerHead (modo Escala) pulsa PUSH: «PARA BASSHEAD: G MENOR PENT» (lo guarda en Melodee/SampledHead/tunerhead-escala.txt). En BassHead 1.1, página 2 NOTAS, pulsa PUSH: el banco que ves toma la raíz, la escala y la octava.",
   "BassHead 1.1.0 o posterior.","LEEME.txt › Con BassHead"),
 F("tn-akai","essential",["Pulsa KNOB FX","Gira K1","Gira K2"],["KNOB FX","SHIFT","K1","K2","K3"],"TunerHead sin Melodee (firmware de Akai)",
   "Firmware 1.4+: Dev Enhancements y Custom Plug-In Support; copia «Sampled Head - VST - TunerHead» (zip TunerHead-1.0.0-mpc-akai) a «VST2 Plugins». Knob FX (o Input FX): K1 Modo, K2 Lectura (ahí se lee: «A2 -12c», «Cm7», «G m.pent»; girado a la derecha la congela), K3 Escucha; con SHIFT: La4, Memoria, Salida.",
   "MPC Sample con el firmware de Akai.","LEEME.txt (versión Akai)","Sin probar en la MPC: si el valor de K2 no se mueve solo, toca K2 para refrescarlo.", dev='mpc'),
 F("tn-apps","deep-dive",["Toca USB"],["USB"],"TunerHead en el móvil, el ordenador y el DAW",
   "Es la misma app que SampledHead Tuner con otro nombre: web (pestaña Escala con «Enviar a BassHead» y «Archivo para la MPC (.txt)»), escritorio, Android y VST3/AU (modos Afinador, Nota, Acorde y Escala; «Guardar para BassHead»).",
   "","Portal › TunerHead"),
]
recetas = [
 {"dev":"mpcm","id":"tn-bass-scale","title":"Bajo en la escala de tu sample","desc":"De un sample a BassHead sin adivinar la tonalidad.","steps":[
   ["tn-install","Instala TunerHead (y BassHead 1.1)."],["tn-where","Pon TunerHead en la pista del sample."],["tn-scale","Carga «Escala de la canción» y deja sonar el sample."],
   ["tn-basshead","PUSH en TunerHead y PUSH en la página NOTAS de BassHead."]]},
 {"dev":"mpcm","id":"tn-tune-guitar","title":"Afinar la guitarra por la entrada","desc":"Sin que se oiga mientras afinas.","steps":[
   ["tn-where","Pon TunerHead en una pista de audio con MONITOR encendido."],["tn-modes","Carga «Afinar en silencio»."],["tn-tune","Afina cada cuerda hasta el verde."]]},
 {"dev":"mpcm","id":"tn-bassline","title":"Sacar la línea de bajo de un loop","desc":"Nota a nota.","steps":[
   ["tn-where","Pon TunerHead en la pista del loop."],["tn-bass","Carga «Nota del bajo»."],["tn-freeze","PUSH para congelar una nota y apuntarla."]]},
]
glosario = [
 {"dev":"mpcm","term":"TunerHead","text":"Afinador y detector de nota, acorde y escala de Sampled Head (antes SampledHead Tuner). El mismo motor en la MPC Sample (Melodee y firmware de Akai), el VST3/AU, la web y las apps. Puede escuchar solo el bajo y guarda la escala para BassHead."},
 {"dev":"mpcm","term":"Escucha SOLO BAJO / SIN BAJO","text":"En TunerHead: SOLO BAJO filtra lo grave (paso bajo de 170 Hz) para leer la nota del bajo dentro de una mezcla; SIN BAJO quita lo grave (paso alto de 180 Hz) para leer acordes y melodías."},
]
def load(name):
    i = s.index('const ' + name + ' = '); j = s.index('\n', i)
    return i, j, json.loads(s[i + len('const ' + name + ' = '):j].rstrip().rstrip(';'))
def put(name, add, key):
    global s
    i, j, arr = load(name)
    arr = [e for e in arr if not str(e.get(key, '')).startswith('tn-') and not (name == 'GLOSSARY' and e['term'] in [g['term'] for g in glosario])]
    arr += add
    s = s[:i] + 'const ' + name + ' = ' + json.dumps(arr, ensure_ascii=False, separators=(',', ':')) + ';' + s[j:]
put('ALL', fichas, 'id'); put('RECIPES', recetas, 'id'); put('GLOSSARY', glosario, 'term')
if "[/tunerhead/i" not in s:
    s = s.replace("const CATICON = [", "const CATICON = [[/tunerhead/i,'🎯'],", 1)
open(P, 'w', encoding='utf-8').write(s)
print(len(fichas), 'fichas,', len(recetas), 'recetas,', len(glosario), 'términos')
