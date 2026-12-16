# Añade a Chuleta Beat la guía de ScratchHead (plugin de Sampled Head para Melodee) como fichas, recetas y glosario.
import json, sys, re
P = sys.argv[1]
s = open(P, encoding='utf-8').read()
CAT = 'ScratchHead (scratch)'
SRC = 'ScratchHead 1.4 (Sampled Head)'
def F(id, tier, combo, buttons, action, goal, context='', ref='', caveat=None):
    e = {"id": id, "dev": "mpcm", "category": CAT, "tier": tier, "combo": combo, "action": action, "goal": goal,
         "context": context, "src": SRC, "ref": ref, "buttons": buttons}
    if caveat: e["caveat"] = caveat
    return e
fichas = [
 F("sh-install","essential",["Toca USB"],["USB"],"Instala o actualiza ScratchHead",
   "Copia ScratchHead-1.0.0-melodee.zip a la carpeta Melodee/Plugins de la tarjeta, o con la MPC por USB-C abre http://melodee.local › Device › Plug-ins y suelta el zip. Melodee lo descomprime al abrir la lista de plug-ins; desde Melodee 0.10.3, si copias el plug-in encima del que había, se recarga solo.",
   "Melodee 0.9 o posterior en la MPC Sample.","LEEME.txt › Instalar",
   "Cada zip nuevo sustituye la carpeta ScratchHead entera: no guardes muestras tuyas dentro de Plugins/ScratchHead."),
 F("sh-new-track","essential",["Mantén PAD BANK","Toca PAD","Pulsa ENCODER"],["PAD BANK","PAD","ENCODER"],"Pon ScratchHead en una pista",
   "PAD BANK + un pad elige una pista vacía; gira el encoder hasta Plug-in, púlsalo y elige ScratchHead (está entre los instrumentos). Ya trae sonidos en los pads.",
   "Una pista vacía del proyecto.","LEEME.txt › Preparar"),
 F("sh-panel","essential",["Pulsa B1"],["B1"],"Abre la pantalla de ScratchHead (PANEL)",
   "En la pista de ScratchHead, B1 pasa por PRESETS, PANEL y EDIT: PANEL es la pantalla del plugin, con el vinilo que gira, el pad elegido, sus 16 pads y los mandos.",
   "Pista de ScratchHead elegida.","LEEME.txt › Preparar"),
 F("sh-fader","essential",["Mantén SHIFT","Toca PAD 9","Gira ENCODER"],["SHIFT","PAD 9","ENCODER","FADER"],"El fader es el plato: ponlo en Mod Wheel",
   "SHIFT + pad 9 abre la página Fader; gira el encoder hasta Mod Wheel (al elegirlo con el encoder se queda fijo) y vuelve a pulsar SHIFT + pad 9 para salir. Desde ahí el fader mueve el disco.",
   "Pista de ScratchHead elegida.","LEEME.txt › Preparar",
   "El fader no puede mover parámetros de un plug-in directamente: ScratchHead lo lee como Mod Wheel (o Pitch Bend, que Melodee devuelve al centro al soltar)."),
 F("sh-takeover","deep-dive",["Mantén SHIFT","Toca PAD 8"],["SHIFT","PAD 8"],"Que el fader responda al momento",
   "En Settings (SHIFT + pad 8), fila KNOBS, elige Instant: el fader y los mandos actúan en cuanto los tocas, sin esperar a cruzar el valor (Pickup).",
   "","Settings › KNOBS"),
 F("sh-drums","deep-dive",["Mantén SAMPLE","Gira K3"],["SAMPLE","K3"],"Pads como en un kit (A01–D16)",
   "Con SAMPLE mantenido salen las teclas: K3 (layout) en Drums reparte los pads como en un kit, y la pantalla de ScratchHead los llama A01–D16. No es obligatorio: cada muestra va a la nota del pad que tocaste.",
   "Pista de ScratchHead elegida.","LEEME.txt › Preparar"),
 F("sh-scratch","essential",["Toca PAD","Mueve FADER"],["PAD","FADER"],"Haz scratch",
   "El pad pone su muestra en el plato y suena desde el principio. Mueve el fader: agarra el disco donde esté, subir = adelante y bajar = atrás. Fader quieto = disco parado; al dejarlo un momento, el disco vuelve a girar solo (en ~0,1 s, como con slipmat).",
   "Fader en Mod Wheel (ficha «El fader es el plato»).","LEEME.txt › Tocar",
   "Si arrastras el fader muy despacio, el disco puede soltarse a mitad: sube SOLTAR en la página 3/4."),
 F("sh-assign","essential",["Toca PAD","Pulsa ENCODER","Gira ENCODER","Pulsa ENCODER"],["PAD","ENCODER","SHIFT","−"],"Elige la muestra de un pad",
   "En PANEL toca el pad (o elígelo girando el encoder) y pulsa el encoder: se abre el navegador en la carpeta de la muestra del pad. Gira para moverte (con SHIFT, de 8 en 8) y pulsa para entrar en una carpeta o asignar el .wav. «< ATRAS (SUBIR)» o − suben un nivel; «# INICIO» lleva a los atajos (ficha «Navegador: INICIO y tarjeta»).",
   "","LEEME.txt › Asignar muestras",
   "Al asignar una muestra nueva, el pitch y el corte de ese pad vuelven a cero. Solo lee .wav. Al pad de corte (el 4 de cada banco) no se le puede poner sonido. En un banco en escala, el .wav que elijas se reparte por la escala (ficha «Reparte un sample por la escala»)."),
 F("sh-preview","essential",["Gira ENCODER","Pulsa MUTE"],["ENCODER","MUTE"],"Preescucha en el navegador",
   "En el navegador de ScratchHead, al pararte un momento en un .wav suena solo. MUTE lo vuelve a tocar. Si pasas rápido por la lista no carga nada.",
   "Navegador de ScratchHead abierto.","LEEME.txt › Asignar muestras"),
 F("sh-erase","deep-dive",["Toca PAD","Pulsa ERASE"],["PAD","ERASE"],"Quita la muestra de un pad",
   "En la pantalla del vinilo, ERASE vacía el pad elegido (en un banco de sonidos sueltos; en un banco en escala cambia la octava). En el navegador, ERASE cancela y vuelve al vinilo.",
   "PANEL de ScratchHead.","LEEME.txt › Asignar muestras"),
 F("sh-loop","essential",["Toca PAD","Pulsa MUTE"],["PAD","MUTE"],"Pon un pad en loop",
   "En la pantalla del vinilo, MUTE pulsado solo (sin pads) pone o quita el loop del pad elegido (marca blanca en su casilla). En loop se repite de Inicio a Fin y puedes hacer scratch pasando por el final. Toca otra vez el pad para pararlo.",
   "PANEL de ScratchHead.","LEEME.txt › Tocar",
   "El botón LOOP de la MPC es del looper de Melodee: un plug-in no puede usarlo, por eso va en MUTE."),
 F("sh-pages","essential",["Pulsa −","Pulsa +"],["−","+","K1","K2","K3"],"Páginas de mandos de ScratchHead",
   "− / + cambian la página de K1–K3: 1/7 TOCAR (Volumen, Pitch, Recorrido) · 2/7 CORTAR (Inicio, Fin, Pitch) · 3/7 AJUSTE FINO (Inercia, Soltar, Motor) · 4/7 CROSSFADER (Al pulsar, Fundido, Pad corte) · 5/7 BANCO (Modo, Sonido, Escala) · 6/7 BANCO (Raíz, Octava, Nota sample). Viene ajustado como un Technics 1200: no hace falta tocar la 3/7. · 7/7 LOOP Y TEMPO (Reproducción, Tempo, Tiempos)",
   "PANEL de ScratchHead.","LEEME.txt › Mandos"),
 F("sh-pitch","essential",["Toca PAD","Gira K2"],["PAD","K2"],"Pitch de cada pad",
   "Toca el pad y gira K2 (Pitch, página 1/7 o 2/7): −12 a +12 semitonos, solo para ese pad. Acelera o frena el disco, como en un sampler (tono y duración a la vez). Al elegir otro pad, el mando muestra el suyo.",
   "PANEL de ScratchHead.","LEEME.txt › Mandos"),
 F("sh-cut","essential",["Pulsa +","Gira K1","Gira K2","Gira ENCODER"],["+","K1","K2","ENCODER","SHIFT"],"Corta el inicio y el fin de un pad",
   "Página 2/7 CORTAR: K1 Inicio y K2 Fin del pad elegido, sobre su onda (inicio naranja, fin blanco). Al moverlos suena el trozo. La rueda afina el último que tocaste: 2 ms por paso, 20 ms con SHIFT. El pad, el scratch y el loop usan ese trozo: al hacer scratch el disco hace tope en el Inicio y en el Fin y no deja oír lo que has cortado.",
   "PANEL de ScratchHead, página 2/7.","LEEME.txt › Mandos"),
 F("sh-sounds","deep-dive",["Pulsa PAD BANK"],["PAD BANK","PAD"],"Sonidos de serie de ScratchHead",
   "Un ScratchHead nuevo trae: banco A = 15 clásicos de scratch (Sonidos/clasicos; el pad 4 es el corte), banco B = escala con el bajo hip hop (Do menor pentatónica) y bancos C y D libres. Los sonidos propios y las voces siguen en Sonidos de serie para cargarlos con el navegador. Un proyecto guardado conserva sus propios pads.",
   "","LEEME.txt › Instalar"),
 F("sh-fine","deep-dive",["Pulsa +","Gira K1"],["+","K1","K2","K3"],"Ajuste fino del plato",
   "Página 3/7: K1 Inercia (masa del plato), K2 Soltar (tiempo con el fader quieto hasta soltar el disco) y K3 Motor (lo que tarda en volver a girar; al mínimo se queda parado). De fábrica: ajuste Technics 1200.",
   "PANEL de ScratchHead, página 3/7.","LEEME.txt › Mandos"),
 F("sh-log","deep-dive",["Toca USB"],["USB"],"Si una muestra o carpeta no carga",
   "ScratchHead escribe Melodee/Plugins/ScratchHead/registro.txt con la tarjeta que ha encontrado, las rutas que ve y los errores (archivos que no puede leer, carpetas que no puede abrir). Ábrelo desde http://melodee.local › Files.",
   "","LEEME.txt"),
 F("sh-home","essential",["Pulsa ENCODER","Gira ENCODER","Pulsa ENCODER"],["ENCODER","−","ERASE"],"Navegador: INICIO y tarjeta",
   "Cada carpeta del navegador empieza con «< ATRAS (SUBIR)» y «# INICIO». INICIO tiene los atajos: SONIDOS DE SERIE, KITS DE SCRATCH (los 4 kits de serie), TARJETA SD (TODO) para buscar en cualquier carpeta de la tarjeta, BANCOS SCRATCHHEAD (los packs de SP Bank Head), MELODEE SAMPLES y ULTIMA CARPETA (de la que cargaste el último sonido). Abajo está la ayuda: PULSA abre o elige, − sube, ERASE sale.",
   "Navegador de ScratchHead abierto.","LEEME.txt › Asignar muestras",
   "Si TARJETA SD no muestra tus carpetas, mira registro.txt (ficha «Si una muestra o carpeta no carga»)."),
 F("sh-crossfader","essential",["Toca PAD","Mantén PAD 4","Mueve FADER"],["PAD","PAD 4","FADER"],"Corta el sonido con el pad 4 (crossfader)",
   "El pad 4 de cada banco (A04, B04, C04, D04) no tiene sonido: es el corte del crossfader de una mesa de DJ. Mientras lo mantienes, el sonido se corta; al soltarlo vuelve. El disco sigue moviéndose debajo, así que con una mano en el fader y otra en el pad 4 haces transformers, chirps y flares. En la rejilla de pads lleva una X y se pone rojo mientras corta.",
   "PANEL de ScratchHead, cualquier banco.","LEEME.txt › Crossfader",
   "Tocar el pad 4 no cambia el pad elegido ni el sonido que está en el plato."),
 F("sh-xf-settings","deep-dive",["Pulsa +","Gira K1","Gira K2","Gira K3"],["+","K1","K2","K3"],"Ajusta el corte: modo (encoder), fundido y pad",
   "Más rápido (1.3): elige el pad de corte en la pantalla (púlsalo con el plato parado o llega a él con la rueda) y pulsa el encoder: cambia entre PULSAR: CORTA (de fábrica: suena y pulsar corta) y PULSAR: SUENA (en silencio y solo suena mientras pulsas, para transformers); debajo del nombre se ve el modo. También en la página 4/7 CROSSFADER: K1 Al pulsar = CORTA o ABRE. K2 Fundido = lo que tarda en cerrar o abrir, de 0,3 a 10 ms (1,5 ms de fábrica; menos = más seco). K3 Pad corte = qué posición hace de corte en los cuatro bancos (pad 1 a 16), o NINGUNO.",
   "PANEL de ScratchHead, página 4/7.","LEEME.txt › Mandos"),
 F("sh-bank","essential",["Pulsa PAD BANK","Mantén SHIFT","Pulsa PAD BANK"],["PAD BANK","SHIFT"],"Cambia de banco (A, B, C, D)",
   "PAD BANK pasa al banco siguiente y SHIFT + PAD BANK al anterior, como en cualquier pista de Melodee. La letra del banco sale a la derecha de la rejilla de pads. De serie: A = clásicos de scratch, B = escala con el bajo, C y D libres.",
   "Pista de ScratchHead con los pads en Drums (ficha «Pads como en un kit»).","LEEME.txt › Bancos en escala"),
 F("sh-scale","essential",["Toca PAD","Pulsa +","Gira K1","Gira K2","Gira K3"],["PAD","+","K1","K2","K3"],"Convierte un banco en escala y elige su sonido",
   "Toca un pad del banco (así ScratchHead sabe qué banco editas). Pulsa + hasta la página 5/7 BANCO: K1 Modo = ESCALA, K2 Sonido = BAJO HIP HOP, THEREMIN, LEAD G-FUNK, RHODES o PIANO (o SAMPLE), K3 Escala. Los 15 pads (todos menos el 4) tocan las notas de la escala de abajo arriba, desde la raíz en el pad 1, y el fader las scratchea: melodías a base de scratch.",
   "PANEL de ScratchHead, página 5/7.","LEEME.txt › Bancos en escala",
   "Al elegir un instrumento sale «GENERANDO...» unos segundos: los sonidos se crean en la MPC. Con K1 en SUELTOS el banco recupera los sonidos sueltos que tenía."),
 F("sh-root","essential",["Pulsa +","Gira K1","Pulsa ERASE"],["+","K1","K2","K3","ERASE"],"Nota raíz y octava del banco en escala",
   "Página 6/7 BANCO: K1 Raíz (DO…SI), K2 Octava (−1, 0, +1) y K3 Nota sample. En la pantalla del vinilo, ERASE cambia la octava de todo el banco: 0 → +1 → −1 → 0.",
   "PANEL de ScratchHead, banco en escala.","LEEME.txt › Bancos en escala",
   "Escalas: menor y mayor pentatónica, blues, mayor, menor, dórica, mixolidia, menor armónica, frigia y cromática. Con 15 pads la pentatónica cubre 3 octavas; la mayor o la menor, algo más de 2."),
 F("sh-scale-sample","essential",["Toca PAD","Pulsa ENCODER","Gira ENCODER","Pulsa ENCODER"],["PAD","ENCODER","K3"],"Reparte un sample por la escala",
   "En un banco en escala, toca uno de sus pads y pulsa el encoder: el .wav que elijas en el navegador se reparte por los 15 pads en la escala del banco. ScratchHead detecta su nota; si se equivoca, corrígela con K3 Nota sample (página 6/7).",
   "PANEL de ScratchHead, banco en escala.","LEEME.txt › Bancos en escala",
   "Suena más natural una octava arriba y abajo de la nota del sample; más lejos cambia de carácter."),
]
fichas += [
 F("sh-full-bank","essential",["Toca PAD","Pulsa ENCODER","Gira ENCODER","Pulsa ENCODER"],["PAD","ENCODER"],"Carga un banco completo de una vez",
   "Toca un pad del banco que quieres llenar y pulsa el encoder. En # INICIO → BANCOS SCRATCHHEAD entra en la carpeta del pack: la primera fila es «> CARGAR BANCO ENTERO». Púlsala y se cargan todos sus sonidos. Si el pack trae varios bancos (A…D), cada uno va a su letra; si trae uno solo, va al banco del pad que tenías elegido.",
   "PANEL de ScratchHead 1.1 o posterior; pack copiado en Melodee/Samples/ScratchHead/<pack>/ (SP Bank Head › Para la máquina › ScratchHead).","LEEME.txt › Cargar un banco completo",
   "El banco se vacía antes y queda en SUELTOS (si estaba en escala, deja de estarlo). El pad 4 nunca recibe sonido: es el corte del crossfader."),
 F("sh-fill-bank","deep-dive",["Toca PAD","Pulsa ENCODER","Gira ENCODER","Pulsa ENCODER"],["PAD","ENCODER"],"Llena un banco con una carpeta de .wav",
   "Toca un pad del banco, pulsa el encoder y entra en cualquier carpeta con .wav. La primera fila es «> LLENAR BANCO X: CARPETA»: pone los .wav de la carpeta en el banco por orden alfabético, saltando el pad 4.",
   "PANEL de ScratchHead 1.1 o posterior, banco en SUELTOS.","LEEME.txt › Cargar un banco completo",
   "Caben 15 sonidos por banco; si la carpeta tiene más, el aviso dice cuántos quedan fuera. Numera los archivos (01_, 02_…) para elegir el orden."),
]
fichas += [
 F("sh-kits","essential",["Toca PAD","Pulsa ENCODER","Gira ENCODER","Pulsa ENCODER"],["PAD","ENCODER"],"Usa los kits de scratch de serie",
   "ScratchHead trae 4 kits de efectos de scratch: Practice Yo Vol 1_2 A (8 sonidos), Practice Yo Cuts 7 B (8), Skratch Fu Fingers A (7) y Skratch Fu Fingers B (5). Toca un pad del banco donde lo quieres, pulsa el encoder → # INICIO → KITS DE SCRATCH → el kit. «> CARGAR BANCO ENTERO» pone el kit en ese banco; o elige un .wav de la lista para ponerlo solo en el pad elegido.",
   "PANEL de ScratchHead 1.2 o posterior.","LEEME.txt › Kits de scratch de serie",
   "El pad 4 sigue siendo el corte del crossfader. Los kits están en Sonidos/kits y se cambian al actualizar el plugin: guarda tus sonidos fuera de Plugins/ScratchHead."),
]
fichas += [
 F("sh-proj","essential",["Toca PAD","Pulsa ENCODER","Pulsa ENCODER"],["PAD","ENCODER"],"Carga los sonidos de los pads de tu proyecto",
   "Toca un pad de ScratchHead, pulsa el encoder → # INICIO → «PADS DEL PROYECTO»: salen los pads del proyecto abierto en Melodee con sus samples (si hay varias pistas, elige la pista). Un pad («A01 KICK») va al pad elegido con su trozo, su pitch y su loop; «BANCO A ENTERO EN C» pasa los 16 pads de ese banco al banco del pad elegido.",
   "PANEL de ScratchHead 1.4 o posterior.","LEEME.txt › Novedades 1.4",
   "Lee el proyecto guardado en la tarjeta: guarda el proyecto después de poner samples nuevos en los pads. «PROYECTOS DE MELODEE» abre cualquier otro proyecto igual."),
 F("sh-loop-tempo","essential",["Toca PAD","Pulsa +","Gira K1","Gira K2","Gira K3"],["PAD","+","K1","K2","K3"],"Loop al tempo del proyecto",
   "Toca el pad y pasa con + a la página 7/7 LOOP Y TEMPO: K1 Reproducción = LOOP (o ONE SHOT), K2 Tempo = STRETCH (al tempo de Melodee sin cambiar el tono) o VINILO (cambiando la velocidad), K3 Tiempos = AUTO o las negras que dura el trozo (1–64). Debajo sale su tempo y a cuánto se pone.",
   "PANEL de ScratchHead 1.4 o posterior.","LEEME.txt › Novedades 1.4",
   "Usa el trozo del pad (Inicio y Fin, página 2/7): recórtalo justo a los compases. El stretch suena mientras el plato gira solo; al scratchear se lee el disco tal cual."),
]
recetas = [
 {"dev":"mpcm","id":"sh-proj-loop","title":"El loop de tu proyecto, en ScratchHead y al tempo","desc":"El mismo sample de los pads, sin buscarlo en la tarjeta.","steps":[
   ["sh-proj","Guarda el proyecto; en ScratchHead toca un pad, pulsa el encoder → # INICIO → PADS DEL PROYECTO → el pad del loop."],
   ["sh-loop-tempo","En la página 7/7 pon LOOP y Tempo = STRETCH."],["sh-scratch","Toca el pad: el loop va al tempo; muévelo con el fader para scratchearlo."]]},
 {"dev":"mpcm","id":"sh-kits-rec","title":"Scratch con los kits de serie","desc":"Cuatro bancos de efectos de scratch listos, sin preparar nada.","steps":[
   ["sh-kits","Toca C01, pulsa el encoder → # INICIO → KITS DE SCRATCH → Skratch Fu Fingers A → «> CARGAR BANCO ENTERO»."],
   ["sh-kits","Toca D01 y repite con Practice Yo Vol 1_2 A."],
   ["sh-bank","Pasa de banco con PAD BANK y scratchea: A clásicos, C y D los kits."],
   ["sh-crossfader","Corta con el pad 4 de cada banco, como el crossfader."]]},
 {"dev":"mpcm","id":"sh-pack","title":"Un pack de SP Bank Head en ScratchHead","desc":"De una pista larga a los cuatro bancos llenos, sin asignar pad a pad.","steps":[
   ["sh-full-bank","En SP Bank Head › Separar sonidos, pulsa «Para la máquina» › ScratchHead y copia la carpeta del pack a la tarjeta, en Melodee/Samples/ScratchHead/."],
   ["sh-install","Conecta la tarjeta a la MPC Sample (o cópiala por USB)."],
   ["sh-full-bank","En ScratchHead, pulsa el encoder → # INICIO → BANCOS SCRATCHHEAD → tu pack → «> CARGAR BANCO ENTERO»."],
   ["sh-bank","Pasa de banco con PAD BANK y scratchea cada sonido."]]},
 {"dev":"mpcm","id":"sh-first","title":"Primer scratch con ScratchHead","desc":"Del zip al fader moviendo el disco.","steps":[
   ["sh-install","Instala ScratchHead en la tarjeta."],["sh-new-track","Ponlo en una pista vacía."],["sh-panel","Abre su pantalla con B1 (PANEL)."],
   ["sh-fader","Pon el fader en Mod Wheel."],["sh-scratch","Toca un pad y mueve el fader."],["sh-crossfader","Corta con el pad 4 mientras mueves el fader."]]},
 {"dev":"mpcm","id":"sh-transformer","title":"Transformer y flare con el pad de corte","desc":"Fader en una mano y el pad 4 en la otra, como en una mesa de DJ.","steps":[
   ["sh-scratch","Toca un clásico (A01, por ejemplo) y mueve el fader despacio."],["sh-crossfader","Mientras mueves el fader, toca el pad 4 a golpes cortos: cada toque corta el sonido (transformer)."],
   ["sh-xf-settings","Si lo prefieres al revés (en silencio y solo suena al pulsar): con el pad de corte elegido, pulsa el encoder (PULSAR: SUENA)."],["sh-xf-settings","Baja el Fundido para un corte más seco."]]},
 {"dev":"mpcm","id":"sh-melody","title":"Melodía scratcheada en escala","desc":"El banco B ya viene con el bajo en Do menor pentatónica.","steps":[
   ["sh-bank","Pasa al banco B con PAD BANK."],["sh-scratch","Toca un pad y scratchea la nota con el fader; cambia de pad para hacer la melodía."],
   ["sh-root","Cambia la raíz en la página 6/7 y la octava con ERASE."],["sh-scale","Prueba otro sonido (theremin, lead G-funk, Rhodes, piano) en la página 5/7."],
   ["sh-crossfader","Corta con el pad 4 para separar las notas."]]},
 {"dev":"mpcm","id":"sh-mysample","title":"Tu propio sonido en escala","desc":"Una voz, un golpe de guitarra o un scratch repartido por 15 notas.","steps":[
   ["sh-bank","Pasa al banco C o D con PAD BANK."],["sh-scale","Toca un pad y pon K1 Modo = ESCALA en la página 5/7."],
   ["sh-scale-sample","Pulsa el encoder y elige tu .wav."],["sh-root","Elige raíz y escala; corrige la nota del sample si hace falta."]]},
 {"dev":"mpcm","id":"sh-sound","title":"Preparar tus sonidos de scratch","desc":"Elige, escucha, corta y afina cada pad.","steps":[
   ["sh-assign","Abre el navegador desde el pad."],["sh-preview","Escucha antes de elegir."],["sh-cut","Deja solo el trozo que quieres."],
   ["sh-pitch","Ajusta el pitch del pad."],["sh-loop","Ponlo en loop si es una base."]]},
]
glosario = [
 {"dev":"mpcm","term":"ScratchHead","text":"Plug-in de instrumento de Sampled Head para Melodee: cada pad pone su muestra en un plato de vinilo y el fader (como Mod Wheel) lo mueve adelante y atrás, como un Technics 1200 con slipmat."},
 {"dev":"mpcm","term":"Plato / Recorrido (ScratchHead)","text":"El plato es el disco que mueve el fader. Recorrido es cuánto disco cabe en todo el recorrido del fader (de fábrica 0,55 s)."},
 {"dev":"mpcm","term":"Pad de corte (ScratchHead)","text":"El pad 4 de cada banco de ScratchHead: no suena, corta o abre el sonido mientras lo pulsas, como el crossfader de una mesa de DJ. Se cambia en la página 4/7 CROSSFADER."},
 {"dev":"mpcm","term":"Banco en escala (ScratchHead)","text":"Banco de ScratchHead cuyos 15 pads tocan las notas de una escala (raíz en el pad 1) con un instrumento generado por la app o con un sample tuyo; sirve para hacer melodías scratcheadas."},
 {"dev":"mpcm","term":"scratchhead-banco.txt (ScratchHead)","text":"Archivo que SP Bank Head deja en cada pack para ScratchHead: dice qué .wav va en cada pad (A01, A02, A03, A05…). ScratchHead 1.1 o posterior lo lee y carga el banco entero con «> CARGAR BANCO»."},
 {"dev":"mpcm","term":"Transformer (scratch)","text":"Scratch en el que el disco se mueve despacio mientras el crossfader corta y abre el sonido muy rápido; en ScratchHead se hace con el fader y el pad de corte."},
 {"dev":"mpcm","term":"Soltar / Motor (ScratchHead)","text":"Soltar: tiempo con el fader quieto hasta que se suelta el disco. Motor: lo que tarda el disco en volver a girar a su velocidad al soltarlo."},
]
def load(name):
    i = s.index('const ' + name + ' = '); j = s.index('\n', i)
    return i, j, json.loads(s[i + len('const ' + name + ' = '):j].rstrip().rstrip(';'))
def put(name, add, key):
    global s
    i, j, arr = load(name)
    arr = [e for e in arr if not str(e.get(key, '')).startswith('sh-') and not (name == 'GLOSSARY' and ('ScratchHead' in e['term'] or e['term'] in [g['term'] for g in glosario]))]
    arr += add
    s = s[:i] + 'const ' + name + ' = ' + json.dumps(arr, ensure_ascii=False, separators=(',', ':')) + ';' + s[j:]
put('ALL', fichas, 'id'); put('RECIPES', recetas, 'id'); put('GLOSSARY', glosario, 'term')
# icono propio para la categoría
if "[/scratchhead/i" not in s:
    s = s.replace("const CATICON = [", "const CATICON = [[/scratchhead/i,'💿'],", 1)
open(P, 'w', encoding='utf-8').write(s)
print(len(fichas), 'fichas,', len(recetas), 'recetas,', len(glosario), 'términos')
