default borracho = False  ###para el futuro xdd

label borrachos:
    $ borracho = True
    pov "Con una sonrisa les serví a ambos primero, esperando que la bebida que hayé les guste mucho"
    hide sm_15_l 
    with dissolve   
    hide pv_18_r
    with dissolve

    pov "Ni si quiera se detuvieron a olerlo, simplemente lo tomaron con tanta confianza"
    pov "No pasó mucho tiempo antes de que el jugo de arándanos empezara a hacer efecto extraños..."
    pov "El dormitorio seguía igual de silencioso... pero ellos definitivamente ya no eran los mismos de hace una hora."

    show pv_12_r at right
    with dissolve

    PV "{cps=11}¿S-siempre ha estado...{/cps}{w=0.4} {cps=18}g-girando{/cps}{w=0.3} {cps=11}a-..así el techo?{/cps}"
    show sm_24_l at left
    with dissolve
    SM "{cps=13}Si lo está..{/cps}{w=0.2} {cps=11}el..el qué...?{/cps}{w=0.3} {cps=12}n-no es culpa mía..{/cps}"
    SM "{cps=12}Yo no...{/cps}{w=0.2} {cps=10}no..{/cps}{w=0.2} {cps=9}noooo he tocado naaada...{/cps}"

    pov "Pure Vanilla entrecerró los ojos, mirando alrededor como si las paredes se movieran."

    PV "{cps=10}Tooodo se siente...{/cps}{w=0.3} {cps=12}más lento...{/cps}{w=0.2} {cps=14}hehe...{/cps}{w=0.3} {cps=11}como si estuviéramos..{/cps}{w=0.3} {cps=10}umhm.....{/cps}{w=0.2} {cps=9}flo..flotaaaando{/cps}"

    pov "Me cruzo de brazos suspirando... no tenía idea de que un simple jugo podría ser alcohol..."
    povH "Ok... ya suficiente... ambos a dormir."
    hide pv_12_r
    show pv_11_r at right 
    with dissolve
    PV "{cps=11}Mmm......{/cps}{w=0.3} {cps=10}no quiero...{/cps}{w=0.2} {cps=9}el techo es interesante…{/cps}"

    
    SM "{cps=12}Ajaa..{/cps}{w=0.3} {cps=10}estoy.....{/cps}{w=0.2} {cps=9}ocupado..{/cps}"

    povH "¿Ocupado?... ¿haciendo qué?"

    SM "{cps=11}....{/cps}{w=0.4} {cps=12}pensando..{/cps}{w=0.3} {cps=10}mucho.....{/cps}"

    PV "{cps=10}Pensar es.....{/cps}{w=0.3} {cps=9}difícil..{/cps}"

    pov "Bien... esto no iba a ser fácil para mi, necesito que duerman antes de que suceda algun desastre"
    pov "Me acerco y tomo suavemente a Pure Vanilla del brazo, intentando guiarlo."
    povH "Vamos... haz un esfuerzo por caminar un poco Pure Vanilla"

    hide pv_11_r
    show pv_13_r at right 
    with dissolve
    PV "{cps=11}¿Hm…?{/cps}{w=0.3} {cps=10}oh…{/cps}{w=0.2} {cps=9}esta bien{/cps}"

    pov "Obedeció sin resistencia... pero se apoya completamente en mí"
    pov "No le tome importancia e intento hacer lo mismo con Shadow Milk."

    povH "Tú también... vamos ya"

    if juego_exitoso == 2:   #### solo 2 
        jump polilove

    if juego_exitoso == 10 and comodin_pv and comodin_sm:
        jump verdad_reto_picante  ### oh... jeje esto ya es irreal JASKD quien coño consigue todo eso 0.0
    

label polilove:
    hide sm_24_l
    show sm_23_l at left 
    with dissolve
    SM "{cps=12}No...{/cps}{w=0.3} {cps=10}estoy bien aquí..{/cps}"

    povH "No lo estás Shadow Milk.. puedes recostarte en el sillón mientras llevo a Pure Vanilla a su cama..."

    SM "{cps=11}¿Eh..?{/cps}"

    pov "Al final logro acercarme también con esfuerzo logró sostener los brazos de ambos"
    pov "Intento guiarlos por la habitación pero..."
    hide pv_13_r
    show pv_12_r at right 
    with dissolve
    PV "{cps=10}e-esper..!{/cps}{w=0.3} {cps=9}el suelo....{/cps}{w=0.2} {cps=11}se movió...{/cps}"

    SM "{cps=11}Lo sabía!{/cps}{w=0.3} {cps=10}eees una conspiración..!¿{/cps}"

    povH "Basta chicos..."
    extend "el suelo no se mueve—?¡{nw}"

    hide pv_12_r
    hide sm_23_l
    play sound "audio/golpe_suave.ogg"
    scene fondonegro at temblor
    pause 1.0

    pov "De repente, ambos se tambalean al mismo tiempo haciendome caer..."

    if femenino:
        scene poli_f
        with dissolve
        pause
    if masculino:
        scene poli_m
        with dissolve
        pause
    pov "Terminamos cayendo los tres al suelo."
    pov "Mi espalda queda apoyada contra la cama, apenas logro reaccionar."

    PV "{cps=9}suave.....{/cps}"

    SM "{cps=12}Hmmmm..{/cps}{w=0.3} {cps=10}aceptable...{/cps}"

    pov "Antes de que pueda decir algo más... Pure Vanilla se acomoda... apoyando su cabeza en mis piernas."

    PV "{cps=10}..mmm....{/cps}{w=0.3} {cps=9}cómodo...{/cps}"

    povH "¿Eh?"
    pov "Y Shadow Milk... hace exactamente lo mismo del otro lado."

    SM "{cps=11}...{/cps}{w=0.3} {cps=10}no me quejo... paaara nada{/cps}"

    pov "Me quedé completamente inmóvil..."
    povH ".{w=0.5}.{w=0.5}.{w=1.0} ¿en serio?"

    PV "{cps=10}[povname]......{/cps}{w=0.3} {cps=9}eres..{/cps}{w=0.2} {cps=11}muy....{/cps}{w=0.2} {cps=10}cálid[terminacion]~{/cps}"

    SM "{cps=10}funcionas...{/cps}{w=0.2} {cps=9}como almohada~{/cps}"

    pov "No puedo creer esto... intento moverme un poco, pero simplemente no me dejan"

    PV "{cps=10}N-nooo te muevas.....{/cps}{w=0.3} {cps=9}el techo...{/cps}{w=0.2} {cps=11}se enojará.....{/cps}"

    SM "{cps=11}Cállate... y{/cps}{w=0.3} {cps=10} respeta..{/cps}{w=0.2} {cps=9}al techo...{/cps}"

    povH "{cps=8}Claro...{/cps} "
    extend "me rindo."

    pov "Suspiro, dejando caer la cabeza hacia atrás contra la cama búscando un poco de comodidad al menos."
    pov "Ambos siguen murmurando cosas sin mucho sentido...."
    pov "Poco a poco... sus voces se vuelven más bajas y más lentas, hasta que finalmente se quedan en silencio."

    SM ".{w=0.5}.{w=0.5}.{w=1.0} {nw}"
    PV ".{w=0.5}.{w=0.5}.{w=1.0} {nw}"

    pov "Se durmieron al fin"

    pov "Miro hacia abajo ambos que estaban completamente relajados sobre mis piernas..."

    pov "(Que necios...)"

    pov "Pero no puedo evitar sonreír un poco... me quedé ahí atrapa[terminacion], pero ya no me importa mucho en realidad"
    pov "... supongo que esto también cuenta como dormir."
    pov "Suavemente acaricié el cabello de ambos, para darles más comodidad... duermen cómo un par de niños..."

    povH "{size=35}{cps=8}Buenas noches~...{/cps}{/size}"
    $ persistent.finales.append("poli_1")

    scene fondonegro
    with dissolve
    stop music fadeout 0.5

    jump creditos