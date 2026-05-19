default persistent.finales = []

image balcon_video_e = Movie(play="movies/balcon_e.webm", loop=True)
image balcon_video_c = Movie(play="movies/balcon_c.webm", loop=True)
image balcon_video_b = Movie(play="movies/balcon_b.webm", loop=True)
image balcon_video_d = Movie(play="movies/balcon_d.webm", loop=True)
image balcon_video = Movie(play="movies/balcon.webm", loop=True)

# =========================
# sm_manzana 


default no_manzana = False
image carga_a = "gui/carga_a.webp"
image carga_b = "gui/carga_b.webp"
image manzana = "images/sm/manzana.webp"
image manzana_b = "images/sm/manzana_b.webp"
image manzana_c = "images/sm/manzana_c.webp"
image manzana_d = "images/sm/manzana_d.webp"
image manzana_d_video = Movie(play="movies/manzana_d.webm", loop=True)

# =========================
# PERSONAJES (EL CUADRO DE DIÁLOGO Y COLOR DEL TEXTO)

define msg = Character(None,
    window_style="window_msg",
    what_color="#000000")

define povH = Character("[povname]",   
    window_style="window_pov",
    what_color="#ffc3c3ff")

define pov = Character("[povname]",    
    window_style="window_pov",
    what_color="#e7c4c485")


define SM = Character(None,
    window_style="window_SM",
    what_color="#8CC0FF")

define SMsinnombre = Character(None,
    window_style="window_SMsinnombre",
    what_color="#8CC0FF")


define PV = Character(None,
    window_style="window_PV",
    what_color="#704f03")

define PVsinnombre = Character(None,
    window_style="window_PVsinnombre",
    what_color="#704f03")


define GV = Character(None,
    window_style="window_GV",
    what_color="#492504")

define GVsinnombre = Character(None,
    window_style="window_GVsinnombre",
    what_color="#492504")


define bruja = Character(None,
    window_style="window_bruja",
    what_color="#FF75B4")


define corew = Character(None,
    window_style="window_corew",
    what_color="#eaccff")

# =========================
# EFECTOS DE TEMBLORES 

transform temblor:
    linear 0.05 xoffset -10
    linear 0.05 xoffset 10
    linear 0.05 xoffset -8
    linear 0.05 xoffset 8
    linear 0.05 xoffset -5
    linear 0.05 xoffset 5
    linear 0.05 xoffset 0

transform temblor_leve:
    linear 0.05 xoffset -1 yoffset 1
    linear 0.05 xoffset 1 yoffset -1
    repeat

transform fade_in:
    alpha 0.0
    linear 0.5 alpha 1.0


# =========================
# CONFIGURACIÓN DEL NOMBRE DEL JUGADOR

label elegir_nombre:

    $ povname = renpy.input("", length=32)
    $ povname = povname.strip()

    if povname == "": 
        bruja "No lo creo..."
        jump elegir_nombre

    $ nombre_lower = povname.lower()

    if any(p in nombre_lower for p in creador): 
        corew ".{w=0.5}.{w=0.5}.{w=1.0} {nw}"
        corew "¿Nos llamamos de la misma manera o fue a propósito?" 
        menu:
            "A propósito":
                corew "Aún te quedan piezas por encontrar y encajar..."
        corew "Buena suerte"
        jump elegir_nombre

    if any(p in nombre_lower for p in shadow_milk): 
        SM "¿El mío? No tiene gracia si no sé el tuyo dulzura... después de todo, eres tú quien va a llamar mi atención ¿verdad?."
        jump elegir_nombre

    if any(p in nombre_lower for p in vanilla):
        PV "Cariño... si debo usar un nombre... preferiría que fuera el tuyo, suena mucho mejor en mis labios ¿no te gustaría eso?."
        jump elegir_nombre

    if any(p in nombre_lower for p in ginger):
        GV "¡Hey! ese es mi nombre, estoy seguro que tienes un nombre diferente ¿me lo podrías decir? ('v')"
        jump elegir_nombre

    if any(p in nombre_lower for p in grosero):
        msg "JAJASDA QUE TE PASA, NO PUEDES PONER ESO COMO NOMBRE, POR FAVOR"
        msg "Pongase serio ciervo"
        jump elegir_nombre

    return




label start:

    scene carga_a
    pause 0.5
    scene carga_b
    pause 0.5
    scene carga_a
    pause 0.5
    scene carga_b
    pause 0.5
    scene carga_a
    pause 1.0

    scene fondonegro
    with dissolve
    $ aviso = "{size=70}| Advertencia |{/size}\n\n{size=50}Este juego está dirigido para mayores de 16 años. \nContiene lenguaje fuerte, expresiones subidas de tono y \nsituaciones que pueden resultar no apropiadas para el público. \n\nSe recomienda discreción.{/size}"
    show text aviso at truecenter
    with dissolve
    pause
    hide text
    with dissolve

    scene msg
    with fade
    msg "Antes de comenzar, hay algunos detalles importantes sobre cómo se presentará el texto."
    povH "Cuando veas este formato, significa que tu personaje está hablando con alguien."
    pov "La narración y la perspectiva se mostrarán de esta manera."
    pov "(Tus pensamientos aparecerán entre paréntesis) {size=35}...y los susurros también forman parte del juego.{/size}"
    msg "Y sin más que añadir… disfruta de la experiencia. ;>"

    pause 1.0
    play music "audio/inicio.ogg" fadein 2.0 loop

    scene fondonegro
    with dissolve
    msg "Antes de todo, no hubo cielo ni tierra… solo un vacío tibio, como un suspiro que aún no se decide a existir."
    msg "Entre esa nada, algo comenzó a tomar forma… como si manos invisibles tejieran vida con paciencia, capa por capa, en un dulce y delicado ritual."
    msg "El calor creció lentamente, envolvente, casi protector… hasta que, al disiparse, dejó paso a una brisa suave que marcaba el inicio de algo nuevo."
    msg "Y entonces… desde lo alto, una voz descendió, clara y serena…"

    bruja "Tu nombre será..."
    call elegir_nombre from _call_elegir_nombre

    bruja "[povname]..."
    extend " es adecuado... debido a tu apariencia tan..."
    menu:
        "Femenina":
            $ femenino = True
            $ genero = "mujer"
            $ pronombre = "ella"
            $ articulo = "la"
            $ terminacion = "a"
            scene fondobrujamujer at temblor
            window hide
            pause 1.0
            bruja "Femenina... {w=0.5} veamos qué harás en este mundo, pequeña galleta."

        "Masculino":
            $ masculino = True
            $ genero = "hombre"
            $ pronombre = "él"
            $ articulo = "el"
            $ terminacion = "o"
            scene fondobrujahombre at temblor 
            window hide
            pause 1.0
            bruja "Masculino... {w=0.5} veamos qué harás en este mundo, pequeña galleta."

    msg "Aquí es donde comienza la historia... tú historia [povname]"

    scene fondonegro
    with fade
    stop music fadeout 0.2
    scene bosque 
    with dissolve
    pause 0.5
    show expression Solid("#00000077") as fondo_n with dissolve
    show text "|     Día 1     |" with dissolve:
        alpha 0.0
        linear 0.8 zoom 1.0 alpha 1.0
    pause 1.5
    hide text with dissolve
    hide fondo_n with dissolve
    pause 0.5
    play music "audio/fondo.ogg"  fadein 2.0 loop
    pov "La sensación del suelo húmedo y el roce de la hierba me despertaron en medio de un bosque profundo. A mi alrededor" 
    pov "Las ramas crujían y las hojas verdes danzaban con un viento que siseaba entre troncos tan altos que devoraban la luz del sol."
    pov "El aire tenía un aroma peculiar... madera mezclada con algo extrañamente dulce, como azúcar quemada..." 
    pov "Pero no era un paisaje de cuento de hadas, se sentía salvaje..."
    pov "Me incorporé con dificultad, mis bordes se sentían frágiles, casi quebradizos, como si mi masa hubiera sido horneada y traída a la vida apenas unos instantes atrás."
    pov "Miré a mi alrededor buscando desesperadamente un sendero, una señal, cualquier cosa que me guiara fuera de este laberinto vegetal que parecía extenderse hasta el infinito."
    pov "(No recuerdo cómo llegué aquí... mi memoria es un lienzo en blanco.)"
    pov "Solo sabía una cosa con certeza, estaba completamente sol[terminacion]."
    pov "Di unos pasos vacilantes, tratando de orientarme, pero cada árbol era idéntico al anterior y el silencio del bosque empezaba a pesarme en los hombros..."

    window hide
    play sound "audio/perro.ogg" volume 0.5
    pause 1.0
    pov "(¿Eso... eso fue un gruñido?)"
    stop sound fadeout 0.2    
    pov "De entre los arbustos, una criatura emergió con los colmillos por fuera." 
    pov"Parecía estar hecho de... ¿pastel? Tenía la forma de un sabueso, pero sus ojos brillaban con hambre."
    povH "¡Aléjate! ¡Atrás!"
    pov "Retrocedí torpemente hasta que el tronco rugoso de un árbol detuvo mi huida." 
    pov "Sentí un ardor punzante en la mano al rozar una rama."
    pov "Pres[terminacion] del pánico, cerré los ojos con fuerza, esperando el impacto de los colmillos... {w=0.5}pero entonces, una voz rompió el aire."
    
    GVsinnombre "¡Oye! ¡deja en paz a esa galleta!"
    
    pov "Una figura irrumpió con una velocidad asombrosa." 
    pov "Escuché un golpe seco, el sonido de algo crujiendo y vi una lluvia de migas saltando por el aire."

    scene gva
    with dissolve
    pause 1.0
    scene gvb
    with dissolve
    pause 0.5
    scene gvc
    with dissolve
    GVsinnombre "¿Estás bien? ¡parece que llegué justo a tiempo!"
    scene gvb
    with dissolve
    pov "(... ¿Quién es él? es... una galleta como yo.)" 
    pov "(Debo agradecerle... me ha salvado la vida.)"
    scene bosque
    with dissolve

    show gb_4
    with dissolve
    GVsinnombre "No es una buena idea caminar sol[terminacion] por estas tierras." 
    GV "Los sabuesos pastel no tienen buenos modales con los desconocidos."
    GV "¡Por cierto! soy GingerBrave."
    GV "¡Un gusto!"

    povH ".{w=0.5}.{w=0.5}.{w=1.0} {nw}"
    pov "(¿GingerBrave? ¿de verdad ese es su nombre? suena... audaz, supongo.)"

    GV "Ummm... ¿hola? aún no me respondes... ¿te encuentras bien? ¿no te rompiste nada verdad?"

    povH "Lo siento... es que todavía estoy un poco en shock." 
    povH "Estaba muy asustad[terminacion], eso es todo."
    povH "Te agradezco mucho GingerBrave.. si no hubieras aparecido, yo..."

    hide gb_4    
    show gb_1
    with dissolve
    GV "No ha sido nada." 
    GV "Siempre hay que echar una mano a quien lo necesita." 
    GV "Pero dime, ¿qué haces en medio de este bosque? es un lugar peligroso para estar de paseo, como acabas de comprobar."

    povH "La verdad es que... estaba perdid[terminacion]." 
    povH "Ni siquiera sé cómo llegué aquí, simplemente desperté entre las hojas hace un rato."

    hide gb_1 
    show gb_5 
    with dissolve
    GV "¿Cómo dices? ¡¿despertaste aquí mismo?!" 
    GV"¡Eso es increíble! es casi un milagro que no te encontraran antes... este bosque no perdona a nadie."

    povH "Te lo juro, es la verdad... no recuerdo nada antes de abrir los ojos bajo esos árboles."
    pov "(Tengo tantas preguntas quemándome por dentro... él parece conocer este mundo, quizás sea mi única esperanza.)"
    povH "GingerBrave... gracias de nuevo por defenderme de esa cosa."

    hide gb_5 
    show gb_8 
    with dissolve
    GV "Ahh... no te preocupes por eso...." 
    hide gb_8 
    show gb_4 
    with dissolve
    GV "Lo hago a menudo, ¡es lo que hace un héroe!" 
    GV "Pero me alegra de verdad haber pasado por aquí justo ahora."

    povH "Gracias... mi nombre es [povname]."

    GV "¡Encantado de conocerte, [povname]!"
    GV "Escucha, no puedo simplemente dejarte aquí a tu suerte." 
    GV"No me malinterpretes, pero no parece que tengas mucha práctica defendiéndote de monstruos."

    povH ".{w=0.5}.{w=0.5}.{w=1.0} {nw}"

# FINAL MALO 
    menu:
        "Tienes razón":
            povH "No... tienes razón." 
            povH "No duraría ni un suspiro aquí sol[terminacion]."
            povH "A decir verdad todo este lugar es un misterio para mí." 
            povH "¿Podrías ayudarme?" 
            povH "Me gustaría quedarme cerca de ti por un tiempo... al menos hasta que entienda qué está pasando."
            povH "Tengo tantas preguntas... y tú pareces ser la persona indicada para responderlas."
            
        "Puedo defenderme":
            povH "¿Qué intentas decirme?..."
            povH "Puedo defenderme por mi mism[terminacion]..."

            hide gb_4
            show gb_7 
            with dissolve
            GV "¿Eh?...{w=0.5} pero si hace un momento casi te muerden... ¿estás segur[terminacion] de lo que dices?"
            povH "Totalmente." 
            povH "Sé cuidarme perfectamente."
            GV ".{w=0.5}.{w=0.5}.{w=1.0} {nw}"
            hide gb_7 
            show gb_8 
            with dissolve
            GV "Es una muy mala idea dejarte... pero si esa es tu decisión, no puedo obligarte a nada."
            GV "Nos vemos entonces... cuidate mucho ¿si?..."
            
            hide gb_8 
            with dissolve
            pov "Lo vi alejarse con una energía envidiable mientras yo me quedaba sol[terminacion] en el silencio del bosque."
            pov "(¡¿En qué demonios estoy pensando?!... no tengo armas, no sé dónde estoy... no duraré ni cinco minutos.)"
            
            scene fondonegro
            with dissolve
            
            pov "Empecé a caminar sin rumbo alguno." 
            pov "Primero intenté ir recto... después a la derecha... después a la izquierda, tratando de encontrar una salida."
            pov "No tenía idea de por dónde iba o dónde terminaría." 
            pov "Este bosque no era un simple paisaje, era una trampa de madera y sombras."
            pov "En pocas horas, el sol empezó a bajar y la oscuridad de la noche lo cubrió todo... pero... {w=0.5}{color=#360A00} creo haber visto ese árbol antes...{/color}"
            stop music fadeout 0.5
            scene bosqueoscuro
            with dissolve
            play music "audio/bosque_noche.ogg" volume 0.5 fadein 2.0 loop
            
            povH ".{w=0.5}.{w=0.5}.{w=1.0} {nw}"
            pov "(Ya estuve aquí... ¿estoy caminando en círculos?)"
            pov "(Debo seguir en total...{nw}"
            stop music
            play sound "audio/ramarota.ogg" 
            extend " {w=1.5}{color=#360A00}{cps=5}{size=35}silencio...){/size}{/cps}{/color}"
            stop sound
            pov "(Mierda...)"
            play sound "audio/perro.ogg" 
            pov "(No... otra vez no.)"
            stop sound fadeout 0.5            
            pov "{sc=3}No... no, no, no...{/sc}"
            pov "{sc=3}Debe ser una... {w=0.5}jodida broma.{/sc}"
            
            scene fondonegro
            with Dissolve(2.5)
            stop music fadeout 0.5
            
            pov "Creo que el juego terminó aquí para mí..."
            pause 1.0
            
            centered "{size=60}{color=#8B0000}Oh vaya... sabías a... rosas recién florecidas.{/color}{/size}"
            
            jump creditos
##################################################


    povH "Es que... no comprendo del todo este mundo, ni cómo funciona... si es que entiendes a lo que me refiero."
    hide gb_4
    show gb_3 
    with dissolve
    GV "¡Ah, entiendo! es mucha información de golpe ¿verdad?... no te preocupes, yo te ayudaré a que todo cobre sentido."
    GV "Este mundo ha pasado por muchísimas batallas." 
    hide gb_3 
    show gb_8 
    with dissolve
    GV "Hubo una galleta... alguien con un corazón ensombrecido que intentó cubrirlo todo con oscuridad eterna."
    GV "Pero no dejes que eso te asuste, ¡fue derrotada!" 
    GV "Aunque es cierto que dejó cicatrices... y las bestias... bueno, ellas ya no están aquí, están encerradas muy lejos de los reinos principales."
    GV "Muchos reinos sufrieron daños terribles, pero la mayoría están volviendo a levantarse, reconstruyéndose miga a miga."
    hide gb_8 
    show gb_4 
    with dissolve
    GV "Yo vengo del Reino de Vanilla." 
    GV "Es el lugar más seguro para quienes necesitan un hogar, aunque todavía estemos trabajando en reconstruir algunas zonas."

    povH "¿Vainilla? ¿ese es el nombre de un reino? suena..."
    
    hide gb_4 
    show gb_3 
    with dissolve
    GV "¡Delicioso, lo sé! pero además de sonar bien, es un lugar maravilloso, lleno de galletas amables y mucha luz."
    
    povH "¿Podrías llevarme allí? no me siento nada segur[terminacion] en este bosque, y la verdad es que no tengo a dónde ir..."
    
    hide gb_3 
    show gb_1 
    with dissolve
    GV "¡Claro que sí!" 
    GV "No es ningún problema, de hecho me alegra mucho que quieras venir. ¡será una excelente aventura!" 
    GV "El camino es por aquí, ¡sígueme y no te quedes atrás!"

    hide gb_1 
    with dissolve
    pov "Asentí con un suspiro de alivio, comenzando a seguir los pasos enérgicos de GingerBrave." 
    pov "En mi estado actual, quedarme atrás no era una opción."
    pov "Después de un rato, logré divisar un sendero oculto entre la maleza." 
    pov "GingerBrave se movía con una confianza absoluta, como si hubiera recorrido esas tierras miles de veces antes."
    pov "A medida que avanzábamos, el paisaje comenzó a transformarse, el bosque se volvía menos denso, los árboles daban paso a arbustos más pequeños y el aire se sentía mucho más ligero."
    pov "Finalmente, después de lo que pareció una caminata eterna, un aroma dulce y reconfortante a vainilla pura comenzó a inundar el aire."

    scene castillo
    with dissolve

    pov "Huele... increíblemente dulce."
    pov "Nunca imaginé que pudiera existir un lugar así." 
    pov "El aire mismo se siente ligero, tibio, como si cada ráfaga de viento fuera un abrazo."
    pov "Sin embargo, al mirar con atención, noté que la paz no era gratuita." 
    pov "Algunas secciones de las piedras blancas que brillaban más que el resto, señal de reparaciones recientes."
    pov "Muros nuevos se alzaban junto a relieves antiguos desgastados, y algunas grietas finas aún recorrían las paredes como cicatrices de una batalla que el tiempo intentaba borrar."

    show gb_4 
    with dissolve
    GV "No te preocupes por las grietas." 
    GV "Aquí estarás a salvo, te lo prometo."
    GV "Tengo un amigo muy especial al que quiero presentarte." 
    GV "Él podrá curar tu herida antes de que se ponga peor."

    povH "¿Curar mi herida?... pero si yo no..." 
    pov "Bajé la mirada hacia mis manos y, por primera vez, noté unos rasguños en mi palma."
    pov "Debió ocurrir cuando choqué contra aquel tronco en el bosque, cegada por el pánico."
    povH "¿Un sanador es quien gobierna este lugar tan inmenso?"

    hide gb_4 
    show gb_3 
    with dissolve
    GV "Él es mucho más que un simple sanador, [povname]."
    GV "Confía en mí." 
    GV "Estás en las mejores manos del mundo."

    hide gb_3 
    with dissolve
    pov "Mientras avanzábamos, vi a pequeños gnomos azucareros trabajando duro." 
    pov "Otros callejones, en cambio, permanecían en un silencio sepulcral, como si esperaran a que sus antiguos habitantes regresaran."
    pov "Finalmente, nos detuvimos ante una gran puerta de madera."
    pov "GingerBrave tocó con suavidad, y la puerta se abrió lentamente con un chirrido que resonó en el gran salón, me guió hasta uno de los pasillos del castillo."
    
    scene pasillo
    with dissolve
    pov "Al entrar, el aroma a vainilla se volvió embriagador, mezclado con un brillo dorado que parecía brotar de las mismas paredes."
    pov "Y allí..." 

    scene pv_a 
    with dissolve
    pause 1.0
    scene pv_b 
    with dissolve
    pause 0.5
    scene pv_c 
    with dissolve
    pause 2.0
    pov "Había una figura que irradiaba una luz tan cálida como el sol de mediodía." 
    pov "Sostenía un bastón con una gema azul y su expresión era la definición misma de la compasión."

    scene pasillo
    with dissolve
    show gb_1 at left 
    with dissolve
    show pv_8_r at right 
    with dissolve
    PVsinnombre "Bienvenid[terminacion]... Has pasado por mucho para llegar hasta aquí, ¿verdad?" 
    povH "Eso creo... no recuerdo nada de cómo terminé en ese bosque." 
    povH "Simplemente desperté allí y... mi mente todavía se siente envuelta en niebla."

    hide gb_1 
    show gb_5 at left 
    with dissolve
    hide pv_8_r 
    show pv_4_r at right 
    with dissolve
    GV "¡Casi l[terminacion] alcanza un Sabueso Pastel! ¿¡puedes creerlo!?" 
    GV "Si yo no hubiera llegado justo en ese momento, [pronombre]... {w=1.5}pudo haber muer-{nw}" 

    hide pv_4_r
    show pv_5_r at right 
    with dissolve
    PVsinnombre "Pero llegaste a tiempo.{w=0.5}.{w=0.5}.{w=1.0} {nw}"
    PVsinnombre "Gracias por guiarl[terminacion] hasta este refugio GingerBrave."
    hide gb_5
    show gb_3 at left 
    with dissolve
    GV "A-ahh.. sisi.. perdoname... me dejé llevar un poco"
    PVsinnombre "Este reino fue levantado para ser un santuario... un lugar donde las galletas perdidas puedan volver a encontrar la paz y el propósito."
    PVsinnombre "Has cumplido tu misión con éxito." 
    PVsinnombre "Ahora, por favor... permíteme que yo me ocupe de [pronombre]."
    PVsinnombre "GingerBrave, descansa y continúa con tu exploración." 
    PVsinnombre "Sé que has viajado durante días sin pausa y te estoy profundamente agradecido por tu lealtad."

    hide gb_3
    show gb_4 at left 
    with dissolve
    hide pv_5_r
    show pv_8_r at right 
    with dissolve
    GV "¡Oh, no es para tanto! ya sabes que me encanta ayudar a mis amigos y proteger a los demás."
    GV "Seguiré explorando y me esforzaré por ayudar en la reconstrucción." 
    GV "¡Confío en que [povname] estará en buenas manos contigo!"

    hide gb_4
    with dissolve
    hide pv_8_r
    show pv_8
    with dissolve
    pov "GingerBrave se despidió con su energía de siempre, dejándome a solas con aquella figura imponente."
    pov "El chico rubio me hizo una seña elegante para que lo siguiera." 
    pov "Mientras caminábamos, el castillo parecía observarme... sentía que las paredes mismas respiraban junto a él."

    hide pv_8
    scene dormitorio
    with dissolve

    pov "(Qué habitación tan hermosa... todo aquí parece sacado de un sueño.)"
    pov "(Se siente una paz tan profunda que resulta casi irreal, después de tanto caos.)"
    pov "(¿Por qué me traería a un lugar tan privado...? ¿quién es él realmente?)"

    show pv_1 
    with dissolve
    voice "audio/voz_pv/pv_presentacion_a.ogg"
    PVsinnombre "Antes de seguir hablando de lo que te ocurrió en el bosque... permíteme presentarme como es debido"


    voice "audio/voz_pv/pv_presentacion_b.ogg" 
    PV "Mi nombre es Pure Vanilla, soy el fundador y actual soberano del reino de Vainilla, el lugar que ahora te acoge."


    povH "Es un honor... mi nombre es [povname]."

    voice "audio/voz_pv/pv_presentacion_c.ogg" 
    PV "El honor es mío, recibir invitados siempre es un regalo."


    PV "Sin embargo, me preocupa tu estado actual, estás bajo mucho estrés y tu cuerpo refleja ese cansancio."

    hide pv_1 
    show pv_8 
    with dissolve
    PV "Puedo notar que estás herid[terminacion]... te lastimaste en la huida y apenas lo has notado por la adrenalina."
    PV "¿Me permitirías tomar tu mano por un momento?"

    povH "C-claro... por supuesto."

    pov "(Su voz es tan aterciopelada y calma... no es una orden, pero su presencia es tan magnética que es imposible negarse.)"
    pov "(Cuando sus dedos rozaron los míos, sentí una calidez distinta a todo lo anterior.)" 
    pov "(No era solo calor... era como si mi propia masa se sintiera más fuerte con solo tocarlo.)"

    pause 1.5
    hide pv_8
    scene dormitorioc
    show pv_8 
    with dissolve 
    pause 1.0
    hide pv_8
    scene dormitorio
    show pv_8 
    with dissolve

    PV "Listo." 
    PV "Ya no hay de qué preocuparse."
    PV "La herida era leve, pero en este mundo, incluso un rasguño ignorado puede traer complicaciones que prefiero evitar."
    PV "Me gusta tratar los daños cuando aún son pequeños." 
    PV "La seguridad de quienes llegan a mi reino buscando refugio... es algo que me tomo con extrema seriedad."
    PV "Y… de hecho… mientras te sanaba, he tomado una decisión respecto a tu estancia aquí."
    extend " Claro, siempre y cuando no te resulte incómodo."

    povH "¿Una decisión…? ¿a qué te refieres exactamente, Pure Vanilla?"

    PV "A que te quedes en el reino, por supuesto." 
    PV "Bajo mi protección."
    PV "Nadie debería vagar por las tierras salvajes sin un lugar al que llamar hogar, y mucho menos alguien que acaba de nacer al mundo en un estado tan vulnerable como el tuyo."

    povH "¿Hablas en serio…? es una oferta increíblemente generosa, apenas me conoces…"

    PV "No tienes que agradecerme nada, [povname]."
    hide pv_8
    show pv_5 
    with dissolve
    PV "Mencionaste que no recuerdas cómo apareciste en el bosque, y eso es... inquietante, por decir lo menos."
    PV "Desde que la guerra terminó, muchos han aparecido así, con el alma fragmentada, buscando desesperadamente un nuevo comienzo entre las ruinas."
    PV "Este reino existe precisamente para eso, para ser el lugar donde las galletas se reconstruyen... miga a miga, poco a poco."

    PV "Daré la orden inmediata para que los gnomos de azúcar comiencen la construcción de un hogar para ti." 
    PV "Sin embargo, la perfección toma su tiempo y tardará unos días en estar listo."
    PV "Espero que puedas ser paciente." 

    hide pv_5 
    show pv_8 
    with dissolve
    PV "Mientras tanto… te pido que te quedes aquí, en esta habitación del castillo."

    povH "¿Aquí? ¿en el castillo? ¿no es demasiado...?" 
    povH "No quisiera ser una carga o causar molestias en tus labores."

    PV "No eres una molestia en absoluto." 
    PV "Al contrario."
    PV "Sería irresponsable de mi parte dejarte en cualquier otro lugar sabiendo que tu memoria aún no ha regresado." 
    PV "Quiero que te sientas segur[terminacion]... y que encuentres la comodidad que tanto necesitas, [povname]."
    PV "Yo mismo vendré a avisarte personalmente cuando tu nuevo hogar esté terminado."

    pov "Sus palabras me dejaron en silencio..." 
    pov "Su amabilidad era tan abrumadora que por un momento no supe cómo reaccionar."
    pov "Todo estaba pasando demasiado rápido, pero no podía negar el inmenso alivio que sentía al no tener que volver a ese bosque oscuro."
    pov "Sin recuerdos a los que aferrarme, este lugar se sentía como mi única ancla en el mundo."
    pov "Y él... Pure Vanilla irradiaba una confianza que me hacía querer creer en cada una de sus promesas."
    
    povH "Gracias... de verdad, Pure Vanilla." 
    povH "No sé cómo podré pagarte tanta bondad."
    povH "Todavía me siento algo nervios[terminacion] por no recordar nada, pero estar aquí... me hace sentir que finalmente puedo soltar el aire que tenía contenido."

    hide pv_8 
    show pv_1 
    with dissolve
    PV "No tienes que preocuparte por el futuro, [povname]." 
    PV "Mientras estés bajo este techo, haré todo lo que esté en mi poder para que estés bien."

    hide pv_1 
    show pv_5 
    with dissolve
    PV "Pero, antes de dejarte descansar... ¿estás completamente segur[terminacion] de que no recuerdas nada más?" 
    PV "¿Alguna imagen, un nombre... algo que no sea el bosque?"

    povH "No... lo siento mucho." 
    povH "Simplemente aparecí sin razón alguna en ese bosque..."

    PV "Hmmmm..."

    pov "Por un brevísimo instante, su expresión cambió." 
    pov "Fue algo casi imperceptible, una sombra de duda o reconocimiento que cruzó sus ojos, pero definitivamente estuvo ahí."

    hide pv_5 
    scene dormitorioojo
    show pv_5 
    with dissolve
    hide pv_5 
    scene dormitorio
    show pv_5 
    with dissolve
    hide pv_5 
    show pv_10
    with dissolve
    povH "¿Sucede algo?..."
    PV "Oh... es que..."

    hide pv_10 
    show pv_5 
    with dissolve
    voice "audio/voz_pv/pv_presentacion_d.ogg" 
    PV "Hace mucho tiempo conocí a alguien que... tenía la peculiar costumbre de aparecer dónde no debía."

    voice "audio/voz_pv/pv_presentacion_e.ogg" 
    PV "No lo consideraba un enemigo, al menos no al principio..."

    voice "audio/voz_pv/pv_presentacion_f.ogg" 
    PV "Las bestias fueron desterradas hace poco a su propio continente, y desde entonces el mundo ha permanecido en calma"

    voice "audio/voz_pv/pv_presentacion_g.ogg"
    PV "Aún así la paz no significa que el peligro se haya desvanecido... a veces cambia de forma..."

    hide pv_5 
    show pv_15 
    with dissolve
    voice "audio/voz_pv/pv_presentacion_h.ogg" 
    PV "N-no es mi intención alarmarte ni nada por el estilo... solo prefiero ser precavido."


    PV "Por favor... acepta esto de mi parte [povname]."
    hide pv_15 
    scene broche
    with dissolve
    pause 0.5
    
    PV "Este objeto posee una bendición de protección tejida por mi propia magia."
    PV "No es un escudo absoluto, pero debería mantenerte a salvo de influencias externas y oscuras que intenten nublar tu juicio."
    
    if femenino:
        scene broche_f
        with dissolve
    if masculino:
        scene broche_m
        with dissolve
        
    PV "{size=35}No permitiré que él intente lastimarte...{/size}{nw}"
    PV "U-ummm... considéralo un símbolo de que ahora perteneces a este reino."
    
    povH "Es hermoso... muchas gracias." 
    povH "Lo llevaré conmigo siempre, lo prometo."
    pov "(Juraría haber escuchado algo más... pero su voz fue tan baja que no estoy segur[terminacion].)"

    scene dormitorio
    with dissolve

    show pv_8 
    with dissolve
    PV "Por ahora, es suficiente... ya deberías descansar de tu largo viaje."
    PV "El castillo sigue en reconstrucción y hay áreas que todavía no son seguras para caminar sin guía, especialmente de noche, cuando los gnomos trabajan sin descanso."
    PV "Cuando las condiciones mejoren, yo mismo te mostraré cada rincón de este reino."
    PV "Y si algo... lo que sea... regresa a tu memoria, por pequeño que parezca... {w=0.5}me gustaría que me lo contaras de inmediato, ¿de acuerdo?"

    povH "Lo haré Pure Vanilla." 
    povH "Te lo prometo."
    pov "(No sé por qué... pero tengo la extraña sensación de que hay mil ojos observándome desde las sombras de esta habitación...)"
    hide pv_8 
    with dissolve
    pause 1.0
    pov "(Todo esto ha sido un torbellino...)"
    pov "(Un reino de dulce, una guerra olvidada... y ahora tengo la protección de un Rey.)"
    pov "(Tal vez debería intentar procesar todo esto antes de que mi mente colapse.)"

    menu:
        "Descansar un poco":
            if ruta_pv < 1:
                $ ruta_pv += 1
            jump descansar 

        "Indagar más":
            jump buscarpv

label buscarpv: 

    pov "(Hay demasiadas cosas que no entiendo.)" 
    pov "(Mientras más intento recordar, más preguntas aparecen en mi mente...)" 
    pov "(Tal vez Pure Vanilla pueda explicarme más antes de que me venza el sueño.)"
    pov "(No debió alejarse mucho... un Rey siempre tiene asuntos pendientes, ¿verdad?)"

    scene pasillo
    with dissolve

    pov "El pasillo estaba casi desierto, insuficiente para disipar las sombras que se alargaban en las esquinas."
    pov "Avancé en la dirección por la que creí verle marchar, pero los pasillos comenzaron a bifurcarse mucho más de lo que mi memoria me indicaba."
    pov "(¿Era por aquí... o me he equivocado de giro? todo se ve tan distinto bajo esta luz.)"

    pov "Doblé en una esquina y luego en otra, pero poco a poco la arquitectura comenzó a cambiar." 
    pov "Las paredes ya no brillaban con ese glaseado impecable... se veían descuidadas, casi marchitas."
    pov "Había secciones del castillo donde el azúcar estaba agrietado, con puertas selladas por tablones de madera vieja y cintas que advertían de un peligro estructural."

    pov "(Genial... creo que me he perdido de la peor forma posible.)"

    pov "Intenté desandar mis pasos, pero los pasillos parecieron estirarse y retorcerse, volviéndose idénticos entre sí, como si el castillo fuera un organismo vivo que no quisiera dejarme salir."
    pov "(Justo lo que necesitaba... perderme.)"

    pov "Seguí avanzando con cautela, notando que el suelo estaba cubierto por tablones temporales."
    pov "Supongo que esta zona aún espera su turno para la reconstrucción, aunque... se siente más como un lugar olvidado que uno en reparación."

    pov "Di un paso, luego otro, conteniendo la respiración para no perturbar el silencio sepulcral del lugar."
    stop music
    play sound "audio/madera.ogg"
    pov "El crujido de la madera bajo mis pies resonó con una fuerza inesperada, haciendo que mi corazón diera un vuelco."
    stop sound

    scene pasillo at temblor
    play sound "audio/maderarota.ogg" 
    pause 0.5
    stop sound
    scene fondonegro
    with dissolve

    povH "¡¿Ah?! ¡No, no, no!"

    pov "La madera cedió de golpe bajo mis pies." 
    pov "Antes de que mis manos pudieran aferrarse a algo sólido, el suelo desapareció y sentí el vacío absoluto de la caída."

    pause 1.0

    scene jardin
    with dissolve
    pause 1.0
    play music "audio/inicio.ogg" fadein 2.0 loop
    pov "Me incorporé lentamente, sacudiendo el polvo de mi ropa." 
    pov "Esperaba encontrarme en una bodega o en los cimientos del castillo, pero lo que vi frente a mí no tenía ninguna lógica."
    pov "Era un jardín, pero se sentía... antiguo." 
    pov "Estaba sumido en un silencio tan denso que dolía, como si el tiempo se hubiera detenido allí hace eones."
    pov "Levanté la mirada buscando el techo del castillo, pero en su lugar solo había un cielo nocturno infinito."
    pov "(Esto no puede estar dentro del castillo... ¿es una ilusión? ¿me habré golpeado la cabeza demasiado fuerte?)"
    pov "En el centro del jardín, un árbol sin una sola hoja en sus ramas oscuras, como dedos esqueléticos intentando atrapar la luz de las estrellas."
    pov "Parecía una entidad ancestral, algo que había estado allí mucho antes de que se colocara la primera piedra del reino."
    pov "Y colgando de una de esas ramas retorcidas... había una sola fruta."
    pov "Una manzana."
    pov "Brillaba con una luminiscencia azul intensa, bañando el tronco y la hierba con un resplandor hipnótico."
    pov "Me acerqué paso a paso, incapaz de apartar la vista." 
    pov "Sentía una atracción magnética, una curiosidad que quemaba más que el miedo."
    pov "La manzana colgaba a la altura de mis ojos... su luz era suave, pero vibraba con una energía que nunca antes había visto en una fruta."
    pov "Parecía perfecta... demasiado perfecta para ser real."
    stop music
    play sound "audio/ramarota.ogg" 
    pause 1.0
    stop sound
    pov "Un crujido seco detrás de mí rompió el encanto." 
    pov "Me giré rápidamente, con el pulso acelerado."
    pov ".{w=0.5}.{w=0.5}.{w=1.0} {nw}"
    pov "No había nadie..." 
    play music "audio/inicio.ogg" fadein 2.0 loop
    pov "Entonces, una voz se filtró en mis pensamientos, juguetona y afilada."

    SMsinnombre ".{w=0.5}.{w=0.5}.{w=1.0} {nw}"
    SMsinnombre "¿La ves, verdad...?"

    povH "¿Quién está ahí?... ¡¿hola?!"

    SMsinnombre "La fruta..."
    SMsinnombre "Es una belleza trágica, ¿no crees?" 
    SMsinnombre"Casi parece que ha estado esperando toda la eternidad solo para que TÚ la encuentres."

    pov "Mi mirada regresó a la manzana." 
    pov "Por un instante, su brillo se intensificó rítmicamente, como si tuviera un corazón latiendo en su interior."

    SMsinnombre "Debe ser deliciosa... dulce, jugosa... MUY... MUY deliciosa... casi puedo saborear tu curiosidad desde aquí~"

    pov "Tragué saliva con dificultad, esa voz tenía un tono extraño... era infantil pero antigua, amable pero cargada de una malicia que me erizaba la piel."
    pov "Cerca de las sombras del árbol, creí ver un destello, como si algo se moviera con la elegancia de una marioneta."

    pov "(Esa manzana... realmente se ve mejor que cualquier otra cosa que haya probado jamás. Mi cuerpo me pide que la tome.)"

    SMsinnombre "Puedes tomarla... nadie te está mirando, dulzura... está ahí para ti, un pequeño regalo del destino."
    SMsinnombre "O... ¿vas a ser una galleta aburrida y dejar pasar esta oportunidad tan... especial?"

    menu:
        "Tomar la manzana":
            if ruta_sm < 1:
                $ ruta_sm += 1
            jump tomarmanzana

        "Retroceder":
            $ no_manzana = True
            if ruta_pv < 1:
                $ ruta_pv += 1
            jump retroceder

label tomarmanzana:
    scene manzana 
    with dissolve

    pov "Casi sin ser consciente de mis propios pasos, me acerqué a la manzana azul." 
    pov "Era como si un hilo invisible tirara de mi pecho, una fuerza a la que no podía —o no quería— oponerme."
    pov "(Es extraña... su brillo no es natural.. pero no puedo apartar la mirada.)"
    pov "Justo cuando estuve lo suficientemente cerca como para sentir su frío resplandor en mi piel, algo se agitó entre las ramas muertas." 
    pov "Un roce sutil que cortó el silencio como una cuchilla."

    scene manzana_b
    with dissolve

    pov "Una serpiente, de escamas azules y negras, se deslizó por la rama." 
    pov "Sus ojos me anclaban al sitio, observándome."
    pov "(¿Una serpiente...? mi instinto me grita que corra... que huya de aquí ahora mismo, pero... mis piernas pesan como el plomo.)"
    pov "(No... no quiero irme. ¿por qué querría irme de este lugar tan perfecto?)"

    SMsinnombre "No hay absolutamente nada que temer, pequeña galleta..."

    pov "Su voz volvió a filtrarse en mi mente, esta vez más dulce, casi aterciopelada, disolviendo mis miedos antes de que pudieran echar raíces."

    SMsinnombre "Solo un pequeño mordisco... no pasará nada malo, te lo prometo~"

    scene manzana_c
    with dissolve

    pov "Extendí mi mano sin dudarlo más, como si mi brazo se moviera por una voluntad ajena que acepté como propia."
    pov "Mis dedos rozaron la superficie de la manzana." 
    pov "Estaba fría, lisa como el cristal... perfecta, ajena a cualquier imperfección del mundo real."

    pov "(Se siente bien... demasiado bien... como si esto fuera lo que realmente me faltaba.)"

    pov "Sin pensarlo más, hundí mis dientes en la fruta." 
    pov "El sabor me golpeó de inmediato, era una dulzura explosiva al inicio." 
    pov "Suave como la seda... pero con un matiz ácido y eléctrico que se aferró a mi lengua."
    pov "(No está mal... de hecho... {w=1.5}es lo más delicioso que he probad-{nw}"

    pov ".{w=0.2}.{w=0.2}.{nw}"

    show manzana_d_video
    with fade

    pov "Parpadeé lentamente, tratando de enfocar la vista, pero el mundo empezó a ladearse." 
    pov "El aire se volvió denso, pesado, como si estuviera intentando respirar bajo el agua."
    pov "Mi cabeza comenzó a nublarse... mis pensamientos se volvían lentos, fragmentados, imposibles de retener por más de un segundo."
    pov "(¿Qué... qué me está pasando...?)" 
    pov "(Mi cuerpo... se siente extraño... como si se estuviera desvaneciendo...)"
    pov "Intenté mantenerme en pie, pero mis rodillas cedieron." 
    pov "Me sentí caer, pero no contra el suelo, sino hacia un abismo de terciopelo."
    pov "(Tengo tanto sueño... no debería cerrar los ojos... pero... ya no puedo luchar...)"

    SMsinnombre "Shh... ya está..."
    SMsinnombre "Ya no necesitas resistirte más, dulzura..."
    
    pov "Su voz se escuchó justo a mi oído esta vez." 
    pov "Pude sentir un aliento gélido rozando mi cuello."
    pov "Intenté girar la cabeza, intenté ver su rostro, pero mis sentidos se apagaron uno a uno." 
    pov "El mundo se volvió una mancha de color azul y sombra."

    SMsinnombre "{cps=8}Ahora, simplemente... descansa~...{/cps}"

    scene fondonegro
    with dissolve
    hide manzana_d_video

    pov "Lo último que sentí antes de que la oscuridad me reclamara por completo fue una sensación envolvente, como si unos hilos invisibles me abrazaran con una delicadeza aterradora."
    stop music fadeout 0.5
    jump secuestro
