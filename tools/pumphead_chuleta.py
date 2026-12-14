# Añade a Chuleta Beat la guía de PumpHead (bombo + secuenciador + sidechain de Sampled Head) como fichas, recetas y glosario.
# Idempotente: quita lo que empieza por ph- (y los términos de PumpHead) antes de añadir.
import json, sys
P = sys.argv[1]
s = open(P, encoding='utf-8').read()
CAT = 'PumpHead (bombo y sidechain)'
SRC = 'PumpHead 1.1 (Sampled Head)'
def F(id, tier, combo, buttons, action, goal, context='', ref='', caveat=None, dev='mpcm'):
    e = {"id": id, "dev": dev, "category": CAT, "tier": tier, "combo": combo, "action": action, "goal": goal,
         "context": context, "src": SRC, "ref": ref, "buttons": buttons}
    if caveat: e["caveat"] = caveat
    return e
fichas = [
 F("ph-install","essential",["Toca USB"],["USB"],"Instala o actualiza PumpHead",
   "Copia PumpHead-1.1.0-melodee.zip, sin descomprimir, a Melodee/Plugins de la tarjeta (o súbelo en http://melodee.local › Device › Plug-ins) y reinicia la MPC.",
   "Melodee 0.9 o posterior en la MPC Sample.","LEEME.txt › Instalar"),
 F("ph-insert","essential",["Pulsa MIXER","Pulsa ENCODER"],["MIXER","ENCODER"],"Pon PumpHead en la pista que quieres que bombee",
   "Es un EFECTO: ponlo en la cadena de efectos del bajo, los pads, las teclas, un bus o el master. En cada golpe de su bombo baja el volumen de lo que pasa por él (sidechain) y lo recupera hasta el siguiente.",
   "","LEEME.txt › Usar"),
 F("ph-play","essential",["Pulsa PLAY"],["PLAY"],"El secuenciador va con PLAY y al tempo de Melodee",
   "El secuenciador de 16 pasos sigue el tempo y la posición de Melodee: suena con el transporte en marcha y se para al parar. La pantalla dice EN MARCHA y los BPM, y marca el paso que suena.",
   "Pantalla de PumpHead.","LEEME.txt › Usar","Con el transporte parado no dispara (salvo con Disparo = AUDIO)."),
 F("ph-ghost","essential",["Pulsa +","Pulsa K1"],["+","K1"],"Fantasma: bombeo sin bombo",
   "Página 8/8 SALIDA, K1 Fantasma = SI: el bombo no suena pero el sidechain sigue bombeando, para cuando ya tienes tu propio bombo en otra pista. También: Volumen (página 1/8) a 0 %.",
   "Pantalla de PumpHead.","LEEME.txt › Páginas"),
 F("ph-grid","essential",["Gira ENCODER","Pulsa ENCODER","Mantén SHIFT","Gira ENCODER"],["ENCODER","SHIFT"],"Edita los 16 pasos en la página PATRON",
   "En la página 4/8 PATRON la rueda mueve el cursor (marco azul) por los pasos, pulsarla pone o quita el paso, y SHIFT + rueda cambia su fuerza (menos fuerza = bombo más flojo y menos bombeo). En las demás páginas la rueda vuelve a elegir presets.",
   "Pantalla de PumpHead, página 4/8.","LEEME.txt › Usar","Si estabas en un ritmo de serie, al editar se copia a «Rejilla»."),
 F("ph-rhythm","essential",["Pulsa +","Gira K1","Gira K2","Gira K3"],["+","K1","K2","K3"],"Ritmo, largo y paso",
   "Página 4/8: K1 Ritmo (Rejilla o 13 de serie: cuatro negras, corcheas, medio tiempo, contratiempo, boom bap, trap, garage, breakbeat, drum & bass, galope, electro, reggaetón…), K2 Largo de 4 a 16 pasos (compases irregulares), K3 Paso: 1/4, 1/8, 1/8T, 1/16, 1/16T o 1/32.",
   "Pantalla de PumpHead, página 4/8.","LEEME.txt › Páginas"),
 F("ph-groove","deep-dive",["Pulsa +","Gira K1"],["+","K1"],"Groove (swing) del bombo",
   "Página 5/8 K1 Groove: retrasa los pasos pares (del 50 % al 75 % de swing) para que el bombo y el bombeo suenen menos mecánicos.",
   "Pantalla de PumpHead, página 5/8.","LEEME.txt › Páginas"),
 F("ph-audio","deep-dive",["Pulsa +","Gira K2","Gira K3"],["+","K2","K3"],"Que bombee con los golpes del audio que entra",
   "Página 5/8: K2 Disparo = AUDIO (o LOS DOS) y K3 Sensib.: los golpes graves de lo que entra (por ejemplo el bombo de un loop) disparan el bombo y el sidechain, sin transporte. Sube Attack (10–20 ms) para que el golpe original pase antes de que baje el volumen.",
   "Pantalla de PumpHead.","LEEME.txt › Consejos","En la MPC los efectos no reciben MIDI: este modo hace el papel del «MIDI In»."),
 F("ph-sidechain","essential",["Pulsa +","Gira K1","Gira K2","Gira K3"],["+","K1","K2","K3"],"Ajusta el bombeo (sidechain)",
   "Página 6/8: Cantidad, Umbral y Ratio (más bajo el umbral y más alto el ratio = bombeo más hondo). Página 7/8: Attack, Release (corto = bombeo rápido; largo = respira) y Makeup. Desde la 1.1 el volumen baja en curva (al menos 3 ms) para que el corte no suene como un clic o un golpe en bajos y teclas. La barra azul de la pantalla enseña cuánto baja.",
   "Pantalla de PumpHead.","LEEME.txt › Páginas"),
 F("ph-kick","deep-dive",["Pulsa −","Gira K1","Gira K2","Gira K3"],["−","K1","K2","K3"],"Da forma al bombo",
   "Página 1/8: Tune (20–100 Hz; 35–45 Hz tipo 808, 50–65 Hz más pegada), Decay y Volumen. 2/8: Onda (seno → triángulo), Cuerpo (octava arriba) y Dureza (saturación). 3/8: Impacto (clic), Punch (barrido de filtro) y su duración. Ganancia (8/8) también cambia cuánto ve el sidechain.",
   "Pantalla de PumpHead.","LEEME.txt › Páginas"),
 F("ph-akai","essential",["Pulsa KNOB FX","Mantén SHIFT","Gira K1"],["KNOB FX","SHIFT","K1","K2","K3"],"PumpHead sin Melodee (firmware de Akai)",
   "Firmware 1.4+: Dev Enhancements y Custom Plug-In Support; copia «Sampled Head - VST - PumpHead» (zip PumpHead-1.1.0-mpc-akai) a «VST2 Plugins» de la microSD. Knob FX: K1 Ritmo, K2 Cantidad, K3 Release; con SHIFT: Tune, Decay y Vol bombo (al mínimo = fantasma). Suena con PLAY al tempo de la MPC.",
   "MPC Sample con el firmware de Akai.","LEEME.txt (versión Akai)","Lo demás va fijo (umbral −24 dB, ratio 8:1, paso 1/16). La rejilla de pasos solo se edita en Melodee.", dev='mpc'),
 F("ph-web","deep-dive",["Toca USB"],["USB"],"PumpHead en el navegador y en las apps",
   "Portal › PumpHead › Abrir versión web: abre un audio (o el pad de prueba), pon el BPM, pulsa Reproducir y exporta el WAV. También va dentro de las apps: SampledHead App (pestaña Pump, al tempo del Generador, del Looper o propio), CrazyHead (pestaña Pump, al tempo de CrazyHead) y TonoPad (sección PumpHead, bombeo en los pads al tempo de la canción).",
   "","Portal › PumpHead"),
]
recetas = [
 {"dev":"mpcm","id":"ph-first","title":"Bajo que bombea con el bombo","desc":"El sidechain clásico de house y techno.","steps":[
   ["ph-install","Instala PumpHead."],["ph-insert","Ponlo en la pista del bajo."],["ph-ghost","Si ya tienes bombo en otra pista, activa Fantasma (o carga «Fantasma: bombeo suave»)."],
   ["ph-play","Pulsa PLAY: el bajo baja en cada negra."],["ph-sidechain","Ajusta Release para que el bajo vuelva justo antes del siguiente golpe."]]},
 {"dev":"mpcm","id":"ph-loop","title":"Hacer bombear un loop entero","desc":"Con los golpes de su propio bombo, sin transporte.","steps":[
   ["ph-insert","Pon PumpHead en la pista del loop."],["ph-audio","Carga «Detector: bombea con el loop» (Disparo = AUDIO, fantasma)."],
   ["ph-audio","Ajusta Sensib. hasta que dispare solo con el bombo."],["ph-sidechain","Sube Attack si se come el golpe original."]]},
 {"dev":"mpcm","id":"ph-beat","title":"Un bombo propio con swing","desc":"PumpHead como caja de ritmos de bombo.","steps":[
   ["ph-rhythm","Elige un ritmo (Boom bap, Garage…) o la Rejilla."],["ph-grid","Pon y quita pasos con la rueda en la página PATRON."],
   ["ph-groove","Sube Groove para el swing."],["ph-kick","Afina Tune a la tonalidad y ajusta Decay."]]},
]
glosario = [
 {"dev":"mpcm","term":"PumpHead","text":"Plug-in de efecto de Sampled Head: bombo sintetizado con secuenciador de 16 pasos al tempo y sidechain que baja el volumen de lo que pasa por él en cada golpe. Hay versión para Melodee, para el firmware de Akai y web."},
 {"dev":"mpcm","term":"Sidechain (bombeo)","text":"Compresión controlada por otra señal (aquí, el bombo): en cada golpe baja el volumen de la pista y luego lo recupera, el «bombeo» típico de house, techno y pop."},
 {"dev":"mpcm","term":"Fantasma (PumpHead)","text":"Modo en el que el bombo de PumpHead no suena pero sigue disparando el sidechain: solo se oye el bombeo."},
 {"dev":"mpcm","term":"Groove / swing","text":"Retraso de los pasos pares para que el ritmo suene menos mecánico; al 50 % no hay swing y al 75 % es muy marcado."},
]
def load(name):
    i = s.index('const ' + name + ' = '); j = s.index('\n', i)
    return i, j, json.loads(s[i + len('const ' + name + ' = '):j].rstrip().rstrip(';'))
def put(name, add, key):
    global s
    i, j, arr = load(name)
    arr = [e for e in arr if not str(e.get(key, '')).startswith('ph-') and not (name == 'GLOSSARY' and e['term'] in [g['term'] for g in glosario])]
    arr += add
    s = s[:i] + 'const ' + name + ' = ' + json.dumps(arr, ensure_ascii=False, separators=(',', ':')) + ';' + s[j:]
put('ALL', fichas, 'id'); put('RECIPES', recetas, 'id'); put('GLOSSARY', glosario, 'term')
if "[/pumphead/i" not in s:
    s = s.replace("const CATICON = [", "const CATICON = [[/pumphead/i,'💓'],", 1)
open(P, 'w', encoding='utf-8').write(s)
print(len(fichas), 'fichas,', len(recetas), 'recetas,', len(glosario), 'términos')
