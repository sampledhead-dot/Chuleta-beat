# Melodee 0.15.2–0.18.0 para Chuleta Beat (idempotente: quita mld152-, mld153-, mld16-, mld17-, mld171-, mld18- antes de añadir). Va después de melodee_015_chuleta.py.
import re,json,sys
P=sys.argv[1]; h=open(P).read()
SRC='Guía de usuario y CHANGELOG de Melodee 0.18.0'
VB=re.compile(r'^(Mantén|Pulsa|Gira|Toca|Pisa)\s+')
FECH={'0.15.2':'12-12-2026','0.15.3':'13-12-2026','0.16.0':'13-12-2026','0.17.0':'14-12-2026','0.17.1':'14-12-2026','0.18.0':'15-12-2026'}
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
# 0.18.0
t('mld18-move-clip','0.18.0',SG,D,'Mantén ENCODER | Pulsa ENCODER | Gira ENCODER | Pulsa B3','Song: mover un clip con MOVE CLIP','En Song, mantén el encoder sobre un clip para abrir el menú y elige MOVE CLIP. El encoder elige el compás y B3 (PLACE) lo deja allí, en compases libres de su misma pista.','CHANGELOG 0.18.0 › Added',a='mover clip, song, arreglo')
t('mld18-star','0.18.0',PT,E,'Mantén SHIFT | Pulsa B3','Proyectos favoritos (STAR) y recientes','En la lista de proyectos, SHIFT + B3 (STAR) marca un proyecto con estrella. RECENT tiene los 16 últimos que abriste o guardaste. Las dos listas salen arriba en Melodee/Projects y en la carpeta principal de la tarjeta.','CHANGELOG 0.18.0 › Added',a='favoritos, estrella, recientes, proyectos')
t('mld18-saveas','0.18.0',PT,E,'Mantén SHIFT | Pulsa B1 | Pulsa B3','SAVE AS avisa si el nombre ya existe','Si ya hay un proyecto con ese nombre, B3 (REPLACE) guarda encima, B2 (KEEP BOTH) añade un número al nombre (como antes) y B1 (CANCEL) vuelve a escribir el nombre.','CHANGELOG 0.18.0 › Changed',a='guardar como, sobrescribir, reemplazar')
t('mld18-vivid','0.18.0',MN,D,'Mantén SHIFT | Toca PAD 8','Colores de los pads: Normal o Vivid','Settings › PADS › Pad colours: Vivid quita el blanco de los colores para que se distingan mejor. El gris y los colores de los kits de MPC no cambian.','CHANGELOG 0.18.0 › Added',a='colores, pads, vivid')
t('mld18-meter','0.18.0',MX,D,'Pulsa MIXER','Marcas cada 6 dB en el mezclador','Cada medidor tiene una marca cada 6 dB, y el fader de una pista o submezcla una en 0 dB.','CHANGELOG 0.18.0 › Added',a='medidor, db, fader')
t('mld18-loadkit','0.18.0',PR,D,'Pulsa SAMPLE SELECT | Pulsa ENCODER','LOAD KIT también en un kit vacío','LOAD KIT abre en WHOLE KIT: pulsa otra vez para cargar todos los bancos o elige los que quieras. Un kit de MPC con un solo banco lleno se carga al momento.','CHANGELOG 0.18.0 › Changed',a='cargar kit, bancos')
t('mld18-open-track','0.18.0',PT,D,'Mantén SHIFT | Pulsa PAD 16','El proyecto abre en la pista donde lo guardaste','Antes siempre abría en la pista 1.','CHANGELOG 0.18.0 › Changed')
# 0.17.1
t('mld171-kit-midifx','0.17.1',PL,D,'Pulsa B2 | Pulsa ENCODER','MIDI FX en kits','La página MIDI FX del Stage de un kit (la última en B2) es una cadena para todo el kit, con STRUM, ECHO, RANDOM y plugins. Los pads A01–F12 pasan por la cadena; F13–H16 suenan sin ella. En un kit ECHO no tiene PITCH, RANDOM no tiene OCTAVE ni RANGE y no hay SCALE.','CHANGELOG 0.17.1 › Added',cav='Un proyecto así abierto en Melodee 0.17.0 o anterior pierde los MIDI FX del kit al guardarlo.',a='midi fx kit, strum, echo, random')
t('mld171-shift-knobs','0.17.1',PL,D,'Mantén SHIFT | Gira K1','Segundos valores de un plugin MIDI FX','SHIFT + K1–K3 giran los segundos valores de un plugin MIDI FX, en su tira y en su página completa.','CHANGELOG 0.17.1 › Fixed')
t('mld171-samples-clean','0.17.1',PT,D,'Mantén SHIFT | Pulsa PAD 16 | Pulsa B1','La carpeta de samples ya no se llena de recortes','Al guardar, el proyecto copia solo lo que suena. Antes copiaba también los recortes que solo UNDO podía recuperar.','CHANGELOG 0.17.1 › Fixed')
t('mld171-rename','0.17.1',PT,D,'Mantén SHIFT | Pulsa PAD 16','Cambiar el nombre de un proyecto ya no pisa otro','Si pones el nombre de otro proyecto, el abierto conserva su nombre y su archivo. Un proyecto renombrado conserva sus loops y samples.','CHANGELOG 0.17.1 › Fixed')
t('mld171-mpc-timesig','0.17.1',PT,D,'Mantén SHIFT | Pulsa PAD 16 | Pulsa B2','Proyectos de MPC: cada secuencia con su compás','Al abrir un proyecto de la MPC con tempo global, cada secuencia conserva su compás. Si son distintos se activa BPM per clip, con todos los clips al tempo global.','CHANGELOG 0.17.1 › Fixed')
# 0.17.0
t('mld17-midifx','0.17.0',PL,E,'Pulsa B2 | Pulsa ENCODER','MIDI FX: efectos que cambian las notas','Una pista de plugin, keygroup o MIDI puede tener una cadena de hasta cuatro MIDI FX. En Stage pulsa B2 hasta MIDI FX y pulsa el encoder sobre el +. STRUM toca un acorde nota a nota, ECHO repite notas a tempo, SCALE lleva la pista a otra tonalidad y escala, y RANDOM cambia velocidad y octava o quita notas.','CHANGELOG 0.17.0 › Added',cav='No cambian los clips: SEQ RECORD y las exportaciones (MIDI, Live, MPC) guardan las notas sin MIDI FX.',a='midi fx, strum, echo, scale, random, arpegio')
t('mld17-scale','0.17.0',PL,D,'Pulsa B2 | Pulsa ENCODER','MIDI FX SCALE: tocar siempre en la escala','En Steps cada tecla toca la nota siguiente de la escala. Convert pasa las notas de la tonalidad del proyecto a otra. Nearest, Up, Down y Drop solo cambian las notas que no están en la escala. MOVE sube o baja por la escala. En el modo Drums no hace nada.','CHANGELOG 0.17.0 › Added',a='escala, scale, tonalidad')
t('mld17-plugins','0.17.0',PL,D,'Pulsa B2 | Pulsa ENCODER','Plugins MIDI FX (CLAP y VST2 de 64 bit)','En MIDI FX, pulsa el encoder sobre el + y elige Plug-ins. La lista tiene los que se declaran MIDI FX; ALL PLUG-INS abre la carpeta Plugins, y el que elijas ahí se añade a la lista con una chincheta. ERASE lo quita de la lista sin borrar el archivo.','CHANGELOG 0.17.0 › Added',cav='VST3, LV2 y VST2 de 32 bit todavía no funcionan ahí. Un plugin que cuelga Melodee sale como «Stopped Melodee» y no se vuelve a abrir hasta que lo elijas.')
# 0.16.0
t('mld16-looper-pedals','0.16.0',SG,E,'Mantén SHIFT | Toca PAD 8','Pedales para el Looper','Settings › MIDI tiene cuatro filas nuevas: Remote loop record CC, Remote loop play CC, Remote loop undo CC y Remote next loop CC. Los pedales funcionan en todas las páginas. Un CC aprendido sale de la fila que lo tenía.','CHANGELOG 0.16.0 › Added',a='pedal, looper, cc, footswitch')
t('mld16-mute-rec','0.16.0',SQ,D,'Pulsa SEQ RECORD | Mantén MUTE | Toca PAD','Grabar los mute de las pistas','Con SEQ RECORD activado, mantén MUTE en el mezclador y pulsa el pad de una pista: el mute se graba en el clip que toca esa pista y sale en Motion como TRACK MUTE.','CHANGELOG 0.16.0 › Added',a='mute, grabar mute, motion')
t('mld16-record-fx','0.16.0',GR,E,'Mantén SHIFT | Pulsa SAMPLE | Pulsa B2','Efectos de la entrada desde Record','En Record, B2 (FX) abre los efectos de la entrada (hasta seis, también plugins): ahí B2 es MONITOR, B3 (REC WET) graba con los efectos y B1 vuelve. El KNOB FX de Record pasa a SHIFT + B2.','CHANGELOG 0.15.2 y 0.16.0',a='efectos entrada, input fx, rec wet, monitor')
t('mld16-saveas-folder','0.16.0',PT,D,'Mantén SHIFT | Pulsa B1 | Gira K3','SAVE AS elige la carpeta','K3 (FOLDER) elige dónde se guarda el proyecto o crea una carpeta nueva.','CHANGELOG 0.16.0 › Added',a='carpeta, guardar como')
t('mld16-find','0.16.0',PT,E,'Mantén SHIFT | Pulsa B2 | Toca PAD','Buscar un proyecto por el nombre','En la lista de proyectos, SHIFT + B2 (FIND) y escribe con los pads una parte del nombre. La lista abre en el último proyecto que cargaste.','CHANGELOG 0.16.0 › Added',a='buscar proyecto, find')
t('mld16-kit-sendfx','0.16.0',PR,D,'Pulsa SAMPLE SELECT | Pulsa B2','Un kit trae sus efectos de envío','Un kit de otro proyecto o de un archivo de banco llega con los buses y submezclas que usan sus pads. B2 (SEND FX) en LOAD KIT los deja fuera.','CHANGELOG 0.16.0 › Added',cav='Los archivos de banco llevan los efectos si se guardan con esta versión o posterior.')
t('mld16-stems','0.16.0',ED,D,'Gira K1','STEMS hace solo lo que necesitas','K1 (MAKE): cuatro stems, voz e instrumental, solo uno de esos dos, o la batería y el resto.','CHANGELOG 0.16.0 › Added',a='stems, separar, voz, instrumental')
t('mld16-name','0.16.0',MN,D,'Toca PAD | Toca PAD 1 | Toca PAD 3','Escribir nombres como en un teléfono','En la hoja Name, toca cada tecla una vez por letra y Melodee adivina la palabra; los pads 1 y 3 recorren las otras opciones. Recuerda las palabras de tus nombres.','CHANGELOG 0.16.0 › Changed',a='nombre, escribir, teclado')
t('mld16-sd','0.16.0',MN,D,'Mantén SHIFT | Toca PAD 8','Acceso a la tarjeta con pistas de audio o congeladas','Melodee cierra sus archivos antes de dar la tarjeta al ordenador. Si uno sigue abierto tras 5 s, la página dice IN USE.','CHANGELOG 0.16.0 › Fixed')
# 0.15.3 / 0.15.2
t('mld153-audio-monitor','0.15.3',GR,D,'Pulsa SEQ RECORD','Oír los efectos de una pista de audio al grabar','La entrada en directo de una pista de audio suena por la pista: efectos, EQ, compresor, nivel, pan, mute, solo y envíos. Las tomas se graban sin los efectos de la pista. Suena 3 dB más fuerte que antes.','CHANGELOG 0.15.3 › Changed')
t('mld152-input-chain','0.15.2',MX,E,'Pulsa MIXER | Pulsa B1 | Pulsa B1','Cadena de efectos en la entrada (guitarra o micro)','En el canal Input del mezclador, pulsa B1 otra vez para FX: hasta seis efectos y plugins. SHIFT + KNOB FX en ese canal abre la cadena. RECORD › INPUT decide si las tomas llevan los efectos (WET) o no (DRY).','CHANGELOG 0.15.2 › Added',a='entrada, input, guitarra, micro, cadena')
t('mld152-shift-labels','0.15.2',MN,D,'Mantén SHIFT','Las teclas muestran su función con SHIFT','Una tecla B1–B3 con segunda función lleva una flecha; con SHIFT pulsado la flecha se rellena y la tecla dice esa función. Una barra encima marca dónde estás, los puntos indican páginas y algunas teclas tienen luz de encendido.','CHANGELOG 0.15.2 › Changed')
t('mld152-fx-fix','0.15.2',MX,D,'Mantén SHIFT | Pulsa KNOB FX','Shimmer y Tape echo ya no se disparan','Shimmer ya no sube solo de volumen y Tape echo siempre se apaga (por encima de 75 de FEEDBACK las repeticiones suenan algo más bajas).','CHANGELOG 0.15.2 › Fixed')
t('mld152-tune-keygroup','0.15.2',ED,D,'Mantén SHIFT | Pulsa B1','Afinar un keygroup de un sample','SHIFT + B1 en TUNE afina un keygroup de un solo sample, como un pad de kit.','CHANGELOG 0.15.2 › Fixed')
assert len({d['id'] for d in new})==len(new)
m=re.search(r'const ALL\s*=\s*(\[.*?\]);\n',h,re.S); A=json.loads(m.group(1))
A=[x for x in A if not re.match(r'mld(152|153|16|17|171|18)-',x['id'])]
U={'mld-rec-pad':dict(goal='En un kit, SAMPLE RECORD graba en un pad como en la app de Akai. SHIFT + SAMPLE abre Record (con Input Config): B2 (FX) abre los efectos de la entrada y SHIFT + B2 pone Knob FX en la entrada.',caveat='Cambiado en Melodee versión 0.16.0.')}
for x in A:
    if x['id'] in U:
        for k,v in U[x['id']].items(): x[k]=v
        x['src']=SRC
A+=new
h=h[:m.start(1)]+json.dumps(A,ensure_ascii=False,separators=(',',':')).replace('</','<\\/')+h[m.end(1):]
m=re.search(r'const ALIASES\s*=\s*(\{.*?\});\n',h,re.S); AL=json.loads(m.group(1)); AL.update(al)
h=h[:m.start(1)]+json.dumps(AL,ensure_ascii=False,separators=(',',':'))+h[m.end(1):]
m=re.search(r'const RECIPES\s*=\s*(\[.*?\]);\n',h,re.S); R=json.loads(m.group(1))
R=[r for r in R if r['id']!='mld16-r-pedal']
R.append({'dev':'mpcm','id':'mld16-r-pedal','title':'Manejar el Looper con un pedal','desc':'Con las filas Remote loop de Melodee 0.16.0 y un pedal MIDI.','steps':[['mld16-looper-pedals','Conecta el pedal (MIDI o USB HOST) y en Settings › MIDI aprende Remote loop record CC y Remote loop play CC.'],['mld16-looper-pedals','Si tu pedal tiene más interruptores, aprende también Remote loop undo CC y Remote next loop CC.'],['mld16-record-fx','Para cantar o tocar con efectos, ponlos en la entrada desde Record (B2 FX) y elige REC WET si quieres grabarlos.']]})
h=h[:m.start(1)]+json.dumps(R,ensure_ascii=False,separators=(',',':'))+h[m.end(1):]
h=re.sub(r"sub:'Melodee 0\.[0-9.]+'","sub:'Melodee 0.18.0'",h); h=re.sub(r"fw:'Melodee 0\.[0-9.]+'","fw:'Melodee 0.18.0'",h)
open(P,'w').write(h); print(len(new),'nuevas;',sum(1 for x in A if x['dev']=='mpcm'),'mpcm')
