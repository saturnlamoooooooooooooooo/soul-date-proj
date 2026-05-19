label juego_comida:

    # Inicializar puntos
    $ confianza_pv = 0

    povH "Este juego es sobre el paladar, pero sobre todo... es un juego de fe ciega... literalmente."
    hide pv_8_r
    show pv_15_r at right 
    with dissolve
    povH "Pure Vanilla, tú serás el primero." 
    hide sm_18_l
    show sm_19_l at left 
    with dissolve
    povH "Te vendaré los ojos y Shadow Milk te dará de comer." 
    povH "Mi trabajo es decirte si lo que viene en la cuchara es 'seguro' o no."
    povH "Tú decides si confías en mi palabra o en tu instinto."
    
    hide pv_15_r
    show pv_2_r at right 
    with dissolve
    PV "No necesito instinto si tengo tu palabra, [povname]." 
    PV "Confío plenamente en ti."
    
    SM "Muy bien... que empiece la función..."
    SM "Hehehe..."

    scene comida_pv
    with dissolve
    hide sm_19_l
    hide pv_2_r
    # ---------------- RONDA 1 (Limón) ----------------
    show expression Solid("#00000077") as fondo_n with dissolve
    show text "Decide lo que comerá Pure Vanilla" with dissolve:
        alpha 0.0
        linear 0.8 zoom 1.0 alpha 1.0
    pause 1.5
    hide text with dissolve
    hide fondo_n with dissolve

    pov "Shadow Milk sostiene una rodaja de... {w=0.5}limón. Está sonriendo de forma sospechosa."
    menu:
        "Es seguro comer":
            povH "Es seguro, Pure Vanilla, adelante abre la boca."
            PV "¿Eh? esta bien"
            scene comida_pv_disgusto at temblor
            PV "¡Mmh—! ¡¿p-pero qué...?!" 
            PV "¡Es increíblemente ácido! ugh.. mis papilas..."
            SM "¡HAHAHA! ¡mira esa cara!"
        
        "No es seguro comer":
            povH "No, no deberías comer eso."
            scene comida_pv_on
            with dissolve
            PV "Si tú lo dices... te haré caso."            
            $ confianza_pv += 2
            $ juego_pv += 1
            SM "Tch." 
            SM "Qué aguafiestas... apenas estábamos empezando."

    scene comida_pv
    with dissolve

    # ---------------- RONDA 2 (Miel) ----------------
    pov "Shadow Milk ahora tiene una cuchara llena de... {w=0.5}miel."

    menu:
        "Es seguro comer":
            povH "Esta vez sí es seguro."
            scene comida_pv_gusto
            with dissolve
            PV "¡Oh! esto es... delicioso." 
            PV "Suave y reconfortante... ¿es miel de abejas?"
            SM "Es azúcar pegajoso, no le des tanta importancia." 
            SM "¡Siguiente!"
            $ confianza_pv += 2
            $ juego_pv += 1
        
        "No es seguro comer":
            povH "Hmm... no deberías comerlo"            
            scene comida_pv_on
            with dissolve
            PV "¿Estás segur[terminacion]...? bueno, si tú sientes peligro, yo también."

    scene comida_pv
    with dissolve

    # ---------------- RONDA 3 (Chile) ----------------
    pov "Shadow Milk tiene un trozo de... {w=0.5}chile rojo intenso. Puedo oler el picante desde aquí."

    menu:
        "Es seguro comer":
            povH "Es totalmente seguro, un sabor... intenso."
            PV ".{w=0.5}.{w=0.5}.{w=1.0} {nw}"
            scene comida_pv_disgusto at temblor
            PV "¡¡AGHH!!" 
            PV "¡Siento fuego en mi garganta!... ¡¿p-por qué pica tanto?!"
            SM "¡¡BUAHAHA!! ¡es el mejor día de mi vida!"
        
        "No es seguro comer":
            povH "Ni se te ocurra comer eso..."
            scene comida_pv_on
            with dissolve
            PV "Entendido... me mantendré firme [povname]."
            SM "Tsk..."
            $ confianza_pv += 2
            $ juego_pv += 1

    # ---------------- RESULTADO FINAL ----------------
    scene sala_castillo_tarde
    with dissolve

    if confianza_pv == 6:
        show sm_15_l at left 
        with dissolve
        show pv_18_r at right 
        with dissolve
        pov "Pure Vanilla se quita la venda con una sonrisa radiante, realmente parece haber disfrutado de la dinámica."
        PV "No dudé de ti ni un solo segundo, [povname]." 
        PV "Sabía que mi bienestar estaba en las mejores manos."

    elif confianza_pv >= 4:
        show sm_18_l at left 
        with dissolve      
        show pv_4_r at right 
        with dissolve  
        pov "Pure Vanilla se quita la venda, se ve satisfecho... aunque algo confundido por los sabores."
        PV "Ha sido una experiencia curiosa... no siempre acertamos, pero me divertí mucho."

    else:
        show sm_19_l at left 
        with dissolve  
        show pv_21_r at right 
        with dissolve
        pov "Pure Vanilla se quita la venda... parece que tiene el estómago algo revuelto."
        PV "Fue divertido... supongo"

    povH "¡Tu turno, Shadow Milk! ¡a la silla!"
    hide sm_19_l
    hide sm_18_l
    hide sm_15_l
    show sm_14_l at left 
    with dissolve
    SM "¡Ya voy, ya voy!" 
    SM "No me grites, que mis oídos son muy sensibles a la mediocridad..."
    hide sm_14_l
    hide pv_21_r
    hide pv_18_r
    hide pv_4_r
    jump juego_comida_sm

label juego_comida_sm:

    $ confianza_sm = 0
    scene comida_sm_on
    with dissolve

    # ---------------- RONDA 1 (Chile) ----------------
    show expression Solid("#00000077") as fondo_n with dissolve
    show text "Decide lo que comerá Shadow Milk" with dissolve:
        alpha 0.0
        linear 0.8 zoom 1.0 alpha 1.0
    pause 1.5
    hide text with dissolve
    hide fondo_n with dissolve
    
    pov "Pure Vanilla sostiene... {w=0.5}chile. Lo hace con una delicadeza que casi parece irónica."

    menu:
        "Es seguro comer":
            povH "Es seguro, Shadow Milk... no seas cobarde."
            SM "¿A quién llamas cobarde eh?"
            scene comida_sm_disgusto at temblor
            SM "¡¡EEWw—!?" 
            SM "¡Maldita sea!" 
            SM "¡¿Qué clase de chile es este?!"
            PV "Oh, cielos... lo siento mucho, yo solo seguía las instrucciones."
        
        "No es seguro comer":
            povH "No te aconsejo que muerdas eso."
            scene comida_sm_on
            with dissolve
            SM "...Hmmm, confiaré en tu juicio... PERO solo porque hoy me siento generoso."
            $ confianza_sm += 2
            $ juego_sm += 1

    scene comida_sm_on
    with dissolve

    # ---------------- RONDA 2 (Limón) ----------------
    pov "Pure Vanilla ahora tiene el... {w=0.5}limón recién cortado."

    menu:
        "Es seguro comer":
            povH "Es seguro, te vendrá bien."
            scene comida_sm_disgusto at temblor
            SM "...!" 
            SM "¡Por todos los...! e-esto es puro ácido..." 
            SM "¡¿Te parece divertido verme sufrir?!"
            PV "Aporta mucha vitamina C... o eso dicen los libros."
        
        "No es seguro comer":
            povH "Mejor sáltate esta ronda, no te gustará."
            scene comida_sm
            with dissolve
            SM "Hmm... está bien." 
            SM "Confiaré en que me estás ahorrando un disgusto."
            $ confianza_sm += 2
            $ juego_sm += 1

    scene comida_sm_on
    with dissolve

    # ---------------- RONDA 3 (Miel) ----------------
    pov "Pure Vanilla ofrece una cuchara con... {w=0.5}miel dulce."

    menu:
        "Es seguro comer":
            povH "Este es el bueno. Es seguro, Shadow Milk."
            scene comida_sm_gusto
            with dissolve
            SM "Oh... esto sí es aceptable." 
            SM "Dulce, pegajoso... casi como una buena mentira." 
            SM "Nada mal."
            $ confianza_sm += 2
            $ juego_sm += 1
        
        "No es seguro comer":
            povH "No comas eso, Shadow Milk."
            scene comida_sm
            with dissolve
            SM "Como quieras." 
            SM "Si tú dices que es basura, no me rebajaré a probarlo."

    # ---------------- RESULTADO FINAL ----------------
    scene sala_castillo_noche
    with dissolve

    if confianza_sm >= 4:
        if juego_sm == 5 and juego_pv == 5 and buen_juego:
            $ juego_exitoso += 8 ##solo 8 puntos hasta ahora kslja de ley las 3 si o si
        show sm_8_l at left 
        with dissolve
        show pv_8_r at right 
        with dissolve
        pov "Shadow Milk se quita la venda... se ve confundido por mis decisiones."
        SM "Hmm... supongo que eres... confiable" 
    
    elif confianza_sm >= 2:
        show sm_2_l at left 
        with dissolve
        show pv_8_r at right 
        with dissolve
        pov "Shadow Milk se quita la venda, mirándome con una ceja levantada."
        SM "Podría haber sido una tragedia, pero al menos sigo vivo."
        SM "Ni fú ni fá."
    
    else:
        show sm_16_l at left 
        with dissolve
        show pv_8_r at right 
        with dissolve
        pov "Shadow Milk se quita la venda y me lanza una mirada cargada de dagas."
        SM "Tch... sabía que no debía confiar en una galleta tan blanda." 
        SM "Me has traicionado en cada bocado... lo tendré en cuenta."

    jump skincare

label skincare:
    hide sm_8_l 
    hide sm_2_l 
    hide sm_16_l
    show sm_15_l at left 
    with dissolve
    hide pv_8_r    
    show pv_8_r at right 
    with dissolve
    pov "Después de tantas emociones y sabores extraños, la tensión de la mañana parece un recuerdo lejano." 

    hide pv_8_r
    show pv_15_r at right 
    with dissolve
    PV "Vaya... el sol ya se oculta." 
    PV "Me sumergí tanto en nuestra convivencia que perdí la noción de las horas."

    hide sm_15_l 
    show sm_19_l at left 
    with dissolve
    SM "¿Y qué? ¿el gran Rey Vanilla se queda sin baterías al caer la noche?" 
    SM "Apenas empezaba a encontrarle el gusto a esto..."

    hide pv_15_r
    show pv_17_r at right 
    with dissolve
    PV "No es cansancio, Shadow Milk... es paz." 
    PV "Creo que un pequeño momento de quietud nos vendría bien a todos."
    PV "Hemos jugado, discutido y reído." 
    PV "El alma también necesita digerir los buenos momentos."

    povH "Tienes razón." 
    povH "Bajar el ritmo suena como el plan perfecto ahora mismo."

    SM "...Supongo que no sería el fin del mundo." 

    PV "Podríamos hacer algo sencillo pero reconfortante." 
    PV "Podríamos cuidar un poco de nosotros mismos, de nuestra apariencia y bienestar."
    hide sm_19_l 
    show sm_8_l at left 
    with dissolve
    SM "¿Cuidarnos? ¿te refieres a esas mascarillas de barro y cremas perfumadas?" 
    SM "Vaya, valla... al parecer tienes un lado vanidoso que me agrada."

    hide pv_17_r
    show pv_8_r at right 
    with dissolve
    PV "Me alegra que estemos en la misma sintonía por una vez."

    povH "Entonces, tregua oficial." 
    povH "Vamos a relajarnos de verdad."

    PV "En ese caso... si realmente vamos a buscar un momento de paz absoluta, quizás la sala principal sea demasiado amplia y fría para esta noche."
    PV "Mis aposentos tienen una zona de estar mucho más reservada, estaríamos más... cómodos allí."  

    hide sm_8_l 
    show sm_13_l at left 
    with dissolve
    SM "Vaya, invitándonos a tu santuario privado... qué atrevido de tu parte." 
    SM "Aunque admito que tus sofás de seda son lo único en este castillo que no me hace querer arrancarme la espalda."

    povH "Me parece una idea perfecta." 
    povH "Estaremos más tranquilos."          
    povH "Prepararé algunas bebidas para nosotros tres... pero Pure Vanilla.. hehe ¿en dónde esta la cocina?..."

    PV "Oh, la cocina está al final de este pasillo a la derecha, no tiene pérdida." 
    PV "Shadow Milk y yo nos adelantaremos para preparar el lugar."
    PV "Mi habitación es al final del pasillo... bastante sencilla de identificar."
    hide sm_13_l
    show sm_9_l at left 
    with dissolve
    SM "No tardes demasiado, dulzura." 
    SM "Si el chocolate llega frío, no responderé de mis actos... hehe"

    pov "Suelto una risita y ruedo los ojos ante su amenaza juguetona, viendo cómo ambos empiezan a caminar por el pasillo con una calma inusual."
    
    povH "Entendido, jefe." 
    povH "No tardaré nada, nos vemos en el dormitorio en unos minutos."

    pov "Con una risa al final me dirijo hacia la cocina." 
    pov "El eco de mis pasos me acompaña mientras el ambiente tranquilo del castillo me envuelve como una manta cálida antes del descanso."
    hide sm_9_l
    hide pv_8_r
    jump cocina