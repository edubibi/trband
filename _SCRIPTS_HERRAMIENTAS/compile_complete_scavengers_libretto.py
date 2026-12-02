# -*- coding: utf-8 -*-
import sys
import json
import re
import os

sys.stdout.reconfigure(encoding='utf-8')

# Phonetic Normalization Dictionary
def clean_phonetics(text):
    rep = [
        (r'\bdes-pa-zio\b', 'despacio'),
        (r'\bdespathio\b', 'despacio'),
        (r'\bTHIUDAD\b', 'CIUDAD'),
        (r'\bthiudad\b', 'ciudad'),
        (r'\bcorathones\b', 'corazones'),
        (r'\bcorathón\b', 'corazón'),
        (r'\bcorathn\b', 'corazón'),
        (r'\bcruthando\b', 'cruzando'),
        (r'\bcruthas\b', 'cruzas'),
        (r'\bluth\b', 'luz'),
        (r'\bventhe\b', 'vence'),
        (r'\bnathiendo\b', 'naciendo'),
        (r'\bVETH\b', 'VEZ'),
        (r'\bveth\b', 'vez'),
        (r'\bempethó\b', 'empezó'),
        (r'\bempeth\b', 'empezó'),
        (r'\baz-zia\b', 'hacia'),
        (r'\bhathia\b', 'hacia'),
        (r'\bprethio\b', 'precio'),
        (r'\bnegothio\b', 'negocio'),
        (r'\brathón\b', 'razón'),
        (r'\brathn\b', 'razón'),
        (r'\bHathe\b', 'Hace'),
        (r'\bhathe\b', 'hace'),
        (r'\bdieth\b', 'diez'),
        (r'\btherraron\b', 'cerraron'),
        (r'\bthierren\b', 'cierren'),
        (r'\bvoth\b', 'voz'),
        (r'\bcrethió\b', 'creció'),
        (r'\bcanthión\b', 'canción'),
        (r'\bcanthin\b', 'canción'),
        (r'\bflorethió\b', 'floreció'),
        (r'\bsilenthio\b', 'silencio'),
        (r'\bestathión\b', 'estación'),
        (r'\bthemento\b', 'cemento'),
        (r'\bdesahuthios\b', 'desahucios'),
        (r'\bdemolithión\b', 'demolición'),
        (r'\btraithiona\b', 'traiciona'),
        (r'\bThe Frothen\b', 'The Frozen'),
        (r'\bFrothen\b', 'Frozen'),
        (r'\bZentavo\b', 'centavo'),
        (r'\bjuezes\b', 'jueces'),
        (r'\bantifath\b', 'antifaz'),
        (r'\bdescaltha\b', 'descalza'),
        (r'\bvazías\b', 'vacías'),
        (r'\bempiezze\b', 'empiece'),
        (r'\bzzero\b', 'cero'),
        (r'\bpithca\b', 'pizca'),
        (r'\bcruzzados\b', 'cruzados'),
        (r'\bcruzzado\b', 'cruzado'),
        (r'\bcruzzadas\b', 'cruzadas'),
        (r'\bcruzzada\b', 'cruzada'),
        (r'\bcruzzan\b', 'cruzan'),
        (r'\bcruzza\b', 'cruza'),
        (r'\biegan\b', 'llegan'),
        (r'\biega\b', 'llega'),
        (r'\beszzenarios\b', 'escenarios'),
        (r'\beszzenario\b', 'escenario'),
        (r'\benzzender\b', 'encender'),
        (r'\bia\b', 'ya'),
        (r'\bluzz\b', 'luz'),
        (r'\bvozz\b', 'voz')
    ]
    for p, r in rep:
        text = re.sub(p, r, text, flags=re.IGNORECASE)
    return text

# Theatrical Contexts & Story for each of the 18 scenes
SCENE_STORIES = {
    1: """> *Hace diez años. Una sala de audición académica, fría, severa y con olor a madera encerada. Tres tecnócratas de traje gris observan con absoluta indiferencia tras una mesa larga. Un jovencísimo Hugo de 15 años termina de dejarse la garganta al piano con una pasión desbordante. El presidente del tribunal da un golpe seco en la mesa y le deniega la entrada en seco sin mirarle a la cara. Hugo es expulsado a la calle vacía bajo una lluvia torrencial. Empapado, temblando de rabia y con los puños apretados, estalla en un himno operístico a lo Queen que define su vida: si el sistema no quiere escucharle, la ciudad entera tendrá que oírle gritar.*""",

    2: """> *Diez años después. Presente. Un viejo almacén portuario abandonado (el Tinglado 4), iluminado con focos reciclados, bidones de fuego y grafitis de neón. Es el cuartel general de la Dissonance Crew: músicos callejeros, acróbatas y bailarines que resisten al margen de la ley. La banda ensaya a toda máquina: bajo con slap demoledor, batería funk-rock a 145 BPM y armónica de blues desgarrada. Hugo dirige con energía febril, pero es Laura quien irrumpe en escena con un carisma arrollador, tomando el micrófono con un derroche de soul salvaje y recordando a todos por qué la calle jamás se pondrá de rodillas.*""",

    3: """> *Planta 60 de la Torre de Cristal, el corazón financiero de Wall Street. Una atmósfera gélida de mármol negro y pantallas gigantes donde las cotizaciones bursátiles parpadean frenéticamente en verde y rojo. Donald, el heredero de la corporación —un niñato rubio, insolente y caprichoso con collares dorados gruesos y un extravagante abrigo de pieles blanco—, se mueve con descarada chulería mientras escupe sus órdenes en un rap implacable de barítono. Quiere el muelle limpio de artistas y vagabundos para levantar su exclusivo puerto de yates. Sus ejecutivos serviles (Los Frozen), vestidos con trajes oscuros idénticos y aburridos, corean sus dogmas con precisión mecánica. Megan, su protegida, entra en el despacho e intenta frenar la barbarie apelando a la humanidad, pero Donald la ridiculiza con desprecio y le exige que firme la orden de desahucio.*""",

    4: """> *Donald y su séquito abandonan el despacho. Megan se queda completamente sola frente a la inmensa cristalera de la planta 60. Abajo, en la distancia, la ciudad parece una maqueta diminuta y el puerto humea en la penumbra. En este soliloquio íntimo y vulnerable de pop-rock melódico, Megan confiesa su asfixia: lo tiene todo en el plano material, pero siente que su vida es una jaula de oro estéril. Siente una soledad desgarradora y un anhelo incontenible de bajar al barro y descubrir la vida real.*""",

    5: """> *De vuelta en el almacén del muelle. La Dissonance Crew se entera de que Donald y la élite celebran esa misma noche la gran gala anual benéfica en el Grand Hotel. Lejos de amilanarse, deciden pasar a la ofensiva: asaltan una furgoneta de catering, se enfundan esmóquines rotos, pajaritas torcidas y vestidos de desván, y ocultan sus instrumentos y cables bajo las bandejas de plata para infiltrarse por la cocina. La escena es puro rock and roll de estadio con dinamismo cinematográfico y descaro juvenil.*""",

    6: """> *El Gran Salón Dorado del Grand Hotel. Una orquesta de cámara aburre a los invitados con un vals estirado mientras los camareros sirven champán. De repente, Laura y la Crew toman por asalto el escenario. Laura manda callar a la orquesta y arranca un funk-rock salvaje a 145 BPM. Desafiando la etiqueta, baja de la tarima y canta cara a cara ante los magnates atónitos... hasta que tropieza con la mirada de Megan. Megan se pone de pie: en lugar de asustarse, le sostiene la mirada y responde cantando con voz cristalina. En mitad del caos y las copas rotas, surge un flechazo instantáneo, eléctrico e incontrolable entre dos mujeres de mundos opuestos. Escapan juntas por la escalera de incendios ante la furia de Donald.*""",

    7: """> *Madrugada en el espigón del muelle tras la huida de la gala. La adrenalina se disipa y la noche se vuelve fría y solemne frente a la marea negra. Hugo y Laura contemplan el horizonte industrial sabiendo que la respuesta de Donald será brutal. En un tema progresivo, cálido y envolvente (estilo Yacht Rock que va creciendo hacia un apoteosis soul-rock colectivo), sellan su pacto de hermandad: han sangrado juntos durante una década y, pase lo que pase cuando caiga el telón, nunca se soltarán la mano.*""",

    8: """> *Al amanecer siguiente. La planta 60 y el muelle. Donald, enfurecido y humillado porque el escándalo de la gala ya está en la portada de todos los telediarios, pierde los estribos. Cancela todos los plazos legales y declara la guerra total al muelle: ordena cortar el suministro eléctrico, enviar a la seguridad privada y arrasar con excavadoras. Donald rapea con métrica asesina y agresiva mientras sus guardias armados preparan el asedio al almacén.*""",

    9: """> *Noche cerrada y densa niebla en los muelles. Megan ha burlado a los guardaespaldas de la torre, se ha quitado los tacones y camina por primera vez descalza entre contenedores oxidados y charcos de barro. Laura la encuentra temblando en la oscuridad, bajo las siluetas de las viejas grúas portuarias apagadas. En una atmósfera de blues lento y desgarrador iluminada por un farol mortecino, ambas mujeres se despojan de sus máscaras: confiesan sus miedos, sus heridas y la atracción imparable que las une, fundiéndose en un abrazo ardiente que culmina en un solo de guitarra apoteósico.*""",

    10: """> *El interior del almacén. Hugo sorprende a Laura despidiéndose de Megan en las sombras. La desconfianza acumulada estalla de golpe. Para Hugo, traumatizado por la traición y la expulsión de su adolescencia, Megan es una espía de la élite enviada para destruirlos. Laura le planta cara con furia: el rencor y la obsesión del pasado lo han dejado sordo ante la verdad. Es un duelo vocal a vida o muerte entre los dos líderes de la banda a ritmo de rock tenso y cortante. Hugo lanza un ultimátum desesperado: si Megan entra en el muelle, él se marcha.*""",

    11: """> *Madrugada. Un estruendo brutal sacude el muelle: excavadoras y camiones blindados de Donald derriban el portón de hierro del almacén. Los guardias y matones irrumpen con bates y cadenas destrozando altavoces, focos y escenarios. La Dissonance Crew no se rinde: plantan cara cuerpo a cuerpo usando baquetas de nogal, cables y soportes de micrófono en una coreografía salvaje de supervivencia. Donald dirige el ataque por megáfono con rap furioso y ordena la orden final: quemar el viejo piano de pared de Hugo.*""",

    12: """> *Las primeras luces del alba iluminan las ruinas humeantes del Tinglado 4. El viejo piano de pared de Hugo yace destrozado en astillas negras entre el lodo. Pero Hugo no se derrumba en el llanto: le hierve la sangre en un cabreo monumental y desafiante. Laura aparece entre los escombros para atizarle el fuego interior. Juntos, con las manos manchadas de hollín y una chulería arrolladora, se levantan al compás de un blues-rock demoledor en tono mayor: no van a llorar sobre las cenizas; van a llevar la batalla a las puertas de la Torre de Cristal.*""",

    13: """> *Megan regresa corriendo descalza al muelle tras romper definitivamente todos los lazos con su familia, la corporación y Donald. Hugo y Laura la reciben entre los escombros. Ya no hay dudas ni reproches: los tres solistas y toda la compañía unen sus fuerzas en el gran clímax del Acto II. Firman un pacto inquebrantable frente a la metrópoli: convocarán a toda la juventud de los arrabales y a la clase trabajadora para marchar a mediodía hacia la Torre de Cristal. No hay vuelta atrás.*""",

    14: """> *Mediodía en el distrito financiero. Ruptura de estilo radical: la obra transiciona a un jazz-rock sofisticado, descarado y vibrante (con pulso syncopado a 122 BPM, bajo slap y teclados Rhodes). Miles de jóvenes, músicos, obreros y estudiantes descienden desde todos los barrios y rodean pacíficamente el rascacielos corporativo portando baquetas, latas, megáfonos y tambores. En la calle se monta una inmensa fiesta coreográfica mientras Laura, Hugo y Megan lideran la marcha de los invisibles.*""",

    15: """> *Megan burla el control de seguridad y sube en el ascensor panorámico a la planta 60, emitiendo en directo para toda la metrópoli y para las pantallas gigantes de la avenida. Entra al despacho de Donald, quien observa aterrorizado por la ventana el cerco humano en la calle. Donald intenta amenazarla, chantajearla y silenciar la señal en un rap histriónico y desesperado. Pero Megan, con voz pura y soberbia de soprano teatral, destapa en directo los libros contables, los fraudes y los desahucios de la corporación. El algoritmo ha colapsado.*""",

    16: """> *Las pantallas de cotización de la planta 60 se tiñen de rojo sangre con un pitido ensordecedor. El imperio financiero se desmorona en segundos. Los consejeros delegados e inversores recogen sus maletines en silencio, bajan la cabeza y huyen hacia los ascensores abandonando a Donald. El magnate se queda completamente solo en su inmenso salón acristalado mientras el silencio le devora la piel. En un rap oscuro, descarnado y derrotado, Donald comprende que su dinero no puede comprar la lealtad ni callar a una ciudad que ha decidido cantar.*""",

    17: """> *Megan desciende por la gran escalinata exterior de la Torre de Cristal. En mitad de la multitud que vitorea, Laura la espera con los brazos abiertos. Ambas se funden en un abrazo íntimo y radiante. Rodeadas por miles de personas, cantan su himno definitivo de amor libre y redención a ritmo de Rhythm & Blues gospel luminoso (106 BPM) con órgano Hammond y palmas: el barro de la calle y la luz recuperada han vencido a la frialdad del cemento.*""",

    18: """> *La plaza entera frente a la torre es un mar de cabezas y linternas encendidas. Hugo toma el micrófono central con su desgarrada y cálida voz soul-rock (al estilo Michael McDonald). De pronto, Donald baja a la calle, despojado de traje, corbata y soberbia: no viene a pelear, sino a entregar sus disculpas en un rap sereno, maduro y reconciliador. Toda la compañía (Hugo, Laura, Megan, Donald y la masa coral) se funde en un apoteósico himno soul-rock triunfal. El grito solitario del preludio de hace diez años («¿Es que no me oís?») se transforma en el rugido coral de una ciudad libre: «¡¿ES QUE NO NOS OÍS?!... ¡YA NOS HABÉIS OÍDO!». Caída final de telón.*"""
}

SCENE_META = [
    {
        'num': 1, 'act': 1, 'title': 'PRELUDIO: LA AUDICIÓN DE HUGO (15 AÑOS)',
        'duration': '01:18 (Música pura) / 02:40 (Con escena teatral)',
        'characters': 'Hugo (15 años) y el Tribunal Académico.'
    },
    {
        'num': 2, 'act': 1, 'title': 'NADIE COMPRA NUESTRA PIEL',
        'duration': '04:24',
        'characters': 'Hugo, Laura y Dissonance Crew.'
    },
    {
        'num': 3, 'act': 1, 'title': 'TENEMOS LA PASTA (EL CÓDIGO DE LOS FROZEN)',
        'duration': '03:28',
        'characters': 'Donald, Megan y Coro de Los Frozen (Ejecutivos).'
    },
    {
        'num': 4, 'act': 1, 'title': 'EN MI JAULA DE CRISTAL',
        'duration': '04:08',
        'characters': 'Megan (Solo melódico).'
    },
    {
        'num': 5, 'act': 1, 'title': 'INVITADOS SIN INVITACIÓN (EL ASALTO A LA GALA)',
        'duration': '04:30',
        'characters': 'Hugo, Laura y Dissonance Crew.'
    },
    {
        'num': 6, 'act': 1, 'title': 'FUEGO EN EL SALÓN DE CRISTAL (EL FLECHAZO)',
        'duration': '03:39',
        'characters': 'Laura y Megan (Dúo).'
    },
    {
        'num': 7, 'act': 1, 'title': 'QUIÉN SE QUEDA JUNTO A TI (GRAN CIERRE ACTO I)',
        'duration': '06:22',
        'characters': 'Hugo, Laura y Dissonance Crew.'
    },
    {
        'num': 8, 'act': 2, 'title': 'DONALD ES LA LEY (CACERÍA EN EL PUERTO)',
        'duration': '05:14',
        'characters': 'Donald, Coro de Ejecutivos y Guardias de Seguridad.'
    },
    {
        'num': 9, 'act': 2, 'title': 'BAJO LAS GRÚAS APAGADAS',
        'duration': '05:23',
        'characters': 'Laura y Megan (Dúo lírico y blues-rock).'
    },
    {
        'num': 10, 'act': 2, 'title': '¿DE QUÉ LADO ESTÁS? (LA FRACTURA HUGO VS. LAURA)',
        'duration': '04:07',
        'characters': 'Hugo y Laura (Duelo vocal).'
    },
    {
        'num': 11, 'act': 2, 'title': 'LA NOCHE DEL FUEGO (EL ASALTO AL ALMACÉN)',
        'duration': '04:17',
        'characters': 'Hugo, Laura, Donald, Guardias y Dissonance Crew.'
    },
    {
        'num': 12, 'act': 2, 'title': 'CENIZAS EN LA MAREA (EL CABREO DE HUGO & LAURA)',
        'duration': '04:12',
        'characters': 'Hugo y Laura.'
    },
    {
        'num': 13, 'act': 2, 'title': 'NO HAY VUELTA ATRÁS (EL GRAN CLÍMAX DEL ACTO II)',
        'duration': '04:33',
        'characters': 'Megan, Laura, Hugo y Toda la Compañía.'
    },
    {
        'num': 14, 'act': 3, 'title': 'LA MARCHA DE LOS INVISIBLES (EL CERCO A LA TORRE)',
        'duration': '05:22',
        'characters': 'Laura, Hugo, Megan y Coro / Juventud de la Ciudad.'
    },
    {
        'num': 15, 'act': 3, 'title': 'LA GRIETA EN EL ALGORITMO (MEGAN VS. DONALD)',
        'duration': '04:34',
        'characters': 'Megan y Donald (Enfrentamiento en la cumbre).'
    },
    {
        'num': 16, 'act': 3, 'title': 'LA CAÍDA DEL TIBURÓN (EL DESMORONAMIENTO)',
        'duration': '03:17',
        'characters': 'Donald (Soliloquio rap barítono).'
    },
    {
        'num': 17, 'act': 3, 'title': 'FUEGO Y SAL (EL ABRAZO EN LA ESCALINATA)',
        'duration': '03:28',
        'characters': 'Megan y Laura (Dúo gospel / rhythm & blues).'
    },
    {
        'num': 18, 'act': 3, 'title': 'EPÍLOGO FINAL: ¿ES QUE NO NOS OÍS?',
        'duration': '05:02',
        'characters': 'Hugo, Laura, Megan, Donald, Dissonance Crew y Toda la Ciudad.'
    }
]

def parse_tag_clean(tag, num):
    t = tag.strip()
    tu = t.upper()
    
    # 1. Audio and Stage Effects
    if 'SOUND FX' in tu or 'CRASH FX' in tu or 'CRASH SOUND FX' in tu:
        if 'PORTÓN' in tu or 'PORTON' in tu:
            return ('FX', '*(Impacto metálico brutal: un portón reventado cae al suelo)*')
        if 'FUEGO ARDIENDO' in tu or 'MADERA QUEBRÁNDOSE' in tu:
            return ('FX', '*(Crujido de madera quebrándose y fuego ardiendo)*')
        if 'PITIDO' in tu or 'PANTALLAS ROJAS' in tu:
            return ('FX', '*(Pitido grave y constante de caída en las pantallas rojas de cotización)*')
        if 'SIRENAS LEJANAS' in tu:
            return ('FX', '*(Sirenas lejanas, chirrido de frenos pesados y rugido de motores diésel)*')
        return ('FX', f'*({clean_phonetics(t)})*')
        
    if 'HARMONICA' in tu or 'ARMÓNICA' in tu or 'ARMONICA' in tu:
        return ('FX', '*(Solo de armónica de blues y guitarra eléctrica)*')
    if 'ELEVATOR CHIME' in tu:
        return ('FX', '*(Sonido de timbre de ascensor y puertas automáticas abriéndose)*')
    if 'FADES OUT' in tu or 'FADE OUT' in tu:
        return ('FX', '*(Solo de guitarra eléctrica desvaneciéndose)*')
    if 'MELODIC ELECTRIC GUITAR' in tu or 'BLUESY BENDS' in tu:
        return ('FX', '*(Solo de guitarra eléctrica melódica)*')
    if 'GUITAR SOLO' in tu or ('ELECTRIC GUITAR' in tu and 'SOLO' in tu):
        if num == 7:
            return ('FX', '*(Solo de guitarra eléctrica melódica)*')
        return ('FX', '*(Solo de guitarra eléctrica)*')
    if 'ORGAN SOLO' in tu or ('HAMMOND B3' in tu and 'SOLO' in tu):
        return ('FX', '*(Solo de órgano Hammond B3)*')
    if 'INTRO' in tu and 'EWI' in tu:
        return ('FX', '*(Intro: melodía de EWI, piano Rhodes, bajo slap y violín eléctrico)*')
    if 'BRIDGE' in tu and 'RHODES' in tu:
        return ('FX', '*(Puente: piano Rhodes y violín eléctrico)*')
    if 'VIOLIN' in tu and 'SOLO' in tu:
        return ('FX', '*(Solo de violín eléctrico)*')
        
    # Ignore purely technical music brackets
    if re.search(r'\b(CHANGE \+|140 BPM|128 BPM|126 BPM|122 BPM|106 BPM|105 BPM|145 BPM|CHORDS:|DRUM FILL|BEAT DROP|ABRUPT STOP|END\b|BREAK INSTRUMENTAL|BREAK PARA CAMBIO|TENSE SLOWDOWN|NATURAL LONG REVERB|FINAL MASSIVE ROCK CHORD)\b', tu):
        return (None, None)
        
    # Strip negative exclusions: "NO FEMALE VOCAL", "NO MALE VOCAL", "NO OPERA", "NO CHOIR"
    tu_clean = re.sub(r'\bNO\s+[A-Z\s]+', '', tu)
    
    # Check characters with word boundary
    has_donald = bool(re.search(r'\bDONALD\b', tu_clean)) and not ('MCDONALD' in tu_clean)
    has_hugo = bool(re.search(r'\bHUGO\b', tu_clean)) or ('MCDONALD' in tu_clean) or (bool(re.search(r'\bMALE\b', tu_clean)) and num != 15 and num != 3)
    has_laura = bool(re.search(r'\bLAURA\b', tu_clean)) or ('FEMALE SINGER 1' in tu and num == 9) or ('FEMALE VOCAL 1' in tu and num == 14) or ('FEMALE SINGER 2' in tu and num == 13) or ('FEMALE LEAD' in tu and num == 12) or (bool(re.search(r'\bFEMALE\b', tu_clean)) and num in [2, 5, 10, 11])
    has_megan = bool(re.search(r'\bMEGAN\b', tu_clean)) or ('FEMALE SINGER 2' in tu and num == 9) or ('FEMALE VOCAL 2' in tu and num == 14) or ('FEMALE SINGER 1' in tu and num == 13) or (bool(re.search(r'\bFEMALE\b', tu_clean)) and num in [3, 4, 15])
    has_tribunal = bool(re.search(r'\bTRIBUNAL\b', tu_clean)) or ('COLD VOICE' in tu_clean and num == 1)
    has_frozen = bool(re.search(r'\bFROZEN\b', tu_clean)) or bool(re.search(r'\bEJECUTIVOS\b', tu_clean))
    has_crew = bool(re.search(r'\bCREW\b', tu_clean))
    has_coro = bool(re.search(r'\bCORO\b', tu_clean)) or bool(re.search(r'\bCHOIR\b', tu_clean)) or bool(re.search(r'\bBACKING\b', tu_clean))
    has_todos = bool(re.search(r'\b(TODOS|ALL|ALL THREE|AMBOS|AMBAS|DUET|ENSEMBLE|FULL ENSEMBLE|FULL BAND)\b', tu_clean))
    
    # Scene 1
    if num == 1:
        if has_tribunal: return ('SPEAKER', '**TRIBUNAL:**')
        if 'SCENE CHANGE' in tu or 'RAIN' in tu: return ('FX', '*(Bajo la lluvia torrencial en la calle, piano melancólico y chelo)*')
        if 'AUDITION ROOM' in tu or 'PIANO CLIMAX' in tu: return ('SPEAKER', '**HUGO (Al piano en la audición):**')
        if has_hugo: return ('SPEAKER', '**HUGO:**')
        
    # Scene 3
    if num == 3:
        if has_frozen or (has_coro and not has_megan and not has_donald): return ('SPEAKER', '**CORO DE EJECUTIVOS:**')
        if has_donald: return ('SPEAKER', '**DONALD:**')
        if has_megan: return ('SPEAKER', '**MEGAN:**')
        
    # Scene 4
    if num == 4:
        return ('SPEAKER', '**MEGAN:**')
        
    # Scene 5
    if num == 5:
        if 'CHORUS' in tu or has_todos: return ('SPEAKER', '**TODOS:**')
        if has_hugo and has_laura: return ('SPEAKER', '**HUGO Y LAURA:**')
        if has_hugo: return ('SPEAKER', '**HUGO:**')
        if has_laura: return ('SPEAKER', '**LAURA:**')
        
    # Scene 6
    if num == 6:
        if 'CHORUS 2' in tu or has_todos or (has_laura and has_megan): return ('SPEAKER', '**LAURA Y MEGAN:**')
        if has_laura: return ('SPEAKER', '**LAURA:**')
        if has_megan: return ('SPEAKER', '**MEGAN:**')
        
    # Scene 7
    if num == 7:
        if 'VERSE 1' in tu or 'VERSE 2' in tu or 'VERSE 3' in tu or 'SMOOTH' in tu: return ('SPEAKER', '**HUGO:**')
        if 'PRE' in tu or 'RHODES' in tu: return ('SPEAKER', '**LAURA:**')
        if 'BRIDGE' in tu: return ('SPEAKER', '**HUGO Y LAURA:**')
        if 'OUTRO' in tu: return ('SPEAKER', '**HUGO:**')
        if 'CHORUS' in tu or has_todos: return ('SPEAKER', '**TODOS:**')
        
    # Scene 8
    if num == 8:
        if has_donald: return ('SPEAKER', '**DONALD:**')
        if has_coro or 'HOOK' in tu: return ('SPEAKER', '**CORO:**')
        if has_todos or 'CHORUS' in tu: return ('SPEAKER', '**TODOS:**')
        
    # Scene 9
    if num == 9:
        if 'FEMALE SINGER 1' in tu or ('LAURA' in tu_clean and not has_megan): return ('SPEAKER', '**LAURA:**')
        if 'FEMALE SINGER 2' in tu or ('MEGAN' in tu_clean and not has_laura): return ('SPEAKER', '**MEGAN:**')
        if has_todos or (has_laura and has_megan) or 'CHORUS' in tu: return ('SPEAKER', '**LAURA Y MEGAN:**')
        
    # Scene 10
    if num == 10:
        if 'CHORUS' in tu or 'DUEL' in tu or has_todos or (has_hugo and has_laura): return ('SPEAKER', '**HUGO Y LAURA:**')
        if has_hugo: return ('SPEAKER', '**HUGO:**')
        if has_laura: return ('SPEAKER', '**LAURA:**')
        
    # Scene 11
    if num == 11:
        if has_donald: return ('SPEAKER', '**DONALD:**')
        if has_crew or (has_coro and not has_hugo and not has_laura): return ('SPEAKER', '**CORO:**')
        if 'CHORUS' in tu or has_todos: return ('SPEAKER', '**TODOS:**')
        if has_hugo and has_laura: return ('SPEAKER', '**HUGO Y LAURA:**')
        if has_hugo: return ('SPEAKER', '**HUGO:**')
        if has_laura: return ('SPEAKER', '**LAURA:**')
        
    # Scene 12
    if num == 12:
        if 'CHORUS' in tu or has_todos or (has_hugo and has_laura): return ('SPEAKER', '**HUGO Y LAURA:**')
        if has_hugo: return ('SPEAKER', '**HUGO:**')
        if has_laura: return ('SPEAKER', '**LAURA:**')
        
    # Scene 13
    if num == 13:
        if 'FEMALE SINGER 1' in tu: return ('SPEAKER', '**MEGAN:**')
        if 'FEMALE SINGER 2' in tu: return ('SPEAKER', '**LAURA:**')
        if 'MALE SINGER' in tu or has_hugo: return ('SPEAKER', '**HUGO:**')
        if 'ALL THREE' in tu or 'CHORUS' in tu or has_todos: return ('SPEAKER', '**TODOS:**')
        
    # Scene 14
    if num == 14:
        if 'CHORUS' in tu or has_todos: return ('SPEAKER', '**TODOS:**')
        if has_laura and has_megan: return ('SPEAKER', '**LAURA Y MEGAN:**')
        if has_laura: return ('SPEAKER', '**LAURA:**')
        if has_hugo: return ('SPEAKER', '**HUGO:**')
        if has_megan: return ('SPEAKER', '**MEGAN:**')
        
    # Scene 15
    if num == 15:
        if has_donald or ('MALE' in tu_clean and not ('FEMALE' in tu_clean)): return ('SPEAKER', '**DONALD:**')
        if has_megan or ('FEMALE' in tu_clean): return ('SPEAKER', '**MEGAN:**')
        
    # Scene 16
    if num == 16:
        return ('SPEAKER', '**DONALD:**')
        
    # Scene 17
    if num == 17:
        if 'CHORUS' in tu or has_todos or (has_laura and has_megan): return ('SPEAKER', '**LAURA Y MEGAN:**')
        if has_megan: return ('SPEAKER', '**MEGAN:**')
        if has_laura: return ('SPEAKER', '**LAURA:**')
        
    # Scene 18
    if num == 18:
        if has_donald: return ('SPEAKER', '**DONALD:**')
        if has_hugo and has_laura and has_megan: return ('SPEAKER', '**HUGO, LAURA Y MEGAN:**')
        if has_laura and has_megan and not has_hugo: return ('SPEAKER', '**LAURA Y MEGAN:**')
        if 'CHORUS' in tu or has_todos: return ('SPEAKER', '**TODOS:**')
        if has_hugo: return ('SPEAKER', '**HUGO:**')
        if has_megan: return ('SPEAKER', '**MEGAN:**')
        if has_laura: return ('SPEAKER', '**LAURA:**')
        
    # General fallbacks
    if has_donald: return ('SPEAKER', '**DONALD:**')
    if has_laura and has_megan: return ('SPEAKER', '**LAURA Y MEGAN:**')
    if has_hugo and has_laura: return ('SPEAKER', '**HUGO Y LAURA:**')
    if has_todos: return ('SPEAKER', '**TODOS:**')
    if has_hugo: return ('SPEAKER', '**HUGO:**')
    if has_laura: return ('SPEAKER', '**LAURA:**')
    if has_megan: return ('SPEAKER', '**MEGAN:**')
    if has_coro: return ('SPEAKER', '**CORO:**')
    
    return (None, None)

def clean_lyrics_for_stage(num, raw_script):
    raw_script = raw_script.replace('\u2011', '-')
    lines = raw_script.split('\n')
    out = []
    current_speaker = ""
    
    for line in lines:
        l = line.strip()
        if not l:
            if out and out[-1] != "":
                out.append("")
            continue
            
        # Strip inline/trailing chord brackets: [C], [Am], [G], [Eb9], [Am7b5], [Cmaj7], etc.
        l = re.sub(r'\[[A-G][#b]?(?:m|maj7|min7|m7|m7b5|7|9|add9|sus4|sus2|dim)?\]', '', l).strip()
        l = re.sub(r'  +', ' ', l)
        # Strip orphan opening chord: C] or G]
        l = re.sub(r'^[A-G][#b]?(?:m|maj7|min7|m7|m7b5|7|9)?\]\s*', '', l).strip()
        # Normalize nested brackets: [Chorus:[Chorus 2: -> [Chorus 2:
        l = re.sub(r'^\[Chorus:\s*\[', '[', l)
        
        # Handle [vocal ad-libs]
        if re.search(r'^\[vocal ad-libs\]', l, re.IGNORECASE):
            rest = re.sub(r'^\[vocal ad-libs\]\s*', '', l, flags=re.IGNORECASE).strip()
            if rest:
                out.append(clean_phonetics(rest))
            continue
            
        # Ignore standalone prompt code / BPM markers
        if re.search(r'^\[(change \+|140 BPM|128 BPM|126 BPM|122 BPM|106 BPM|105 BPM|145 BPM|CHORDS:|DRUM FILL|BEAT DROP|ABRUPT STOP|END\b|BREAK INSTRUMENTAL|BREAK PARA CAMBIO|TENSE SLOWDOWN|NATURAL LONG REVERB|FINAL MASSIVE ROCK CHORD).*?\]$', l, re.IGNORECASE):
            continue
            
        # Bracket only line
        m_full = re.match(r'^\[([^\]]+)\]$', l)
        if m_full:
            tag_type, content = parse_tag_clean(m_full.group(1), num)
            if tag_type == 'FX':
                last_non_empty = next((x for x in reversed(out) if x.strip()), None)
                if last_non_empty != content:
                    out.append(content)
                current_speaker = ""
                if num == 7 and 'Puente: piano Rhodes' in content:
                    out.append("\n**HUGO Y LAURA:**")
                    current_speaker = "**HUGO Y LAURA:**"
                continue
            elif tag_type == 'SPEAKER':
                if current_speaker != content:
                    out.append(f"\n{content}")
                    current_speaker = content
                continue
            else:
                continue
                
        # Inline bracket line: [Tag] rest of text
        m_inline = re.match(r'^\[([^\]]+)\]\s*(.*)$', l)
        if m_inline:
            tag = m_inline.group(1)
            rest = clean_phonetics(m_inline.group(2).strip())
            tag_type, content = parse_tag_clean(tag, num)
            
            if tag_type == 'SPEAKER':
                if rest:
                    out.append(f"{content} {rest}")
                    current_speaker = content
                else:
                    if current_speaker != content:
                        out.append(f"\n{content}")
                        current_speaker = content
                continue
            elif tag_type == 'FX':
                last_non_empty = next((x for x in reversed(out) if x.strip()), None)
                if last_non_empty != content:
                    out.append(content)
                current_speaker = ""
                if rest:
                    out.append(rest)
                continue
            else:
                if rest:
                    out.append(rest)
                continue
                
        # Bold speaker tag: **HUGO:** or **HUGO:** rest
        m_bold_speaker = re.match(r'^\*\*([^*]+):\*\*\s*(.*)$', l)
        if m_bold_speaker:
            spk = m_bold_speaker.group(1).strip()
            rst = m_bold_speaker.group(2).strip()
            formatted = f"**{spk}:**"
            if rst:
                out.append(f"{formatted} {clean_phonetics(rst)}")
                current_speaker = formatted
            else:
                if current_speaker != formatted:
                    out.append(f"\n{formatted}")
                    current_speaker = formatted
            continue

        # Plain speaker tag: HUGO:, LAURA:, MEGAN Y LAURA:, TODOS:, etc.
        m_plain_speaker = re.match(r'^([A-ZÁÉÍÓÚÑ]{2,}(?:\s+[A-ZÁÉÍÓÚÑ]{2,}|\s+[yY&,]\s+[A-ZÁÉÍÓÚÑ]{2,})*):\s*(.*)$', l)
        if m_plain_speaker:
            spk = m_plain_speaker.group(1).strip()
            rst = m_plain_speaker.group(2).strip()
            formatted = f"**{spk}:**"
            if rst:
                out.append(f"{formatted} {clean_phonetics(rst)}")
                current_speaker = formatted
            else:
                if current_speaker != formatted:
                    out.append(f"\n{formatted}")
                    current_speaker = formatted
            continue

        # Plain action / solo in parentheses: (Solo de armónica...)
        m_paren = re.match(r'^\*?\(([^)]+)\)\*?$', l)
        if m_paren:
            content = f"*({m_paren.group(1).strip()})*"
            last_non_empty = next((x for x in reversed(out) if x.strip()), None)
            if last_non_empty != content:
                out.append(content)
            current_speaker = ""
            continue

        # Normal lyrical line
        clean_line = clean_phonetics(l)
        clean_line = re.sub(r'^\((?:Megan|Laura|Hugo|Donald|Voz \d+|Megan y Laura)\)\s*', '', clean_line)
        out.append(clean_line)
        
    text_res = '\n'.join(out)
    text_res = re.sub(r'\n{3,}', '\n\n', text_res)
    
    formatted = []
    for line in text_res.split('\n'):
        ls = line.strip()
        if not ls:
            formatted.append('')
        elif ls.startswith('**') and ls.endswith(':**'):
            formatted.append(ls)
        else:
            formatted.append(f"{ls}  ")
            
    return '\n'.join(formatted).strip()

def build_full_libretto():
    # Load JSON data
    json_path = r'c:\Users\Usuario\.gemini\antigravity-ide\scratch\01_APLICACIONES_Y_WEB\PIZARRA_CREATIVA\scavengers_data.json'
    with open(json_path, encoding='utf-8') as f:
        scenes_data = json.load(f)
        
    doc = []
    
    # Header
    doc.append("# SCAVENGERS — EL MUSICAL")
    doc.append("## Libreto Teatral, Guión Escénico y Canciones del Musical en Formato Ópera Rock (Live on Stage)")
    doc.append("**Autor, Compositor y Productor:** Eduardo Ramírez de Cartagena (TRBAND / SGAE Nº 29.751 / Khem Aura Records)  ")
    doc.append("*Formato de la Obra: Teatro Musical en Formato Ópera Rock en 3 Actos precedidos de Obertura (19 Temas: Obertura + 18 Escenas) | Duración Teatral Completa: ~90-92 Minutos*")
    doc.append("\n---\n")
    
    # Dramatis Personae
    doc.append("## 👥 PERSONAJES PRINCIPALES")
    doc.append("""* **HUGO (Tenor Soul-Rock / Phrasing estilo Michael McDonald):** Líder de la Dissonance Crew. Traumatizado a los 15 años tras ser expulsado con desdén de la academia formal clásica. Su garganta rasgada y cálida lleva diez años buscando que la ciudad escuche la verdad del ser humano. Su lema y herida abierta: *«¿Es que no me oís?»*.
* **LAURA (Contralto Fiera / Voz Soul-Rock Rasgada):** El alma salvaje, protectora e indomable del arrabal. Líder musical y moral de la resistencia del muelle. Valiente y directa. Su lema: *«Nadie compra nuestra piel»*.
* **MEGAN (Soprano Melódica Pura y Cristalina / Fraseo Teatral):** Criada en la cúspide financiera como heredera de la corporación. A pesar de tener su futuro resuelto, siente una asfixia moral insoportable en su jaula de oro. Se enamora de Laura al verla cantar en la gala, rompe con su clase social y baja descalza al barro para derribar el sistema desde dentro.
* **DONALD (Barítono / Rap Oscuro, Preciso e Implacable):** El heredero caprichoso de la corporación. Un niñato rubio, insolente y ostentoso, que viste collares dorados gruesos y un extravagante abrigo de pieles blanco. Cínico, agresivo y calculador, trata la ciudad como su patio de recreo y escupe órdenes y rimas con la soberbia de quien se cree intocable. En el epílogo final, humillado y arruinado, experimenta una redención sincera y serena despojándose de su poder.
* **DISSONANCE CREW (El Coro Callejero):** Músicos, acróbatas, poetas y bailarines del puerto. Representan la dignidad, el arte vivo y la resistencia cultural de la juventud.
* **THE FROZEN (Los Ejecutivos):** El séquito de corbatas grises, consejeros e inversores de Donald. Frialdad algorítmica, codicia y servilismo corporativo.""")
    doc.append("\n---\n")
    
    # Table of Scenes
    doc.append("## 📋 ÍNDICE GENERAL DE ESCENAS Y TEMAS")
    doc.append("""| Escena | Acto | Título del Tema | Duración | Personajes Principales |
| :---: | :---: | :--- | :---: | :--- |
| **0** | Prólogo | Obertura — El Presagio («¿Es que no me oís?») | **01:15** | Instrumental / Foley Escénico |
| **1** | I | Preludio: La audición de Hugo (15 años) | **01:18** | Hugo (15 años) y Tribunal Académico |
| **2** | I | Nadie compra nuestra piel | **04:24** | Hugo, Laura y Dissonance Crew |
| **3** | I | Tenemos la pasta (El código de Los Frozen) | **03:28** | Donald, Megan y Coro de Los Frozen |
| **4** | I | En mi jaula de cristal | **04:08** | Megan |
| **5** | I | Invitados sin invitación (El asalto a la gala) | **04:30** | Hugo, Laura y Dissonance Crew |
| **6** | I | Fuego en el salón de cristal (El flechazo) | **03:39** | Laura y Megan |
| **7** | I | Quién se queda junto a ti (Gran cierre Acto I) | **06:22** | Hugo, Laura y Dissonance Crew |
| **8** | II | Donald es la ley (Cacería en el puerto) | **05:14** | Donald y Coro de Ejecutivos / Guardias |
| **9** | II | Bajo las grúas apagadas | **05:23** | Laura y Megan |
| **10** | II | ¿De qué lado estás? (La fractura Hugo vs. Laura) | **04:07** | Hugo y Laura |
| **11** | II | La noche del fuego (El asalto al almacén) | **04:17** | Hugo, Laura, Donald y Dissonance Crew |
| **12** | II | Cenizas en la marea (El cabreo de Hugo & Laura) | **04:12** | Hugo y Laura |
| **13** | II | No hay vuelta atrás (El gran clímax del Acto II) | **04:33** | Megan, Laura, Hugo y Toda la Compañía |
| **14** | III | La marcha de los invisibles (El cerco a la torre) | **05:22** | Laura, Hugo, Megan y Coro de la Ciudad |
| **15** | III | La grieta en el algoritmo (Megan vs. Donald) | **04:34** | Megan y Donald |
| **16** | III | La caída del tiburón (El desmoronamiento) | **03:17** | Donald |
| **17** | III | Fuego y sal (El abrazo en la escalinata) | **03:28** | Megan y Laura |
| **18** | III | Epílogo final: ¿Es que no nos oís? | **05:02** | Hugo, Laura, Megan, Donald y Toda la Ciudad |""")
    doc.append("\n---\n")
    
    # PRÓLOGO: OBERTURA
    doc.append("\n====================================================================")
    doc.append("# PRÓLOGO: LA OBERTURA")
    doc.append("*Duración: 01:15 (Foley Escénico e Instrumental)*")
    doc.append("====================================================================\n")
    doc.append("### 0. Obertura — El Presagio («¿Es que no me oís?»)")
    doc.append("*Duración: 01:15*  ")
    doc.append("*Personajes: Instrumental / Foley Escénico*  \n")
    doc.append("#### 📖 Historia y Contexto Escénico:")
    doc.append("Noche cerrada en los muelles portuarios. La niebla marina cubre el agua mientras resuena la bocina grave de un barco carguero en la distancia y el repiqueteo solitario de las campanas de una boya meciéndose con el oleaje. De pronto, un acorde pedal grave y notas tenidas rompen la calma: un presagio musical oscuro y punzante que anticipa el leitmotiv de todo el musical («¿Es que no me oís?»).\n")
    doc.append("#### 🎙️ Letra del Tema / Estructura Escénica:\n")
    doc.append("""*(OBERTURA INSTRUMENTAL Y FOLEY ESCÉNICO)*

[EFECTOS DE SONIDO]
- Sirena de niebla lejana de carguero mercante.
- Campanas metálicas de boya marina mecida por el oleaje portuario.
- Rumor de agua chocando contra el muelle de adoquines mojados.

[ENTRADA MUSICAL (10")]:
- Pedal de bajo grave sostenido con pulsación oscura (estilo 'Time' / Pink Floyd).
- Notas tenidas de sintetizador analógico y clavinet vintage con wah sutil.
- Guitarra eléctrica de tono grave y saturación valvular crujiente.

[DESARROLLO MELÓDICO (0:25 - 1:15)]:
- Exposición solemne del leitmotiv melódico del musical: la melodía que conecta el sueño roto de Hugo, la furia de Laura y el despertar de Megan.

[LEMA CENTRAL QUE RESUENA EN EL AIRE]:
«¿Es que no me oís?»""")
    doc.append("\n---\n")

    current_act = 0
    act_names = {
        1: ("ACTO I: LA SEMILLA Y EL FLECHAZO", "27:49 (Música pura) / ~33:00 (Duración escénica)"),
        2: ("ACTO II: LA FRACTURA Y EL FUEGO", "27:46 (Música pura) / ~32:00 (Duración escénica)"),
        3: ("ACTO III: LA BATALLA DE LA CIUDAD Y EL DESPERTAR", "21:43 (Música pura) / ~27:30 (Duración escénica)")
    }
    
    for meta in SCENE_META:
        num = meta['num']
        act = meta['act']
        title = meta['title']
        dur = meta['duration']
        chars = meta['characters']
        story = SCENE_STORIES[num]
        
        # Act divider
        if act != current_act:
            current_act = act
            act_title, act_timing = act_names[act]
            doc.append(f"\n====================================================================")
            doc.append(f"# {act_title}")
            doc.append(f"*Duración del Acto: {act_timing}*")
            doc.append(f"====================================================================\n")
            
        doc.append(f"### {num}. {title}")
        doc.append(f"*Duración: {dur}*  ")
        doc.append(f"*Personajes: {chars}*  \n")
        doc.append("#### 📖 Historia y Contexto Escénico:")
        doc.append(story)
        doc.append("\n#### 🎙️ Letra del Tema:\n")
        
        # Clean lyrics
        raw_script = scenes_data[num-1]['script']
        cleaned_lyrics = clean_lyrics_for_stage(num, raw_script)
        doc.append(cleaned_lyrics)
        doc.append("\n---\n")
        
    # Epilogue & Production Note
    doc.append("## 🎬 BALANCE GENERAL Y CRÉDITOS TÉCNICOS")
    doc.append("""* **Duración Musical Total Consolidada:** 77 minutos y 18 segundos (77:18).
* **Duración Teatral Escénica Estimada (con transiciones, silencios dramáticos y pausas escénicas):** 91 a 92 minutos. Cumplimiento matemático del 100% respecto al formato internacional de 90 minutos en 3 actos.
* **Propiedad Intelectual y Registro:** Obra registrada en SGAE (Socio Nº 29.751). Obra dramático-musical original compuesta, escrita y producida por Eduardo Ramírez de Cartagena para The Research Band / TRBAND / Khem Aura Records.
* **Diseño de Producción:** Masterizado en 44.1 kHz / 24 bits. Pistas multipista de directo y stems vocales aislados para sincronización en directo.""")
    doc.append("\n---")
    doc.append("*Fin del Libreto Escénico Completo — SCAVENGERS (90 Minutos).*")
    
    full_text = '\n'.join(doc)
    return full_text

# Write files
master_md = build_full_libretto()

out_libreto_escenico = r'c:\Users\Usuario\.gemini\antigravity-ide\scratch\01_APLICACIONES_Y_WEB\MIS DISCOS\TRBANDMUSIC_ES\LIBRETO_ESCENICO_SCAVENGERS.md'
out_libreto_mano = r'c:\Users\Usuario\.gemini\antigravity-ide\scratch\01_APLICACIONES_Y_WEB\MIS DISCOS\TRBANDMUSIC_ES\LIBRETO_DE_MANO_SCAVENGERS.md'

with open(out_libreto_escenico, 'w', encoding='utf-8') as f:
    f.write(master_md)
print(f"Written: {out_libreto_escenico} ({len(master_md)} characters)")

with open(out_libreto_mano, 'w', encoding='utf-8') as f:
    f.write(master_md)
print(f"Updated: {out_libreto_mano}")

