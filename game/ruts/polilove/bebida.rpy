
# ================== DEFINICIÓN DE IMÁGENES ==================
image extra = "extra.webp"
image jugo_arandanos = "jugo_arandanos.webp"
default pesadilla_picante_pv = False
default pesadilla_picante_sm = False
default ambos = 0
default ambos_ok = False

# ================== SCREEN BOTÓN SECRETO ==================
screen boton_secreto():
    imagebutton:
        idle "puerta.webp"
        hover "puerta.webp"
        xpos 0.4465
        ypos 0.176
        action Jump("extra_bebida")

# ================== COCINA ==================
label cocina:
    scene cocina_a
    with dissolve

    pov "La cocina real está sumida en un silencio acogedor..."
    pov "El aire aquí es denso y cálido, cargado con un aroma a hierbas secas y el rastro dulce de la repostería del día."
    povH "Muy bien... veamos qué puedo preparar para que esta tregua no se enfríe."

    $ extra_descubierto = False
    show screen boton_secreto

    pov "Reviso los estantes de madera pulida." 
    pov "Hay ingredientes suficientes para preparar algo reconfortante que ayude a suavizar las asperezas de hoy."
    pov "¿Qué bebida debería preparar para llevarles al dormitorio?..."

    menu:

        "Leche con chocolate":
            hide screen boton_secreto
            jump leche_chocolate

        "Limonada fresca":
            if buen_juego:
                $ juego_exitoso += 1 ### acumulas 9 puntos con lo anterior   /// o acumula solo 1
            hide screen boton_secreto
            jump limonada

        "Té de manzanilla":
            hide screen boton_secreto
            jump te_manzanilla

# ================== OPCIONES NORMALES ==================

label leche_chocolate:
    pov "Tomo una pequeña olla de cobre y vierto la leche con cuidado, dejando que empiece a humear."
    pov "Agrego el chocolate puro, revolviendo con parsimonia hasta que la mezcla se vuelve espesa y brillante."
    povH "Clásico... dulce... el abrazo perfecto para una noche como esta."

    $ bebida = "chocolate"
    jump pijamada

label limonada:
    pov "Selecciono un par de limones de piel fina y extraigo su jugo, llenando la cocina de una fragancia cítrica y vibrante."
    pov "Añado agua de manantial y una pizca de azúcar, agitando la jarra hasta que el equilibrio entre lo ácido y lo dulce es perfecto."
    povH "Refrescante y ligera... ideal para despejar la mente después de tanto caos."

    $ bebida = "limonada"
    jump pijamada

label te_manzanilla:
    pov "Dejo caer las flores secas de manzanilla en el agua hirviendo, observando cómo el líquido se tiñe de un dorado pálido."
    pov "Un aroma herbáceo y sedante comienza a flotar en el aire, invitando al descanso inmediato."
    povH "Esto es justo lo que necesitamos para dejar de preocuparnos por un rato."

    $ bebida = "te"
    jump pijamada



label extra_bebida:
    hide screen boton_secreto
    scene cocina_b
    with dissolve
    $ extra_descubierto = True

    pov "¿Hm? ¿qué habrá aquí?"
    pov "Al abrir ligeramente el anaquel, descubro algo que estaba guardado quien sabe por cuanto tiempo."

    scene anaquel_a
    with dissolve

    povH "¿Jugo de arándanos...? {size=35}receta de... Holly Berry...{/size} hmmm... quién será..."
    pov "La botella es antigua y el sello parece intacto." 
    pov "No recuerdo haber visto este color tan intenso en las alacenas principales."

    menu:
        "Servir el jugo de arándanos":
            $ juego_exitoso += 2  ##  asi sea q haya jugado bien o mal se activa, acumula solo 2  /// acumula  10
            scene anaquel_b
            with dissolve
            pov "Hay algo magnético en ese tono púrpura profundo." 
            pov "Sin pensarlo mucho más, decido que esta será la sorpresa de la noche."
            pov "El líquido cae en las copas con una densidad sedosa."
            povH "Tiene un aroma silvestre..."
            pov "Es hora de regresar a la habitación"

            $ bebida = "arandanos"
            jump pijamada

############-------------------------------------------------------------------------------------------------------------------------

label pijamada:
    scene dormitorio_pv_a
    with dissolve

    pov "Entro en los aposentos con la bandeja, pero me detengo en seco al ver la escena frente a mí." 
    pov "Una lámpara apenas iluminaba la habitación de Pure Vanilla y..."
    pov "Shadow Milk está desparramado sobre un sillón de seda, con una espesa mascarilla verde cubriéndole el rostro y dos rodajas de pepino sobre los ojos."
    pov "A su lado, Pure Vanilla está sentado con una postura mucho más digna, pero lleva puesta una banda elástica para retirar el cabello de su cara." 
    pov "Tiene la piel recién lavada y reluciente, mientras sostiene una toalla pequeña en la mano."
    PV "Ah, llegaste justo a tiempo, [povname]." 
    PV "Estábamos aprovechando para eliminar las impurezas de este largo día, por favor toma asiento."
    povH "O-ok... pero... es que..."
    povH "Se ven... jajaja"

    SM "¿HMM?"
    SM "¿De quién te estas riendo? cuentame el chiste que yo también me quiero reir..."
    SM "No te quedes ahí pasmad[terminacion], lo que trajiste no se va a servir solo... y ten cuidado, no quiero que el vapor arruine mi tratamiento."

    povH "Lo siento... aquí les traje bebidas para acompañar"

    PV "Muchas gracias [povname], en un momento vamos"

    pov "Ambos se veían tan... relajados, me alegra poder llegar hasta aquí con ellos..."
    pov "Dejo la bandeja a un lado, tratando de no reír ante la imagen tan doméstica de ambos mientras me unía a ellos."
    pov "Los minutos transcurren y el cuidado de nosotros mismos terminó mejor de lo esperado... siento mi rostro fresco"

    scene dormitorio_pv_b
    with dissolve

    show sm_18_l at left 
    with dissolve
    show pv_8_r at right 
    with dissolve
    PV "Que bien se siente el rostro limpio y fresco ¿no?"
    hide sm_18_l
    show sm_14_l at left 
    with dissolve
    SM "Ehh pero si tú solo te lavaste la cara, al menos yo me tomo mi tiempo."

    povH "Bueno, fue agradable de todas formas... ¿quieren beber algo?"
    hide sm_14_l
    show sm_15_l at left 
    with dissolve

    hide pv_8_r
    show pv_18_r at right 
    with dissolve
    PV "Por su puesto"
    SM "Ya era hora..."
    

    ##la eleccion de las bebidas anteriores 
    if bebida == "arandanos":
        jump borrachos

    if bebida == "chocolate" or bebida == "te":
        pov "Con una sonrisa les serví a ambos primero, esperando que la bebida que escogí les guste mucho"
        hide sm_15_l    
        show sm_13_l at left 
        with dissolve    
        SM "Hmph... nada mal, dulzura." 
        SM "Al menos sabes cómo calmar a una bestia." 
        PV "Realmente... me siento muy en paz." 
        PV "Gracias por cuidar de nosotros [povname]."
        hide sm_13_l 
        show sm_9_l at left 
        with dissolve
        hide pv_18_r
        show pv_8_r at right 
        with dissolve        
        pov "Pasamos un largo rato conversando tranquilamente sobre temas triviales, no sabía lo interesante que eran ellos" 
        pov "El sueño nos vence a todos allí mismo, compartiendo el mismo refugio entre almohadones y ligeras risas."
        jump final_noche

    elif bebida == "limonada":
        pov "Con una sonrisa les serví a ambos primero, esperando que la bebida que escogí les guste mucho"
        hide sm_15_l   
        show sm_9_l at left 
        with dissolve     
        hide pv_18_r
        show pv_8_r at right 
        with dissolve      
        pov "La limonada nos mantiene despejados y activos." 
        pov "La charla es animada y llena de energía." 
        if juego_exitoso == 9:   ######### si es 9
            jump verdad_reto
        jump final_noche      ####### si es 0  // si es 1


label final_noche:
    hide sm_13_l
    hide sm_9_l
    show sm_9_l at left 
    with dissolve


    pov "Conversamos durante horas hasta que la luna alcanza su punto más alto y decidimos descansar por fin, con los rostros frescos y el ánimo relajado."

    hide pv_8_r
    show pv_17_r at right 
    with dissolve    
    PV "Es hora de irnos a dormir, ya casi es media noche"
    povH "Tienes razón... buenas noches a ambos"

    hide sm_9_l 
    show sm_8_l at left 
    with dissolve
    SM "¿Se les olvida alguien o que? ¿¿HOLA?? yo no tengo habitación"

    hide pv_17_r
    show pv_15_r at right 
    with dissolve
    PV "Oh lo siento, tengo otra habitación de huéspedes, dejame guiarte Shadow Milk"

    hide sm_8_l 
    show sm_4_l at left 
    with dissolve
    SM "Aja... espero que sea de primera clase..."

    PV "Hehehe... es adecuada y cómoda, no te preocupes por eso Shadow Milk"
    hide sm_4_l
    hide pv_15_r
    scene pasillo_noche
    with dissolve
    pov "Los tres salimos de la habitación y nos despedimos en el pasillo, tomé mi camino a mi propia habitación"
    scene dormitorio_noche_sinojo
    with dissolve
    pov "(Que día...)"
    pov "(No fue nada desagradable...)"
    pov "Me recosté entre las suaves sábanas con mis párpados pesando cada vez más..."

    scene fondonegro
    with dissolve

    pov "El sueño me sucumbió con rápidez... después de todo hoy fue un día muy agitado..."

    if picante_pv:
        $ ambos += 1
        $ pesadilla_picante_pv = True
        pov "Hmm..."
        pov ".{w=0.5}.{w=0.5}.{w=1.0} {nw}"
        scene pv_picante_c
        with dissolve
        voice "audio/voz_pv/pv_picante_d.ogg" 
        PV "{size=35}Haces que mi cuerpo... queme{/size}"
        scene pv_picante_e
        with dissolve
        voice "audio/voz_pv/pv_picante_e.ogg"
        PV "{size=35}¿Comprendes cariño?... te necesito.... a ti{/size}"


        scene fondonegro
        with dissolve
        pov ".{w=0.5}.{w=0.5}.{w=1.0} {nw}"

    if picante_sm:
        $ ambos += 1
        $ pesadilla_picante_sm = True
        pov "No... no dejo de pensar en..."
        if femenino:
            scene cintura_f 
            with dissolve
        if masculino:
            scene cintura_m 
            with dissolve
        voice "audio/voz_sm/sm_picante_g.ogg" 
        SM "Puedo hacerlo más fuerte si quiero... pero no estamos del todo solos, ¿cierto?"
        scene armario_g
        with dissolve
        voice "audio/voz_sm/sm_picante_j.ogg" 
        SM "Ya imagino las caras que me vas a dedicar cuando yo... bueno... cuando decida cruzar todos los límites..."
        scene fondonegro
        with dissolve
        pov ".{w=0.5}.{w=0.5}.{w=1.0} {nw}"
    
    if pesadilla_picante_pv or pesadilla_picante_sm:
        if ambos == 2:
            $ pesadilla_picante_sm = False
            $ pesadilla_picante_pv = False
            $ ambos_ok = True
        jump no_fin
    
    pov "(Mañana será otro día...)"

    scene fondonegro
    with dissolve
    stop music fadeout 0.5
    pause 1.0
    centered "{size=60}{color=#8B0000}.{w=0.5}.{w=0.5}.{w=1.0} {nw}{/color}{/size}"
    pause 1.0

    
    jump creditos




