



label escape:
    hide sm_19
    hide sm_10  
    show sm_4
    with dissolve
    SM "Cambiando de tema... ese broche tuyo está empezando a darme un dolor de cabeza." 
    SM "Podría traerme problemas que no pedí."
    
    povH "¿Problemas?" 
    povH "¿Cómo un simple adorno podría causarle problemas a alguien como tú?"

    SM "Digamos que ciertos objetos mágicos tienen la mala costumbre de susurrar... pequeños mensajes, señales o pistas que viajan por el aire como polen."

    hide sm_4
    show sm_7
    with dissolve
    SM "Y detesto, simplemente odio, cuando alguien intenta escuchar mis conversaciones privadas sin haber sido invitado."
    SM "Debemos cambiar de escenario antes de que el público no deseado sintonice la señal."

    povH "No entiendo ni una palabra de lo que dices... hablas como si todo fuera un juego."

    SM "No tienes que entender dulzura, solo sígueme y trata de no tropezar con tus propios pies."

    povH "No puedo confiar en ti." 
    povH "Ni siquiera sé quién eres REALMENTE tras esa máscara de teatro."

    if rapto_sm:
        SM "¿Quién pregunta?" 
        SM "No necesitas saberlo porque YA ALGUIEN abrió su boca y te habló de mi ¿no?"
        SM "No perdamos más mi tiempo y entra ya, necesito aire fresco..."
    else:

        hide sm_7
        show sm_9
        with dissolve
        SM "¡Oh, pero si ya te lo confesé!" 
        SM "Soy un artista, el más grande que verán esos ojos tuyos."
        SM "Y un verdadero artista sabe exactamente cuándo es el momento de cambiar el decorado. ¡Observa!"

    hide sm_9
    hide sm_7  ##########portal

    scene portal
    with fade
    pause 0.5

    play sound "audio/portal.ogg" volume 0.5
    pause 2.5
    stop sound
    pov "(!¿Qué demonios es eso?)"
    pov "(¡El aire parece rasgarse como si fuera tela vieja... esa oscuridad me da escalofríos.)"
    povH "Eso... no parece seguro en absoluto." 
    povH "Se siente como si fuera a devorarme."

    show sm_15 at right
    with dissolve
    SM "Relájate, ni siquiera te estoy tocando para obligarte a entrar." 
    hide sm_15
    show sm_14 at right
    with dissolve
    SM "Ya quedó claro que a tu pequeño amuleto no le gusta que mis manos se acerquen demasiado."
    

    hide sm_14
    show sm_15 at right
    with dissolve
    povH "¿Es una especie de trampa?" 
    povH "¿Me vas a encerrar en otro lugar peor?"

    SM "Mmm... no, es un portal, ¿acaso no aprecias la técnica? Hehe." 
    SM "Además, esta es la única salida disponible de este teatro." 
    SM "A menos que prefieras quedarte aquí hasta que te conviertas en polvo de galleta."

    pov "(No tengo otra opción... tengo que arriesgarme.)"

    stop music fadeout 1.0

    scene campo
    hide sm_15
    with fade
    show sm_18
    with dissolve
    play music "audio/fondo.ogg" volume 0.5 fadein 1
    pov "La sensación de caída desaparece de golpe." 
    pov "Ahora el viento golpea suavemente mi rostro... y ese olor... huele a tierra y pasto."

    povH "¿Dónde estamos?" 
    povH "Este lugar me resulta familiar..."

    SM "En un campo bastante ordinario del Reino de Vanilla." 
    SM "Un escenario común para galletas comunes."
    SM "Tranquilo, silencioso... y terriblemente poco interesante a simple vista." 
    SM "Pero a veces, los lugares más simples son los más adecuados para las escenas más importantes."

    povH "¿Escenas? ¿sigues con eso? esto no es una obra, es mi vida."

    SM "¡Claro!" 
    SM "Las mejores historias siempre necesitan el escenario adecuado para que los personajes revelen su verdadera naturaleza."

    if contar_historia:

        hide sm_18
        show sm_19
        with dissolve
        SM "Además, ya que decidiste abrirme un poco tu corazoncito y confiar en mí... creo que te has ganado el derecho de ver cómo continúa esta pequeña obra."

        povH "No me gusta nada cómo hablas de esto... como si nuestras vidas fueran solo un espectáculo para tu entretenimiento."

        SM "Oh, pero dulzura... es que lo son, al menos la tuya eh... yo soy el protagonista y eso me da cierta ventaja."

        pov "A lo lejos, el sonido de pasos apresurados rompe la calma del campo." 
        pov "Una figura corre desesperadamente entre las colinas, agitando su capa dorada con cada zancada."
        pov "Shadow Milk es el primero en notarlo..."

        SM "...Ah vaya, vaya."
        SM "Justo a tiempo..."

        pov "Antes de que pudiera reaccionar, siento unas manos sujetarme por los hombros y voltearme con una brusquedad que delata puro pánico."

        hide sm_19
        show sm_19_l at left
        with dissolve
        show pv_23_r at right 
        with dissolve
        PV "¡Ahí estás! ¡gracias al cielo!"
        PV "Te estuve buscando por todo el castillo desde el primer rayo de luz... estaba desesperado por encontrarte."
        PV "Cuando fui a despertarte, tu habitación estaba vacía y la cama fría... temí lo peor."
        PV "Pensé que tal vez habías salido a caminar, pero nadie te había visto... nadie sabía nada."
        PV "Han pasado horas desde que desapareciste... y la preocupación se convirtió en terror."

        povH "¿Horas? pero si yo solo estuve un momento en..."
        
        pause 0.5
        pov "(¡¿He pasado toda la noche entera con Shadow Milk?!)" 
        pov "(El tiempo en su castillo... no funciona como aquí.)"
        pause 0.5

        show expression Solid("#00000077") as fondo_n with dissolve
        show text "|     Día 2     |" with dissolve:
            alpha 0.0
            linear 0.8 zoom 1.0 alpha 1.0
        pause 1.5
        hide text with dissolve
        hide fondo_n with dissolve
        hide pv_23_r
        show pv_20_r at right 
        with dissolve
        SM "Qué escena tan conmovedora, casi me dan ganas de llorar... {w=0.5}de la risa."

        pov "De pronto, siento otras manos rodeando mi cintura con firmeza, tirando de mí hacia atrás para alejarme del toque de Pure Vanilla."
        pov "(¿Por qué son tan bruscos los dos?)" 
        pov "(Siento que me van a partir en pedazos.)"

        PV "...Shadow Milk."
        PV "Debí imaginar que estabas detrás de esto..."

        pov "La tensión entre los dos es casi eléctrica." 
        pov "Es una rivalidad que se siente antigua, amarga, como si llevaran siglos escupiéndose verdades a medias."

        hide pv_20_r
        show pv_22_r at right 
        with dissolve
        PV "¿Te lastimó? dime la verdad [povname]... ¿te hizo algo?"

        povH "No... no me puso una mano encima... casi." 
        povH "Solo... estuvimos hablando."

        PV "Aun así, no permitiré que nadie más salga herido por sus juegos, especialmente alguien que confió en mi protección."

        hide sm_19_l
        show sm_9_l at left
        with dissolve
        SM "Uff... siempre con ese tono de protector." 
        SM "Siempre intentando salvar a cada galleta que se cruza en tu camino." 
        SM "Me pregunto cuánto tiempo más podrás sostener esa fachada antes de quebrarte."

        PV "Lo que yo haga no es asunto tuyo, ni de nadie que use el engaño como lenguaje."

        hide sm_9_l
        show sm_10_l at left
        with dissolve
        SM "¿No?{w=0.5} Qué curioso... porque cada vez que intentas “salvar” a alguien, algo termina rompiéndose en mil pedazos." 
        SM "Es casi tu marca personal."

        PV "Cállat-... {w=0.5}s-solo...{w=0.5} guarda silencio"
        hide pv_22_r
        show pv_21_r at right 
        with dissolve
        hide sm_10_l
        show sm_19_l at left 
        with dissolve
        SM "Oh, vamos... ¿tan rápido pierdes la paciencia, mi rey?." 
        SM "Pensé que tu santidad era a prueba de todo."

        PV "No tienes ningún derecho a hablar de cosas que tu corazón retorcido jamás podrá entender."
        jump campo




    else:
        hide sm_18
        show sm_14
        with dissolve
        SM "Solo... que esta escena no me pertenece." 
        SM "El escenario se está volviendo demasiado... empalagoso para mi gusto."

        povH "¿Qué?"

        SM "Digamos que alguien viene en camino y sospecho que preferirá hablar contigo a solas." 
        SM "No querría arruinar su gran momento dramático."
        SM "Ambos me dan asco..."

        povH "¿De qué hablas?"

        SM "Lo verás en unos breves segundos." 
        SM "Nos vemos, querid[terminacion]~"
        
        scene campo
        hide sm_14
        with fade
        pov "Solo parpadeé una vez... y desapareció en el aire, dejándome sol[terminacion] en medio del campo."
        povH "¿Eh?..."
        pov "A lo lejos se escuchan pasos apresurados sobre el césped, una figura aparece corriendo desesperadamente entre las colinas."
        pov "Pude sentir unas manos voltearme con algo de brusquedad, mezclando el alivio con el puro pánico."
        show pv_23
        with dissolve
        PV "¡Ahí estás!"
        PV "Te estuve buscando por todo el castillo desde esta mañana." 
        PV "Cuando fui a despertarte a tu habitación, estaba vacía y estaba muy preocupado..."
        PV "Pensé que tal vez habías salido a caminar por el jardín, p-pero... nadie te había visto en ninguna parte." 
        PV "Nadie sabía nada..."
        PV "Pasaron horas interminables... y la preocupación se volvió insoportable." 
        PV "Yo... yo estaba tan... ¡ugh!"
        PV "¿Estás bien? por favor, dime que estás bien..."

        pov "(Un segundo... ¿horas? pero si para mí no había pasado mucho tiempo...)"
        pov "(¡¿Había pasado toda la noche entera con Shadow Milk?!)" 
        pov "(El tiempo en ese lugar es una mentira.)"
        pause 0.5
        show expression Solid("#00000077") as fondo_n with dissolve
        show text "|    Día 2    |" with dissolve:
            alpha 0.0
            linear 0.8 zoom 1.0 alpha 1.0
        pause 1.5
        hide text with dissolve
        hide fondo_n with dissolve
        
        povH "Pure Vanilla..."
        povH "Tranquilo, estoy bien... de verdad."

        PV "..."
        PV "Lo siento... lo siento tanto..."

        pov "(Sus manos tiemblan sobre mis hombros y su voz se quiebra... ¿acaso está llorando?)"

        PV "Debí haber estado más atento... debí protegerte mejor."
        PV "No quiero que te pase nada mientras estés en mi reino." 
        PV "Si algo te sucediera... no me lo perdonaría jamás."
        
        jump final_pacifico



