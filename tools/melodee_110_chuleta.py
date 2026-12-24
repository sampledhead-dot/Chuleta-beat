# Melodee 0.18.1–1.1.0 para Chuleta Beat (idempotente: quita mld100-, mld102-, mld103-, mld104-, mld110- antes de añadir). Va después de melodee_018_chuleta.py.
import re,json,sys
P=sys.argv[1]; h=open(P).read()
SRC='CHANGELOG de Melodee 1.1.0'
VB=re.compile(r'^(Mantén|Pulsa|Gira|Toca|Pisa)\s+')
FECH={'0.18.1':'17-12-2026','1.0.0':'17-12-2026','1.0.1':'18-12-2026','1.0.2':'19-12-2026','1.0.3':'19-12-2026','1.0.4':'20-12-2026','1.1.0':'22-12-2026'}
new=[];al={}
def t(id,ver,cat,tier,combo,action,goal,ref,ctx='',cav='',a=''):
    c=combo.split(' | '); b=[]
    for x in c:
        x=VB.sub('',x).strip()
        if x not in b: b.append(x)
    d=dict(id=id,dev='mpcm',category=cat,tier=tier,combo=c,action=action,goal=goal,context=ctx,src=SRC,ref=ref,buttons=b,
           caveat=(f'Nuevo en Melodee versión {ver} ({FECH[ver]}).'+(' '+cav if cav else '')))
    new.append(d); al[id]=[x.strip() for x in a.split(',') if x.strip()]
SQ='Secuenciador'; SG='Song y Looper'; PR='Pads y reproducción'; ED='Editar samples (Trim y Chop)'; GR='Grabar samples'; MN='Menú, ajustes y archivos'; PT='Pistas y proyecto'; MX='Mezclador y efectos'; PL='Plug-ins e instrumentos'; MI='MIDI'
E,D='essential','deep-dive'
# 1.1.0
t('mld110-sidechain','1.1.0',PL,E,'Pulsa B2 | Gira K1','Sidechain en efectos plugin','Un efecto plugin con entrada de sidechain tiene una página más, SIDECHAIN: K1 (KEY) elige qué lo mueve: Off, una pista 1–16 o un bus A–D. Así un EQ dinámico de la pista 3 puede seguir al bombo de la pista 1.','CHANGELOG 1.1.0 › New',cav='Funciona con CLAP y con VST2 de cuatro entradas (también de 32 bit). VST3 y LV2, todavía no.',a='sidechain, key, bombo, ducking, compresor')
t('mld110-stop-tails','1.1.0',PL,D,'Pulsa STOP','STOP corta las colas de los plugins','Con la música parada, STOP apaga y borra los loops, ecos y reverbs que sigan sonando en efectos plugin. MIDI panic hace lo mismo. Los efectos de Schwung se callan, pero no se borran.','CHANGELOG 1.1.0 › Fixed',a='stop, cola, eco, reverb, panic')
t('mld110-loop-fx','1.1.0',PL,D,'Pulsa B2','Un loop guardado en un efecto ya no se para','Un efecto como MoodRing seguía dormido si su loop tenía un hueco de más de medio segundo. Ahora sigue despierto 2 minutos tras el último sonido, y si dice que su cola es más larga, la respeta entera.','CHANGELOG 1.1.0 › Fixed')
# 1.0.4
t('mld104-free','1.0.4',SQ,E,'Gira K1 | Pulsa SEQ RECORD','Grabar un clip FREE junto a otras pistas','En un clip vacío, gira K1 por debajo de 1 compás para grabarlo Free, también con otras pistas sonando. La toma crece desde el compás que suena.','CHANGELOG 1.0.4 › New',a='free, longitud libre, grabar clip')
t('mld104-taptempo','1.0.4',SQ,D,'Toca TAP TEMPO','Tap Tempo dice qué BPM cambia','Con BPM per clip activado, al marcar el tempo sale el clip y su BPM (por ejemplo, A2 · 128.5 BPM).','CHANGELOG 1.0.4 › Fixed',a='tap tempo, bpm por clip')
t('mld104-roll-colores','1.0.4',SQ,D,'Pulsa B2','Roll enseña los pads del kit con sus colores','Los pads sin sample salen oscuros, como en Stage. La nota del paso del cursor brilla y la elegida es blanca. La regla marca compás, tiempo y paso.','CHANGELOG 1.0.0 y 1.0.4 › Changed',a='roll, colores')
# 1.0.3 / 1.0.2
t('mld103-proyectos','1.0.3',PT,D,'Mantén SHIFT | Pulsa PAD 16','Renombrar y borrar proyectos, más seguro','Si ya existe una carpeta con ese nombre, avisa (A folder has that name) y no toca nada. No deja borrar un proyecto cuyos samples usa el proyecto abierto (In use).','CHANGELOG 1.0.3 › Fixed',a='borrar proyecto, renombrar')
t('mld102-kit-samples','1.0.2',PR,D,'Pulsa SAMPLE SELECT | Pulsa ENCODER','Un kit encuentra sus samples aunque se muevan','Al cargar un kit o un banco, si falta un sample lo busca por su nombre en toda la tarjeta.','CHANGELOG 1.0.2 › Fixed',a='cannot open, sample perdido')
# 1.0.0
t('mld100-getmore','1.0.0',PL,E,'Pulsa ENCODER | Gira ENCODER | Pulsa B3','Get more: instalar plugins desde la MPC','Al final de la lista de plugins, Get more trae la lista firmada de Ellic Studio: los sintes de Melodee, MPC Plaits, Neural Amp Modeler y los efectos de GreasyCratez. B3 instala, actualiza y carga; B2 quita. También en la pestaña Get more de http://melodee.local.','CHANGELOG 1.0.0 › Added',cav='Hace falta tarjeta e internet: por tu ordenador, por un adaptador USB Ethernet o por un iPhone.',a='instalar plugin, plugins, nam, plaits, get more, amplificador')
t('mld100-schwung','1.0.0',PL,E,'Pulsa ENCODER | Gira ENCODER | Pulsa B3','Módulos de Schwung (Ableton Move) en la MPC','Los sintes, efectos y MIDI FX hechos para Schwung en Ableton Move funcionan en Melodee. Están en la carpeta Schwung de la lista de plugins; Get more, al final, los instala con B3 mientras suena la canción. También desde la web (Install from a file no necesita internet).','CHANGELOG 1.0.0 › Added',cav='Las herramientas y los módulos que ocupan toda la pantalla son solo del Move. Structor, StreamRTSP y AirPlay no funcionan.',a='schwung, move, módulos, sintes')
t('mld100-rec-notes','1.0.0',GR,E,'Pulsa SAMPLE RECORD','Cantar o tocar y que salgan las notas','En una pista de plugin, keygroup o MIDI, SAMPLE RECORD graba lo que cantas o tocas y lo escribe como notas en un clip. SHIFT + B1 (NOTES) elige Voice, Guitar, Bass, Piano u Other, y Mono o Poly. Al acabar, SENSITIVITY, PLAY y BENDS retocan el clip.','CHANGELOG 1.0.0 › Added',cav='Los acordes en Poly son un borrador: corrige alguna nota en Roll.',a='audio a midi, voz a notas, tararear, guitarra, bajo, transcribir')
t('mld100-rec-notes-live','1.0.0',GR,E,'Mantén SHIFT | Pulsa B3','Tocar un sinte con la guitarra o el bajo (LIVE)','En Record, SHIFT + B3 (LIVE) toca la pista con lo que tocas en la guitarra o el bajo, nota a nota. SEQ RECORD guarda las notas.','CHANGELOG 1.0.0 › Added',cav='Con SOUND en Guitar o Bass.',a='guitarra, bajo, live, sinte, guitar to midi')
t('mld100-recall-notes','1.0.0',GR,D,'Mantén SHIFT | Pulsa SAMPLE RECORD','Convertir en notas lo último que has tocado','SHIFT + SAMPLE RECORD (Audio Recall) en una pista de plugin, keygroup o MIDI pasa a notas la última frase que sonó por la entrada.','CHANGELOG 1.0.0 › Added',a='audio recall, última frase')
t('mld100-internet','1.0.0',MN,D,'Mantén SHIFT | Toca PAD 8','Internet en la MPC por cable o con un iPhone','Con USB HOST en On, un adaptador USB Ethernet o un iPhone (Compartir Internet) en un hub con alimentación conectan la MPC. En SETTINGS › SYSTEM › NETWORK está el PIN para abrir http://melodee.local desde cualquier aparato de la red; B3 (NEW PIN) cierra todas las sesiones.','CHANGELOG 1.0.0 › Added',cav='El iPhone gasta sus datos móviles; toca Confiar la primera vez.',a='internet, ethernet, iphone, red, pin, web')
t('mld100-loops','1.0.0',PR,E,'Pulsa B2 | Gira K1','Loops Ping-pong y Quantum en los pads','LOOP pasa por On, Ping-pong, Quantum y Off. Ping-pong va al final, vuelve al punto de loop y otra vez. Quantum sostiene la cola del sonido a su nivel (una nota de bajo, un acorde o un plato) mientras suena el pad; END elige dónde se sostiene.','CHANGELOG 1.0.0 › Added',a='loop, ping-pong, quantum, sostener')
t('mld100-light','1.0.0',MN,D,'Mantén SHIFT | Toca PAD 8','Respuesta de los pads: Light','Settings › PADS › Pad response: Light, antes de Soft, hace que los toques suaves suenen más fuerte.','CHANGELOG 1.0.0 › Added',a='sensibilidad, pads, velocidad, light')
t('mld100-name','1.0.0',MN,D,'Toca PAD 8','Escribir nombres sin T9','En la hoja Name, el pad 8 (T9) apaga la predicción: toca varias veces una tecla para pasar por sus letras.','CHANGELOG 1.0.0 › Changed',a='nombre, t9, escribir')
t('mld100-sharing','1.0.0',MN,E,'Mantén SHIFT | Toca PAD 8','Compartir archivos está apagado de serie','Para ver la tarjeta desde el ordenador, actívalo en SETTINGS › SYSTEM › FILE SHARING. Mientras está en On, cualquiera en ese ordenador puede cambiar los archivos.','CHANGELOG 1.0.0 › Changed',cav='Queda apagado al actualizar, aunque antes lo usaras (firmware 1.3.0.12).',a='compartir archivos, tarjeta, ordenador, file sharing')
t('mld100-save-fail','1.0.0',PT,D,'Mantén SHIFT | Pulsa PAD 16','Si la tarjeta no deja guardar, no pierdes nada','Con la tarjeta llena, bloqueada o fuera, el proyecto sigue abierto como UNSAVED, dice por qué y lo vuelve a intentar.','CHANGELOG 1.0.0 › Fixed',a='tarjeta llena, unsaved, guardar')
assert len({d['id'] for d in new})==len(new)
m=re.search(r'const ALL\s*=\s*(\[.*?\]);\n',h,re.S); A=json.loads(m.group(1))
A=[x for x in A if not re.match(r'mld(100|102|103|104|110)-',x['id'])]
U={'mld-save-sample':dict(action='Guarda el pad como sample nuevo (en el navegador: guarda el banco)',goal='En un kit, SHIFT + SAMPLE SELECT pide un nombre y guarda el pad como sample nuevo, con su afinación, warp, envolventes, filtro y efectos dentro del archivo, para usarlo en cualquier proyecto. El pad no cambia. Con el navegador abierto guarda el banco de 16 pads; en MIDI guarda el sonido.',caveat='Cambiado en Melodee versión 1.0.0: antes guardaba el sample sin sus ajustes.'),
 'mld14-save-sample':dict(action='Save Sample conserva los ajustes del pad',goal='Pide un nombre y guarda el pad con su afinación, warp, envolventes, filtro y efectos.',caveat='Cambiado en Melodee versión 1.0.0.')}
for x in A:
    if x['id'] in U:
        for k,v in U[x['id']].items(): x[k]=v
        x['src']=SRC
A+=new
h=h[:m.start(1)]+json.dumps(A,ensure_ascii=False,separators=(',',':')).replace('</','<\\/')+h[m.end(1):]
m=re.search(r'const ALIASES\s*=\s*(\{.*?\});\n',h,re.S); AL=json.loads(m.group(1)); AL.update(al)
h=h[:m.start(1)]+json.dumps(AL,ensure_ascii=False,separators=(',',':'))+h[m.end(1):]
m=re.search(r'const RECIPES\s*=\s*(\[.*?\]);\n',h,re.S); R=json.loads(m.group(1))
R=[r for r in R if not r['id'].startswith('mld100-r-')]
R+=[{'dev':'mpcm','id':'mld100-r-humm','title':'De tararear una línea a un bajo','desc':'Con Record to notes de Melodee 1.0.','steps':[['mld100-rec-notes','Elige una pista con un plugin de bajo y pulsa SAMPLE RECORD. SHIFT + B1 (NOTES): Voice y Mono.'],['mld100-rec-notes','Tararea la línea y para. Ajusta SENSITIVITY y PLAY hasta que estén las notas buenas.'],['mld100-rec-notes-live','Si prefieres tocarla con el bajo, usa LIVE (SHIFT + B3) y graba con SEQ RECORD.']]},
 {'dev':'mpcm','id':'mld100-r-duck','title':'Que un efecto siga al bombo','desc':'Sidechain en plugins, desde Melodee 1.1.0.','steps':[['mld110-sidechain','Pon en la pista un efecto CLAP con entrada de sidechain, como un EQ dinámico o un compresor.'],['mld110-sidechain','Ve a su última página, SIDECHAIN, y con K1 (KEY) elige la pista del bombo.']]}]
h=h[:m.start(1)]+json.dumps(R,ensure_ascii=False,separators=(',',':'))+h[m.end(1):]
h=re.sub(r"sub:'Melodee [0-9.]+'","sub:'Melodee 1.1.0'",h); h=re.sub(r"fw:'Melodee [0-9.]+'","fw:'Melodee 1.1.0'",h)
open(P,'w').write(h); print(len(new),'nuevas;',sum(1 for x in A if x['dev']=='mpcm'),'mpcm')
