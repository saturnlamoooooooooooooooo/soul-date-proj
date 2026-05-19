
label despertar_pv:
    pov "Sentí las suaves sábanas y una manta sobre mí, arropandome con cariño..."
    pause 1.5
    stop music fadeout 1.0
    play music "audio/fondo.ogg" volume 0.5 fadein 1.0 loop
    scene dormitorio
    with dissolve
    pause 0.5
    show expression Solid("#00000077") as fondo_n with dissolve
    show text "|     Día 2     |" with dissolve:
        alpha 0.0
        linear 0.8 zoom 1.0 alpha 1.0
    pause 1.5
    hide text with dissolve
    hide fondo_n with dissolve

    pov "La luz del sol se filtraba suavemente por la ventana, haciendo que abriera los ojos poco a poco, aún algo adormilad[terminacion] y sin entender del todo dónde estaba."
    pov "(¿Eh...?)"
    pov "Estaba en mi dormitorio, con todo en su lugar, como si nada fuera diferente."

    pov "Me incorporé lentamente, tratando de recordar cómo había llegado hasta ahí, pero mis pensamientos seguían algo dispersos."
    pov "(Lo último que recuerdo es la biblioteca, el silencio... y estar sentad[terminacion] a su lado.)"
    pov "(¿Me trajo él... hasta aquí?)"

    pov "Un leve calor subió a mis mejillas al pensarlo, haciendo que desviara la mirada por un momento."
    pov "(No debería pensar tanto en eso, no tiene sentido darle tantas vueltas.)"

    pov "Me levanté de la cama y me acerqué a la puerta, aún con esa sensación persistente en el pecho que no terminaba de desaparecer."

    if comodin_pv:
        jump salida_pv_romantico
    else:
        jump salida_pv_normal



label salida_pv_romantico:

    scene pasillo
    with dissolve

    pov "Al abrir la puerta, me detuve en seco al encontrar a alguien justo al otro lado, como si hubiera estado ahí desde antes de que despertara."

    show pv_17 
    with dissolve
    PV "Oh... despertaste, me alegra ver que pudiste descansar un poco mejor."

    pov "(¿Él estaba esperándome aquí todo este tiempo...?)"
    povH "P-Pure Vanilla..."

    pov "Se encontraba frente a mi puerta con una postura tranquila, pero su expresión no era del todo la misma de siempre, había un leve nerviosismo que no lograba ocultar."

    PV "Anoche te quedaste dormid[terminacion] en la biblioteca, y pensé que sería mejor traerte hasta aquí para que pudieras descansar sin interrupciones."

    pov "(Así que realmente fue él quien me trajo...)"
    povH "Lo siento, no era mi intención quedarme dormid[terminacion] así, debí haber sido más cuidados[terminacion]."
    hide pv_17 
    show pv_15 
    with dissolve
    PV "No tienes que disculparte por eso, parecías tranquil[terminacion] y preferí no despertarte, a veces descansar así es más importante que cualquier otra cosa."

    pov "(...¿se quedó conmigo mientras dormía o solo me dejó aquí?)"
    povH "Gracias... por traerme hasta mi habitación, de verdad."
    hide pv_15
    show pv_8 
    with dissolve
    PV "No fue ninguna molestia, al contrario, me alegra haber podido ayudarte de esa forma sin causarte incomodidad."

    PV "Si te sientes mejor ahora, podríamos salir un momento al campo, el clima es agradable hoy y... me gustaría pasar un poco más de tiempo contigo."

    povH "Claro, me gustaría eso, suena bien salir un rato."

    pov "Caminamos juntos hacia el campo del reino, con un silencio tranquilo entre ambos y una sensación ligera que no estaba antes."

    hide pv_8 
    with dissolve

    scene campo
    with dissolve

    jump fin_escena_pv



label salida_pv_normal:

    scene pasillo
    with dissolve

    pov "Salí del dormitorio y el pasillo estaba en silencio, sin rastro de nadie cerca, como si todos ya hubieran empezado el día hace rato."

    pov "(Supongo que todos ya están ocupados, o quizá simplemente soy el último en salir.)"

    pov "Caminé sin un destino claro, dejando que mis pasos me guiaran mientras intentaba despejar mi mente de todo lo que había pasado."

    scene campo
    with dissolve

    pov "Sin darme cuenta, terminé en el campo del reino, donde el viento soplaba suavemente y movía la hierba bajo la luz del sol."

    pov "(Es tranquilo aquí, no hay ruido, no hay presión... solo espacio para pensar.)"

    pov "Respiré hondo, dejando que esa calma me envolviera poco a poco, como si fuera suficiente por ahora."
    pov "(Quizá debería quedarme aquí un rato, no tengo prisa por volver al castillo.)"
    pov "A lo lejos pude ver a Pure Vanilla caminando hacia mí, con una sonrisa tranquila en su rostro, como si hubiera estado esperando que llegara."

    show pv_8 
    with dissolve
    PV "¿Dormiste bien [povname]?"

    povH "Sí... gracias a ti, me sentí mucho mejor después de descansar un poco."

    PV "Me alegra escuchar eso, a veces es importante tomarse un momento para cuidar de uno mismo, incluso si eso significa quedarse dormid[terminacion]... hasta tarde..."
    pov "(¿EH?... pues no sé que hora es, pero no creo que haya sido tan tarde... aunque supongo que para él sí lo fue.)"
    PV "Si quieres, podríamos quedarnos aquí un rato, disfrutar del clima y la tranquilidad... no tenemos que hacer nada en particular."
    povH "Me encantaría eso, suena perfecto."
    pov "Pasamos un rato en silencio, simplemente disfrutando del momento, sin necesidad de hablar o hacer algo específico."
    hide pv_8 
    with dissolve
    jump fin_escena_pv


label fin_escena_pv:
    pov "El campo se extendía ante nosotros, cubierto de un verde suave que se movía lentamente con la brisa."
    pov "Algunas ovejas descansaban tranquilamente, mientras otras caminaban sin prisa, ajenas a todo."
    pov "Por un momento... simplemente caminamos, uno al lado del otro, dejando que el silencio hablara por sí solo."
    show pv_1 
    with dissolve
    PV "Es un lugar tranquilo... me gusta venir aquí cuando necesito despejar la mente."

    povH "Se siente... muy pacífico." 
    povH "Gracias por traerme."


    PV "Me alegra que lo sientas así... quería compartir este lugar contigo."

    pov "Sus palabras fueron suaves, pero lograron hacer que mi corazón se sintiera un poco más ligero."
    pov "Una de las ovejas se acercó lentamente, observándonos con curiosidad."

    PV "Puedes tocarla, si quieres... son muy dóciles."

    pov "Dudé un instante, mirando a la pequeña oveja que ahora estaba lo suficientemente cerca."

    povH "¿De verdad no se asustará?"

    PV "No, mientras seas suave... estará bien."

    pov "Con cuidado, extendí mi mano, rozando suavemente su lana."
    pov "Era cálida... y sorprendentemente reconfortante."
    pov "(Se siente... bien.)"

    pov "Cuando levanté la mirada, me encontré con los ojos de Pure Vanilla observándome con una leve sonrisa."

    hide pv_1 
    show pv_2
    with dissolve
    PV "Lo hiciste muy bien."

    pov "No supe exactamente por qué, pero esas simples palabras hicieron que apartara la mirada con una pequeña sonrisa."
    hide pv_2 
    with dissolve
    pov "Nos quedamos ahí un momento más, rodeados por la tranquilidad del campo... y una cercanía que no necesitaba explicarse."
    pov "El viento soplaba con suavidad, pero algo en el ambiente cambió de repente, como si una presencia ajena hubiera irrumpido sin previo aviso."
    pov "Una voz rompió el silencio con una calma que no coincidía con lo que se sentía en el aire."

    SM "Vaya... qué escena tan tranquila, casi parece un momento que no debería ser interrumpido~"

    show sm_18_l at left 
    with dissolve
    show pv_20_r at right 
    with dissolve
    pov "Giré rápidamente hacia la voz, sintiendo cómo la calma de hace un momento desaparecía por completo."

    PV "...Shadow Milk?"
    PV "...¿Tú... realmente eres tú?"

    pov "La voz de Pure Vanilla cambió por completo, ya no era tranquila ni suave, ahora había sorpresa... y algo más difícil de ignorar."

    PV "Pensé que... no importa, eso ya no es relevante ahora."

    pov "Por un segundo su mirada dudó, pero enseguida dio un paso al frente, colocándose ligeramente delante de mí sin apartar la vista de él."

    PV "[povname] porfavor aléjate de él... es peligroso"

    SM "¿Hm?"
    SM "Qué recibimiento tan frío después de tanto tiempo, esperaba algo un poco más... cálido"
    if picante_pv:
        hide sm_18_l
        show sm_19_l at left 
        with dissolve
        SM "¿O es que se te terminó tu lado picante?... ya sabes... anoche te pasaste un poco con... tu invitad[terminacion]"
        SM "Si seguía viendo poco más, te juro que me arrancaba los ojos... hehe" 
        SM "Supongo que te detuviste porque... me notaste ¿verdad?"

        pov "(¿¡De qué demonios está hablando!?... ¿anoche? ¿¡no fue un sueño mío!?)"
        hide pv_20_r
        show pv_19_r at right 
        with dissolve
        PV ".{w=0.5}.{w=0.5}.{w=1.0} {nw}"
        povH "Pure Vanilla... ¿de qué esta hablando?... ¿qué pasó anoche?..."

        PV "Y-yo... te lo explicaré después, no es algo que pueda decir ahora... por favor, solo aléjate de él."

        SM "HAHAHA ¿quieres saberlo? ¿te interesa el chisme?"
        SM "Pure Vanilla... la galleta más pura y dulce del reino... pero anoche... ¡oh, anoche fue algo diferente!"
        SM "Parece que alguien se dejó llevar un poco más de lo esperado."
        SM "¿No es así Nilly?"

        pov "(¿Nilly?...)"
    else:


        pov "(Este es... Shadow Milk, no hay duda, pero su presencia se siente diferente a como lo imaginaba.)"

        SM "Aunque debo admitir algo, no esperaba encontrarte así, tan tranquilo... y con compañía."

        hide pv_20_r
        show pv_3_r at right 
        with dissolve
        PV "No deberías estar aquí..."

        hide sm_18_l
        show sm_8_l at left 
        with dissolve
        SM "¿Oh?"
        SM "Ahora entiendo... así que esto es lo que logra distraerte lo suficiente como para no notar mi presencia."

        PV "No es asunto tuyo, no tienes derecho a involucrarte."

        hide sm_8_l
        show sm_8_l at left 
        with dissolve
        SM "Al contrario, ahora es lo único interesante aquí, y sabes que no puedo ignorar algo así~"

        PV "No permitiré que nadie más salga herido, especialmente alguien que confió en mí."

        hide sm_8_l 
        show sm_14_l at left 
        with dissolve
        SM "Ush... siempre tan protector, siempre intentando salvar a todos sin excepción, aunque esta vez se siente diferente."
        SM "Dime, ¿qué tiene [pronombre] de especial para que reacciones así?"

    hide pv_19_r
    hide pv_3_r
    show pv_3_r at right 
    with dissolve
    PV "Basta."
    hide sm_14_l
    hide sm_19_l
    show sm_18_l at left 
    with dissolve
    SM "¿Te molesta?"
    SM "Eso es interesante, no sueles reaccionar así de rápido."

    PV "No te acerques más Shadow Milk..."

    SM "Hey, Heeey... tranquilo no vine a pelear... al menos no todavía, sería aburrido hacerlo tan pronto."

    pov "Sus ojos no se apartaban de mí, como si analizara cada reacción que pudiera tener."

    SM "Dime, ¿de verdad quieres quedarte de ese lado, siguiendo a alguien tan... predecible?"

    pov "(...¿A qué se refiere exactamente?)"

    SM "Siempre tan correcto, tan serio, tan aferrado a lo que cree correcto... debe ser agotador vivir así todo el tiempo."

    PV "No le dirigas ni una palabra más...."

    hide sm_18_l
    show sm_9_l at left
    with dissolve
    SM "¿Ves? ni siquiera te deja decidir por ti mism[terminacion], siempre interviniendo antes de que puedas pensar."

    PV "Está intentando manipularte, no escuches nada de lo que diga."

    SM "¿Manipular?"
    SM "Yo solo estoy siendo honesto, algo que no todos pueden decir con tanta facilidad~"

    PV "Cállat-{w=0.2}...{nw}"
    PV "ugh.... guarda silencio!..."

    SM "Oh, vamos... perder la calma tan rápido no es propio de ti, esperaba un poco más de control."

    PV "No tienes derecho a hablar de cosas que no entiendes."
    jump campo


