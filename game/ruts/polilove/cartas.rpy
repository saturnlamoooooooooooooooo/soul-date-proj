# ================== VARIABLES ==================
default segunda_ronda = False
default jugador = "pv"
default juego_pv = 0
default juego_sm = 0
default juego_exitoso = 0
default buen_juego = False



label antes_juego:

    scene sala_castillo 
    with dissolve


    pov "Entramos en una sala vasta y solemne." 
    pov "El silencio aquí se siente sagrado, roto solo por la luz que atraviesa un enorme vitral, tiñendo el suelo de mil colores suaves."
    pov "(Qué paz transmite este lugar... es hermoso.)"
    pov "Me acerqué lentamente, atraíd[terminacion] por la figura central que dominaba el cristal de colores..."
    povH "Esa chica... se ve... muy linda."
    pov "Incliné un poco la cabeza, curios[terminacion]." 
    povH "¿Quién es?"

    show pv_21
    with dissolve
    PV ".{w=0.5}.{w=0.5}.{w=1.0} {nw}"

    pov "El ambiente cambió apenas hice la pregunta... no fue algo brusco... pero sí lo suficiente como para notarlo."

    PV "Ummm... ella..."
    PV "Ella es White Lily..."
    PV "Mi mejor amiga desde que éramos pequeños..."

    pov "Su voz sonaba más baja de lo normal..." 
    PV "Siempre fue amable... fuerte... incluso cuando no lo parecía." 
    PV "Durante la guerra contra Dark Enchantress... ella... se sacrificó."

    hide pv_21
    show pv_19
    with dissolve
    PV "Gracias a ella pudimos ganar... pero... también fue el día en que la perdí."
    pov "No supe qué decir por un momento..." 
    pov "La forma en que lo decía... no era dramática... era más... sincera."

    PV "Este lugar... lo hice en su honor... para no olvidar quién fue... ni lo que hizo por todos nosotros."

    pov "(.{w=0.5}.{w=0.5}.){w=1.0} {nw}" 
    pov "Volví a mirar el vitral... ahora ya no solo se veía bonito... se sentía... importante." 
    povH "Debió haber sido alguien muy especial."

    PV "Lo fue..." 
    pov "El silencio se quedó entre nosotros por unos segundos..."
    pov "Pero esta vez..." 
    
    SM "Qué conveniente..." 
    hide pv_19
    show pv_19_r at right 
    with dissolve
    show sm_15_l at left 
    with dissolve
    pov "La voz de Shadow Milk rompió el momento sin ningún cuidado." 
    
    SM "Convertir una pérdida en algo bonito... supongo que es una forma elegante de no pensar demasiado en ello."

    PV "Shadow Milk..." 

    pov "El ambiente se tensó ligeramente..." 

    SM "¿'Se sacrificó', dices? suena mejor que admitir que no pudiste evitarlo." 

    pov "Sentí un pequeño nudo en el estómago... Shadow Milk esta siendo tan insensible como siempre, pero no puedo evitar sentirme un poco molest[terminacion] por eso..." 

    PV "No tienes que decir algo así." 

    SM "¿Por qué no? si vamos a hablar del pasado... al menos que sea honesto." 

    pov "Pure Vanilla bajó ligeramente la mirada... por un segundo... parecía afectado de verdad." 
    povH "Oye... no creo que eso sea justo, no todo tiene que decirse de esa manera." 

    SM "Hm...¿?" 
    SM "...Como quieras, no vine aquí a arruinar tu pequeño momento dramático." 
    hide pv_21_r
    hide pv_19_r
    show pv_16_r at right 
    with dissolve
    PV "Gracias..." 
    
    pov "Su voz fue baja pero sincera, el ambiente quedó en un silencio incómodo por unos segundos... hasta que Pure Vanilla respiró hondo." 
    PV "...Deberíamos volver al tema de los juegos"

    pov "Shadow Milk se encogió de hombros, como si no le importara, pero Pure Vanilla parecía decidido a cambiar el tema."
    hide sm_15_l
    hide pv_16_r
    jump cartas


label cartas:

    $ segunda_ronda = False

    scene juegos
    with dissolve
    pov "El ambiente seguía cargado de una extraña electricidad, pero al menos las espadas y los hilos habían sido reemplazados por cartón."
    PV "Es un juego de intuición ¿verdad [povname]?"
    PV "¿Con quién de nosotros deseas probar tu suerte primero?"

    SM "No te lo pienses tanto, dulzura.. el azar no espera a los indecisos y yo mucho menos."

    menu:
        "Shadow Milk":
            scene cartas_sm_a
            with dissolve
            $ jugador = "sm"
            SM "¿Oh? ¿me eliges a mí para abrir el telón? qué decisión tan... audaz."
            SM "Prepárate, [povname]... prometo que perder contra mí será la experiencia más estimulante de tu vida."
            jump juego_cartas

        "Pure Vanilla":
            scene cartas_pv_a
            with dissolve
            $ jugador = "pv"
            PV "¿A mí...? {w=1.0}está bien, será un honor." 
            PV "Intentaré no ser un oponente demasiado aburrido para ti."
            jump juego_cartas


# ================== SISTEMA DE CARTAS ==================
label juego_cartas:

    $ rondas_ganadas = 0
    $ perder = False

    # ----------- RONDA 1 -----------
    show expression Solid("#00000077") as fondo_n with dissolve
    show text "Escoge una carta y evita el comodín" with dissolve:
        alpha 0.0
        linear 0.8 zoom 1.0 alpha 1.0
    pause 1.5
    hide text with dissolve
    hide fondo_n with dissolve

    $ comodin = renpy.random.choice(["izq", "mid", "der"])
    call screen cartas_screen

    if eleccion == comodin:
        $ perder = True
        if jugador == "pv":
            scene cartas_pv_c
            PV "Vaya... parece que el comodín ha querido presentarse temprano." 
            PV "No te preocupes, el azar es caprichoso."
        else:
            scene cartas_sm_c
            SM "¡JA! ¿esa fue tu gran elección? empezamos con un error fatal... qué delicia."
    else:
        $ rondas_ganadas += 1
        if jugador == "pv":
            scene cartas_pv_d
            PV "Muy bien, mantén esa calma." 
            PV "Tu intuición parece estar despejada."
        else:
            scene cartas_sm_d
            SM "Hm... principiante con suerte." 
            SM "No te acostumbres, el mazo tiene mil trucos más."


    # ----------- RONDA 2 -----------
    if not perder:

        $ comodin = renpy.random.choice(["izq", "mid", "der"])
        call screen cartas_screen

        if eleccion == comodin:
            $ perder = True
            if jugador == "pv":
                scene cartas_pv_c
                PV "Oh... se escapó por poco." 
                PV "No dejes que esto nuble tu juicio, lo hiciste bien."
            else:
                scene cartas_sm_c
                SM "¡DING DONG! caíste en la trampa." 
                SM "Eres tan predecible que casi me duele."
        else:
            $ rondas_ganadas += 1
            if jugador == "pv":
                scene cartas_pv_d
                PV "Excelente." 
                PV "Estás escogiendo la carta con mucha sabiduría [povname]."
            else:
                scene cartas_sm_d
                SM "Hmmm... ¿estás usando algún truco de magia que yo no conozca?..."


    # ----------- RONDA 3 -----------
    if not perder:

        $ comodin = renpy.random.choice(["izq", "mid", "der"])
        call screen cartas_screen

        if eleccion == comodin:
            $ perder = True
            if jugador == "pv":
                scene cartas_pv_c
                PV ".{w=0.5}.{w=0.5}.{w=1.0} {nw}"
                PV "Casi llegas a la meta... no pasa nada, [povname]."
                PV "Lo importante es que compartimos este momento de tranquilidad."
            else:
                scene cartas_sm_c
                SM "¡Justo en el última ronda!" 
                SM "El fracaso tiene un sabor tan... dulce cuando llega al final, ¿verdad?~"
        else:
            $ rondas_ganadas += 1
            if jugador == "pv":
                scene cartas_pv_d
                PV "Simplemente perfecto!"
                PV "Tienes un don para encontrar el camino correcto."
            else:
                scene cartas_sm_d
                SM "Okey, [povname]... me has dejado sin palabras." 
                SM "Y eso, créeme, es un milagro..."


    # ----------- RESULTADO FINAL -----------
    if jugador == "pv":

        if perder:
            PV "Lo siento mucho [povname] pero perdiste..."
            PV "Lo que realmente importa es que hemos podido jugar juntos"
        else:
            $ juego_pv += 2
            povH "¡Gané todas las rondas!" 
            povH "¡No puedo creerlo!"
            PV "Tu luz brilla con mucha fuerza hoy." 
            PV "Felicidades [povname] ha sido una victoria impecable."

    else:

        if perder:
            SM "¡HAHAHA! ¡PERDISTE!"
            SM "¡Oh solo dejame ver tu patetica cara de derrota un poco más! HAHAHA"
        else:
            $ juego_sm += 2
            povH "Parece que te he ganado en tu propio juego, Shadow Milk..."
            SM "...No está mal." 
            SM "Solo fue suerte"


    # ----------- CAMBIO DE OPONENTE -----------
    if not perder and not segunda_ronda:

        $ segunda_ronda = True

        if jugador == "pv":
            PV "Felicidades por ganar, disfruté mucho jugar contigo... suerte contra Shadow Milk."
            povH "Oh, gracias Pure Vanilla"
            $ jugador = "sm"
        else:
            SM "Divertido... veamos qué tal te va contra Pure Vanilla"
            pov "(Creo que no le gustó perder...{w=0.5} hehe le gané...)"
            $ jugador = "pv"

        jump juego_cartas

    else:
        jump fin_cartas


# ================== SCREEN ==================
screen cartas_screen():

    modal True

    # ===== PV =====
    if jugador == "pv":

        add "cartas_pv_b" 

        fixed:

            imagebutton:
                idle "images/pv/carta_izquierda.webp"
                hover "images/pv/carta_izquierda_hover.webp"
                xpos 744
                ypos 545
                action [SetVariable("eleccion", "izq"), Return()]

            imagebutton:
                idle "images/pv/carta_derecha.webp"
                hover "images/pv/carta_derecha_hover.webp"
                xpos 866
                ypos 506
                action [SetVariable("eleccion", "der"), Return()]

            imagebutton:
                idle "images/pv/carta_medio.webp"
                hover "images/pv/carta_medio_hover.webp"
                xpos 794
                ypos 506
                action [SetVariable("eleccion", "mid"), Return()]

    # ===== SM =====
    else:

        add "cartas_sm_b" 

        fixed:

            imagebutton:
                idle "images/sm/carta_izquierda.webp"
                hover "images/sm/carta_izquierda_hover.webp"
                xpos 1015
                ypos 499
                action [SetVariable("eleccion", "izq"), Return()]

            imagebutton:
                idle "images/sm/carta_derecha.webp"
                hover "images/sm/carta_derecha_hover.webp"
                xpos 1133
                ypos 490
                action [SetVariable("eleccion", "der"), Return()]

            imagebutton:
                idle "images/sm/carta_medio.webp"
                hover "images/sm/carta_medio_hover.webp"
                xpos 1078
                ypos 466
                action [SetVariable("eleccion", "mid"), Return()]


# ================== FINAL ==================
label fin_cartas:

    scene sala_castillo_tarde
    with dissolve

    if juego_pv == 2 and juego_sm == 2:
        $ buen_juego = True

    show sm_18_l at left #################################################################################################################################
    with dissolve
    show pv_8_r at right 
    with dissolve
    pov "El tiempo voló entre risas y pequeñas burlas hasta que la tarde llegó."
    pov "Fue divertido jugar...." 
    pov "Por un momento, olvidé que ambos peleaban"
    
    SM "Admito que no fue el bostezo que esperaba." 
    SM "Tienes... potencial."
    PV "Ha sido un momento realmente agradable." 
    PV "Hacía mucho que estos pasillos no se sentían tan llenos de vida."

    povH "Aún nos queda algo de energía, ¿no? ¿qué tal un último juego?"

    jump juego_comida