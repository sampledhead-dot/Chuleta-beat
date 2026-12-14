# Añade a Chuleta Beat la guía de BoomHead (bus de batería de Sampled Head, como el Drum Buss de Live) como fichas, recetas y glosario.
# Idempotente: quita lo que empieza por bh- (y los términos de BoomHead) antes de añadir.
import json, sys
P = sys.argv[1]
s = open(P, encoding='utf-8').read()
CAT = 'BoomHead (bus de batería)'
SRC = 'BoomHead 1.1 (Sampled Head)'
def F(id, tier, combo, buttons, action, goal, context='', ref='', caveat=None, dev='mpcm'):
    e = {"id": id, "dev": dev, "category": CAT, "tier": tier, "combo": combo, "action": action, "goal": goal,
         "context": context, "src": SRC, "ref": ref, "buttons": buttons}
    if caveat: e["caveat"] = caveat
    return e
fichas = [
 F("bh-install","essential",["Toca USB"],["USB"],"Instala o actualiza BoomHead",
   "Copia BoomHead-1.1.0-melodee.zip, sin descomprimir, a Melodee/Plugins de la tarjeta, o con la MPC por USB-C abre http://melodee.local › Device › Plug-ins y suelta el zip. Reinicia la MPC (o, desde Melodee 0.10.3, se recarga solo si sustituyes uno anterior).",
   "Melodee 0.9 o posterior en la MPC Sample.","LEEME.txt › Instalar"),
 F("bh-insert","essential",["Pulsa MIXER","Pulsa ENCODER"],["MIXER","ENCODER"],"Pon BoomHead en la pista de batería",
   "Es un EFECTO: añádelo a la cadena de efectos de la pista de batería (o de un bus o del master) y entra en él para ver su pantalla. Va bien al principio de la cadena, antes de reverbs y delays.",
   "Proyecto con una pista de batería.","LEEME.txt › Usar"),
 F("bh-presets","essential",["Gira ENCODER","Pulsa ENCODER"],["ENCODER"],"Elige un preset de BoomHead",
   "En su pantalla, la rueda recorre los 23 presets (barra ámbar = eligiendo; pone PULSA: CARGAR) y pulsarla lo carga. «Inicio» = valores de fábrica; el resto son los 22 del Drum Buss de Live (Boom in A/C/D/E/G, Bonzo on the Dials, Drum Pumper, Instant Mayhem, Punchy Driven…).",
   "Pantalla de BoomHead.","LEEME.txt › Usar",
   "Muchos presets bajan mucho el Trim: es normal, el efecto lleva mucha ganancia dentro."),
 F("bh-pages","essential",["Pulsa −","Pulsa +"],["−","+","K1","K2","K3"],"Páginas de mandos de BoomHead",
   "− / + cambian la página de K1–K3: 1/5 DRIVE (Drive, Crunch, Damp) · 2/5 ENTRADA (Comp, Tipo, Trim) · 3/5 TRANSIENTS Y SALIDA (Transients, Output, Dry/Wet) · 4/5 BOOM (Boom, Nota, Decay) · 5/5 OCTAVA, HZ Y ESCUCHA (Octava, Freq, Escucha).",
   "Pantalla de BoomHead.","LEEME.txt › Páginas"),
 F("bh-drive","essential",["Pulsa −","Gira K1"],["K1","K2","−"],"Drive: Soft, Medium o Hard",
   "Página 1/5 K1 Drive sube la saturación (la curva de la izquierda se dobla). El tipo está en la página 2/5 K2: SOFT satura suave, MEDIUM limita, HARD recorta y realza los graves. COMP (2/5 K1) aprieta más cuanto más fuerte entra; su barra al lado del piloto enseña cuánto.",
   "Pantalla de BoomHead.","LEEME.txt › Qué hace cada cosa",
   "La salida nunca pasa de 0 dBFS (recorta ahí, como el Drum Buss): si el medidor O se pone rojo, baja Trim u Output."),
 F("bh-crunch-damp","deep-dive",["Gira K2","Gira K3"],["K2","K3"],"Crunch y Damp: más mordiente o menos brillo",
   "Página 1/5: K2 Crunch añade distorsión en medios-agudos (la curva del centro sube en medios) y K3 Damp es un paso bajo de 500 Hz a 20 kHz para quitar brillo a platos y charles.",
   "Pantalla de BoomHead, página 1/5.","LEEME.txt › Qué hace cada cosa"),
 F("bh-transients","essential",["Pulsa +","Gira K1"],["+","K1"],"Transients: más pegada o menos sala",
   "Página 3/5 K1 (−100 % a +100 %), solo por encima de 100 Hz: positivo da más ataque y más cola (barra ámbar); negativo deja algo de ataque y recorta la cola, quita sala (barra azul).",
   "Pantalla de BoomHead, página 3/5.","LEEME.txt › Qué hace cada cosa"),
 F("bh-boom","essential",["Pulsa +","Gira K1","Gira K2"],["+","K1","K2","K3"],"Boom: graves afinados en el bombo",
   "Página 4/5: K1 Boom mete una resonancia en graves que suena con cada golpe de bombo; K2 Nota la afina por nota de la octava (C, C#, D… B; la pantalla enseña la nota en grande y los Hz debajo); K3 Decay acorta la cola de los graves y del Boom. El medidor B enseña los graves.",
   "Pantalla de BoomHead, página 4/5.","LEEME.txt › Qué hace cada cosa",
   "Con Boom alto y Decay 100 % la cola puede durar mucho: baja Decay si se emborrona."),
 F("bh-note","deep-dive",["Pulsa +","Gira K1","Gira K2","Gira K3"],["+","K1","K2","K3"],"Afina el Boom a la tonalidad (Nota, Octava y Escucha)",
   "Elige la nota en la página 4/5 (K2 Nota) y, en la 5/5, K1 Octava: 1 = de C1 (32,7 Hz) a B1 (61,7 Hz), 2 = de C2 (65,4 Hz) a B2 (123,5 Hz). K3 Escucha deja oír solo el Boom para comprobarlo. Pon la tónica del tema (los presets «Boom in A/C/D/E/G» ya vienen en su nota). Con Nota = HZ se elige por frecuencia (K2 Freq de la 5/5, 30–90 Hz) como en el Drum Buss.",
   "Pantalla de BoomHead, página 5/5.","LEEME.txt › Qué hace cada cosa",
   "Acuérdate de apagar Escucha: si no, solo suena el Boom."),
 F("bh-out","deep-dive",["Pulsa +","Gira K2","Gira K3"],["+","K2","K3"],"Output y Dry/Wet (compresión en paralelo)",
   "Página 3/5: K2 Output (−40 a +3 dB) y K3 Dry/Wet. Con Dry/Wet a 30–50 % mezclas la batería original con la machacada, como una compresión en paralelo.",
   "Pantalla de BoomHead, página 3/5.","LEEME.txt › Qué hace cada cosa"),
 F("bh-akai","essential",["Pulsa KNOB FX","Mantén SHIFT","Gira K1"],["KNOB FX","SHIFT","K1","K2","K3"],"BoomHead sin Melodee (firmware de Akai)",
   "Con el firmware 1.4 o posterior: MIDI Config › Dev Enhancements (Beta) › activa Dev Enhancements y Custom Plug-In Support; copia la carpeta «Sampled Head - VST - BoomHead» del zip BoomHead-1.1.0-mpc-akai a «VST2 Plugins» en la raíz de la microSD. Sale al final de FX Select como Knob FX (y en Input FX). Mandos: K1 Drive, K2 Crunch, K3 Boom; con SHIFT: Transients, Damp, Dry/Wet.",
   "MPC Sample con el firmware de Akai.","LEEME.txt (versión Akai)",
   "Lo demás queda fijo en los valores de fábrica (Comp encendido, Medium, 50 Hz). Para el tipo de Drive, la Freq o los presets usa la versión de Melodee.", dev='mpc'),
 F("bh-web","deep-dive",["Toca USB"],["USB"],"BoomHead en el navegador y en las apps",
   "En el portal de Sampled Head, tarjeta BoomHead › Abrir versión web: abre un audio de batería (o la batería de prueba), elige preset, compara con A/B y exporta el WAV procesado. También va dentro de las apps: TonoPad (sección BoomHead, sobre el sonido de los pads), SampledHead App y CrazyHead (pestaña Boom: en vivo en el máster, en un canal o loop, o procesando un pad o loop). Mismo sonido que el plugin.",
   "","Portal › BoomHead"),
]
recetas = [
 {"dev":"mpcm","id":"bh-first","title":"Batería gorda con BoomHead","desc":"Del zip a una batería con más pegada y graves afinados.","steps":[
   ["bh-install","Instala BoomHead en la tarjeta."],["bh-insert","Ponlo en la pista de batería."],
   ["bh-presets","Carga «Punchy Driven» o «Instant Mayhem» y escucha."],["bh-drive","Ajusta Drive y Trim hasta que el medidor O no se ponga rojo."],
   ["bh-out","Baja Dry/Wet si quieres que se oiga más la batería original."]]},
 {"dev":"mpcm","id":"bh-boom-key","title":"Bombo afinado a la tonalidad","desc":"El Boom de BoomHead en la nota del tema.","steps":[
   ["bh-boom","Sube Boom (página 4/5)."],["bh-note","Elige la tónica con Nota y la Octava (o carga Boom in A/C/D/E/G)."],
   ["bh-note","Comprueba con Escucha y apágala."],["bh-boom","Ajusta Decay para que la cola no se emborrone."]]},
 {"dev":"mpcm","id":"bh-room","title":"Quitar sala a una batería","desc":"Menos ambiente y más seco, sin tocar el bombo.","steps":[
   ["bh-presets","Carga «Drum Softener» o empieza de «Inicio»."],["bh-transients","Lleva Transients a negativo (−40 % a −70 %)."],
   ["bh-crunch-damp","Baja Damp si los platos suenan demasiado brillantes."]]},
]
glosario = [
 {"dev":"mpcm","term":"BoomHead","text":"Plug-in de efecto de Sampled Head para bus de batería, con los mandos y presets del Drum Buss de Ableton Live: Comp, Drive (Soft/Medium/Hard), Crunch, Damp, Transients y Boom. Hay versión para Melodee, para el firmware de Akai y web."},
 {"dev":"mpcm","term":"Boom (BoomHead)","text":"Resonancia de graves (30–90 Hz) que suena con cada golpe de bombo y le da cuerpo; se afina con Freq o a la nota más cercana con A nota, y Decay acorta su cola."},
 {"dev":"mpcm","term":"Transients (BoomHead)","text":"Mando que cambia la pegada por encima de 100 Hz: positivo = más ataque y más cola; negativo = menos cola y menos sala."},
 {"dev":"mpcm","term":"Drum Buss","text":"Efecto de Ableton Live para procesar baterías (compresión, saturación, transitorios y un realce de graves afinado). BoomHead es la versión de Sampled Head con sus mismos mandos y presets."},
]
def load(name):
    i = s.index('const ' + name + ' = '); j = s.index('\n', i)
    return i, j, json.loads(s[i + len('const ' + name + ' = '):j].rstrip().rstrip(';'))
def put(name, add, key):
    global s
    i, j, arr = load(name)
    arr = [e for e in arr if not str(e.get(key, '')).startswith('bh-') and not (name == 'GLOSSARY' and e['term'] in [g['term'] for g in glosario])]
    arr += add
    s = s[:i] + 'const ' + name + ' = ' + json.dumps(arr, ensure_ascii=False, separators=(',', ':')) + ';' + s[j:]
put('ALL', fichas, 'id'); put('RECIPES', recetas, 'id'); put('GLOSSARY', glosario, 'term')
if "[/boomhead/i" not in s:
    s = s.replace("const CATICON = [", "const CATICON = [[/boomhead/i,'🥁'],", 1)
open(P, 'w', encoding='utf-8').write(s)
print(len(fichas), 'fichas,', len(recetas), 'recetas,', len(glosario), 'términos')
