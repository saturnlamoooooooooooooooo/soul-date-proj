default cintura = False
default mordida = False

label sm_post_juego:

    hide sm_9
    hide sm_3 
    hide sm_19
    show sm_9_l at left 
    with dissolve
    show pv_21_r at right 
    with dissolve
    SM "Vaya, vaya..." 
    SM "¡Qué giro de guion tan delicioso!" 
    SM "Realmente no esperaba que una pequeña galleta como tú tuviera trucos bajo la masa, pero supongo que eso solo hace que la función sea más... estimulante."
    SM "Detesto perder, es un sentimiento rancio... debo admitirlo." 
    SM "Pero trato es un trato... me quedaré... y tuuuu [povname]"

    hide sm_9_l
    show sm_10_l at left
    with dissolve
    SM "Ahora mismo... acabas de convertirte en el personaje más interesante ante mis ojos."

    PV "No te hemos invitado para que analices nuestras vidas, Shadow Milk." 
    PV "Si te quedas, será bajo mis reglas y sin causar disturbios."

    hide sm_10_l
    show sm_14_l at left 
    with dissolve
    SM "Oh pero Vanilla querido... ese es el problema." 
    SM "Si no hay disturbios, no hay drama... y tú sabes mejor que nadie que yo no nací para soportar tus reglas."

    pov "(No se queda por obligación... se queda porque ha encontrado un nuevo juguete.... ugh... ese juguete soy yo)"

    PV "Entren de una vez..." 
    PV "No es seguro ni prudente seguir aquí fuera."
    hide sm_14_l
    hide pv_21_r
    scene pasillo
    with dissolve

    pov "Al cruzar el umbral del castillo, el aire se volvió denso." 
    pov "El silencio no era de paz, sino de sospecha, como si las paredes mismas estuvieran conteniendo el aliento ante la presencia del intruso."
    pov "Pure Vanilla caminaba un paso por delante, con la espalda rígida y el bastón firmemente sujeto." 
    pov "Podía sentir su magia vibrando, vigilando cada sombra que se proyectaba en el suelo."
    pov "(Está en guardia... su amabilidad habitual ha sido reemplazada por una concentración absoluta.)"

    SM "Qué lugar tan... impecable." 
    SM "Tan recto, tan pulcro, tan... desesperadamente aburrido." 
    SM "Cada cuadro en su sitio... es casi asfixiante."
    SM "No entiendo cómo puedes pasar los siglos rodeado de algo tan estático sin sentir el impulso de prenderle fuego solo para ver algo de movimiento."

    PV "No pongas a prueba mi paciencia, Shadow Milk." 
    PV "Mantén tus manos y tus sombras lejos de lo que no te pertenece."

    SM "¿Yo? solo soy un espectador curioso." 
    SM "Aunque, por supuesto... a veces el espectador necesita ver la función desde otro ángulo"

    pov "(No me gusta este tono... hay una electricidad peligrosa en el ambiente... y Shadow Milk me está mirando)"
    pov "Seguimos avanzando por el corredor y el eco de nuestros pasos era el único latido del lugar."
    pov "(Pure Vanilla no se gira... pero lo noto algo... molesto.)"
    pov "En un parpadeo, en ese milimétrico descuido donde giramos por el pasillo..."
    pov "Sentí un tirón violento y frío." 
    pov "Unas manos... no... garras, me tomaron del brazo."

    scene sm_armario at temblor    
    povH "¡—!?"

    scene armario_a
    with dissolve

    pov "Antes de que pudiera soltar un grito, fui arrastrad[terminacion] hacia la oscuridad de un armario." 
    pov "La puerta se cerró con un chasquido metálico silencioso."
    pov "(...!)"

    scene armario_b
    with dissolve
    SM "Descuida, dudo que se dé cuenta en unos minutos..."
    SM "Aún así..."
    scene armario_c
    with dissolve
    SM "{size=35}{cps=8}No hagas... ni un sonido....{/cps}{/size}"

    scene armario_e
    with dissolve
    pov "(Está demasiado cerca... el espacio es mínimo.)" 
    pov "(Puedo sentir el frío que emana de su cuerpo envolviéndome por completo.)"
    pov "(Apenas puedo respirar sin rozar su pecho...)"

    scene armario_c
    with dissolve
    SM "{size=35}{cps=8}No quiero que ese santurrón de masa rancia arruine nuestro momento.{/cps}{/size}" 
    SM "{size=35}{cps=8}Ya es bastante irritante tener que respirar su mismo aire como para encima tener que compartir tu atención con él, ¿no crees?~{/cps}{/size}"

    scene armario_e
    with dissolve
    menu:
        "Intentar huir":
            $ intento_huir = True
            jump sm_armario_cont

        "Quedarse":
            if ruta_sm < 5:
                $ ruta_sm += 1
            $ intento_huir = False
            pov "(Mi corazón late desbocado, pero hay algo hipnótico en su mirada... algo que me impide empujarlo.)"
            jump sm_armario_cont


label sm_armario_cont:

    if intento_huir:

        scene armario_d at temblor

        SM "{cps=8}¿Escapando?{/cps} Oh, qué falta de cortesía... la diversión apenas comienza..."
        
        if femenino:
            scene cintura_f
            with dissolve
        if masculino:
            scene cintura_m
            with dissolve
        pov "Antes de que pudiera siquiera empujar la puerta, su fuerza me sobrepasó." 
        pov "Me inmovilizó contra la pared del armario en un movimiento felino y, antes de que pudiera protestar, me levantó." 
        pov "(Mis pies no tocan el suelo... el espacio es tan reducido que su rostro está a milímetros del mío.)"
        pov "Sus afiladas manos se apretan en mis caderas sin permitirme moverme... no hay escapatoria."

        scene armario_d
        with dissolve
        SM "¿De verdad pensabas marcharte justo ahora?" 
        SM "Después de todo el caos que has provocado... no te dejaré ir tan fácil, dulzura."

    else:
        pov "(Me he quedado paralizad[terminacion]... no me muevo, pero el aire que compartimos es tan escaso que cada una de mis respiraciones roza su pecho.)"
        pov "(No me alejo... y por alguna razón, una parte de mí no quiere hacerlo.)"

    # VARIACIÓN RUTA
    if ruta_sm == 4:
        scene armario_c
        with dissolve
        SM "Después de nuestra... 'velada' en mi castillo, esperaba que hubieras aprendido la primera lección... yo siempre obtengo lo que quiero."
        SM "He intentado deslizarme en tus pensamientos, saborear lo que escondes tras esos ojos, jugar con la melodía de tu mente..."
        scene armario_d
        with dissolve
        SM "Pero hay un ruido blanco estropeando mi sinfonía."
        SM "Ese broche dorado es una interferencia muy molesta."
        SM "Y he venido a silenciarla."

    else:
        scene armario_d
        with dissolve
        SM "Ese broche... lo he sentido vibrar con esa magia rancia y luminosa desde que te vi."
        SM "Déjame adivinar... el gran Rey te lo dió ¿no?" 
        SM "¡Hmmp! típico de él."

    scene armario_e
    with dissolve
    povH "Es para protegerme...."

    scene armario_d
    with dissolve
    SM "Protección... control... ¿acaso hay alguna diferencia real?" 
    SM "Mientras lleves ese grillete de luz, solo verás el mundo a través del filtro que él decidió para ti."
    SM "Nunca conocerás la verdadera libertad, el verdadero éxtasis..." 
    SM "Quítatelo."

    scene armario_e
    with dissolve
    povH "¿Qué?" 
    povH "No... {w=1.0}Pure Vanilla dijo que—{nw}"

    scene armario_f at temblor
    SM "¿A quién vas a escuchar?" 
    SM "¿A la galleta que te encierra en una jaula de cristal o al que te ofrece la llave?" 
    SM "Quítatelo... {cps=8}ahora{/cps}"
    scene armario_e
    with dissolve

    menu:
        "Quitarse el broche":
            $ broche_quitado = True
            if ruta_sm < 6:
                $ ruta_sm += 1
            pov "(Mis dedos tiemblan mientras busco el cierre del broche...)" 
            pov "(Siento que estoy rompiendo una promesa, pero la curiosidad es más fuerte.)"
            jump sm_broche_quitado

        "No quitárselo":
            $ broche_quitado = False
            pov "(Me aferro al broche sobre mi pecho.)" 
            pov "(Es el único vínculo que me queda con la seguridad del Reino... no puedo soltarlo.)"
            jump sm_broche_no


label sm_broche_quitado:
    pov "Con los dedos temblando por la adrenalina, solté el enganche del broche y lo dejé caer." 
    pov "El tintineo del metal contra el suelo sonó como una declaración de guerra."
    scene armario_c
    with dissolve
    SM "Eso es... mucho mejor." 
    SM "Ahora sí... finalmente eres tú."

    scene armario_e
    with dissolve
    pov "(Se inclina sobre mí... el espacio es tan inexistente que siento el frío de su máscara rozar mi mejilla.)"

    scene armario_c
    with dissolve
    SM "Sabes... así me gustas mucho más." 
    SM "Sin filtros, sin mentiras... solo tú"

    if ruta_pv == 3 and ruta_pv == 4:
        SM "Sin barreras, sin ese Rey entrometido dictando lo que debes sentir... Hmmm, ahora sí que tengo ganas de jugar contigo de verdad... ¿[povname], cierto?"
        
    else:
        SM "Sin barreras, sin él interfiriendo en nuestra frecuencia... Oh, [povname], esto se va a poner tan, tan divertido."

    jump sm_salida_armario


label sm_broche_no:
    povH "No... No voy a quitármelo."

    SM ".{w=0.5}.{w=0.5}.{w=1.0} {nw}"
    scene armario_d
    with dissolve
    SM "Heh... entiendo."
    SM "Prefieres el peso de una cadena que conoces antes que la libertad de un cielo que te aterra." 
    SM "Qué elección tan... aburrida."
    SM "Te aferras a su sombra creyendo que es luz... fascinante."

    scene armario_e
    with dissolve
    pov "(Su tono no es de enfado, es algo peor... es una decepción juguetona que me hace sentir pequeñ[terminacion].)"

    scene armario_c
    with dissolve
    SM "No importa... que te resistas solo hace que el espectáculo final sea mucho más sabroso para mí."
    jump sm_salida_armario


label sm_salida_armario: 
    SM "No eres la galleta simple que aparentas, ¿verdad dulzura?"

    if comodin_sm:
        $ intento_huir = True
        $ mordida = True    
        scene fondonegro
        with dissolve
        pause 0.5
        SM "¡Huh!? .{w=0.5}.{w=0.5}.{w=1.0} {nw}"
        if femenino:
            scene cintura_f at temblor
        if masculino:
            scene cintura_m at temblor
        SM "¡Quédate quiet[terminacion], maldición!... si sigues forcejeando me obligarás a..."
        
        voice "audio/voz_sm/sm_picante_a.ogg" 
        SM "¿Huh?... te noto con la respiración... algo agitad[terminacion]"


        scene armario_f
        with dissolve

        voice "audio/voz_sm/sm_picante_b.ogg" 
        SM "Dime, ¿te gusta cómo te sostengo? porque a mí me fascina..." 


        voice "audio/voz_sm/sm_picante_c.ogg" 
        SM "Siento cada uno de tus espasmos bajo mis dedos, estoy totalmente seguro de que no te desagrada esta situación, ¿verdad?"


        voice "audio/voz_sm/sm_picante_d.ogg"
        SM "¿Te gusta sentirme así de cerca?... porque puedo estarlo mucho más... y adivino que no tengo que pedirte permiso."


        voice "audio/voz_sm/sm_picante_e.ogg" 
        SM "Después de todo, el titiritero nunca le pide permiso a su marioneta para controlar los hilos..."


        voice "audio/voz_sm/sm_picante_f.ogg" 
        SM "¿Entiendes? yo no necesito tu permiso"


        scene armario_e
        with dissolve
        pov "El aliento de Shadow Milk es gélido pero abrasador a la vez en mi cuello." 
        pov "Mis manos aprietan su ropa, debatiéndose entre empujarlo o aferrarse más."
        povH "¿Qué vas a—?!{nw}"

        if femenino:
            scene morder_f at temblor
            pause 1.0
        if masculino:
            scene morder_m at temblor
            pause 1.0
        pause 0.5
        pov "Un dolor agudo y punzante me atraviesa el cuello." 
        pov "(¡Me ha mordido! {sc=3}¡MALDICIÓN, ME HA MORDIDO!{/sc})"
        pov "Ahogo un gemido tras mis labios apretados." 
        pov "El miedo de que Pure Vanilla nos descubra en esta posición me paraliza, y él parece alimentarse de eso."
        
        scene armario_c
        with dissolve
        
        voice "audio/voz_sm/sm_picante_g.ogg" 
        SM "Puedo hacerlo más fuerte si quiero... pero no estamos del todo solos, ¿cierto?"


        voice "audio/voz_sm/sm_picante_h.ogg" 
        SM "Solo es cuestión de tiempo, dulzura... llamaste demasiado mi atención [povname]... no te voy a dejar ir tan fácilmente... ni aunque intentes escapar de mi realidad... eres mi mejor hallazgo."

        
        if femenino:
            scene lamer_f 
            with dissolve
            pause 1.0
        if masculino:
            scene lamer_m 
            with dissolve
            pause 1.0
        pov "Siento algo húmedo y suave deslizándose por la marca que acaba de dejar en mi cuello." 
        pov "Es su lengua, recorriendo la herida con una lentitud descarada."
        pov "No puedo evitar estremecerme por la sensación... es tan perturbadora como excitante a la vez."

        if picante_pv:
            scene fondonegro
            with dissolve
            pov "No se detuvo ahí... volvió a morderme, esta vez con más fuerza, dejando una marca más profunda y dolorosa en mi piel..."
            SM "¿Sabes que ví anoche?... te ví a tí con Pure Vanilla... {w=0.5}estuvieron a punto de cruzar la línea"
            SM "Eso... {w=0.5}me enoja... {w=0.5}me pone tan... {cps=8}celoso...{/cps}"
            SM "Esto es culpa tuya [povname]... si no huieses estado tan cerca de él, no habría tenido la tentación de probarte..."

            pov "Estaba temblando... no se si de miedo o...{w=0.5} n-no lo sé..."
            pov "Mis mejillas ardían y mi respiración se agitaba más... tenía una cara patética por él..."

        SM ".{w=0.5}.{w=0.5}.{w=1.0} {nw}"
        scene armario_h
        with dissolve
        
        voice "audio/voz_sm/sm_picante_i.ogg" 
        SM "¡Debes de ver tu expresión en este momento! ¿de verdad te pones así por una simple mordida? ¡qué fragilidad tan patética!"


        scene armario_g
        with dissolve
        voice "audio/voz_sm/sm_picante_j.ogg" 
        SM "Ya imagino las caras que me vas a dedicar cuando yo... bueno... cuando decida cruzar todos los límites..."
        $ persistent.finales.append("sm_2")

        if ruta_sm == 6:
            jump propuesta

    scene pasillo
    with dissolve

    pov "La puerta del armario se abre de golpe, inundando el espacio con la luz dorada del pasillo."

    show pv_20
    with dissolve
    PV "[povname]— ¡¿Qué significa esto?!"

    if broche_quitado and intento_huir:
        $ cintura = True
        pov "Shadow Milk me deja caer al suelo con una elegancia fingida, pero mantiene sus manos posesivas rodeando mi cintura desde atrás, pegándome a su cuerpo."

        SM "Vaya, Vanilla." 
        SM "Llegas justo cuando la función empezaba a ponerse... interesante."
        SM "Aunque supongo que arruinar momentos es tu especialidad, ¿no es así?"

        PV "Tu... ¿Dónde está el broche que te di?... [povname], ¿te lo has quitado?"
        if mordida:
            PV "¿Y esa marca en tu cuello?..."
            PV "¿A-acaso... él?..."
            SM "Oh, no te preocupes por eso hehe." 
            SM "Solo es un pequeño recuerdo de lo mucho que [povname] adora tenerme cerca..."
            SM "Y sobre tu brochecito..."

        SM "Ya no lo necesita... [povname] ha decidido que prefiere un tipo de compañía menos... asfixiante." 
        SM "Tiene un gusto exquisito, debes admitirlo."

        PV ".{w=0.5}.{w=0.5}.{w=1.0} {nw}"
        hide pv_20
        show pv_22
        with dissolve
        PV "...¡Suéltala! ¿Qué crees que estás haciendo con [pronombre]?"

        SM "Nada que tú no mueras por hacer, pero que nunca te atreverías a intentar."

    else:
        pov "Me estremezco al escuchar la voz de Pure Vanilla." 
        pov "Shadow Milk se desliza detrás de mí, apoyando sus manos pesadamente sobre mis hombros, como si fuera un trofeo."

        SM "Oh, ya estás aquí... qué puntual... y qué entrometido."
        hide pv_20
        show pv_22
        with dissolve
        PV "...¡Aléjate de [pronombre] ahora mismo!"

        SM "Tranquilo reyecito... solo estábamos teniendo una charla civilizada."

    pov "(El aire se ha vuelto tan pesado que cuesta respirar, si no intervengo, esto va a terminar en un desastre...)"

    if ruta_pv:
        PV "Te he dicho que te apartes de [pronombre]..."

        if cintura:
            SM "¿Y si decido que no quiero? me gusta bastante esta posición, se siente... correcta."
            PV ".{w=0.5}.{w=0.5}.{w=1.0} {nw}"
            PV "No voy a permitir que pongas tus manos sobre [povname] ni un segundo más." 
            PV "He sido paciente, Shadow Milk."
            PV "Suéltal[terminacion]... ahora, es una orden"

            pov "(¿Pure Vanilla está... perdiendo la compostura?)"
            pov "(Esos son celos... no hay duda.)"
            pov "Siento la risa vibrante de Shadow Milk contra mi espalda antes de que me suelte con una lentitud burlona."
        else: 
            SM "Qué protector... Está bien, no quiero que te dé un ataque aún."
            pov "Shadow Milk retira sus manos de mis hombros, caminando hasta ponerse junto a Pure Vanilla."
    else:
        hide pv_22
        show pv_23
        with dissolve
        PV "Shadow Milk... por favor, deja de asustarl[terminacion]."
        if cintura:
            SM "¿Asustarl[terminacion]?" 
            SM "Yo diría que estábamos disfrutando... ¿verdad, dulzura?"

            PV ".{w=0.5}.{w=0.5}.{w=1.0} {nw}"
            PV "N-no... no l[terminacion] lastimes. [povname], no he pasado mucho tiempo contigo, pero te prometí que estarías a salvo aquí..."

            pov "Shadow Milk suelta mi cintura, pero no sin antes darme un apretón firme y juguetón que me hace saltar un poco."

        else: 
            SM "Qué insistente eres... ¿no ves que estamos ocupados?"
            pov "Shadow Milk se aleja de mí, pavoneándose mientras se sitúa al lado de Pure Vanilla visiblemente alterado."
    hide pv_22
    hide pv_23
    show pv_21_r at right 
    with dissolve            
    show sm_19_l at left 
    with dissolve

    pov "Se miran fijamente... es como ver el choque entre el sol y la luna." 
    pov "La tensión es tan real que parece que el pasillo va a resquebrajarse en cualquier momento."
    pov "Es obvio que hay siglos de rencor acumulado..."

    hide sm_19_l
    show sm_18_l at left 
    with dissolve
    povH "Oigan..."
    povH "¿Y si... intentamos algo distinto?" 
    povH "No podemos pasar el resto de la vida mirándonos como si fuéramos a estallar."

    hide pv_21_r 
    show pv_4_r at right
    with dissolve
    PV "¿Algo distinto? ¿a qué te refieres [povname]?"

    povH "Estamos encerrados aquí, ¿no? sería un infierno pasar las horas discutiendo cada cinco segundos."
    povH "Podríamos intentar... algo más relajado." 
    povH "Un tregua, aunque sea por un rato."

    hide sm_18_l
    show sm_4_l at left 
    with dissolve
    hide pv_4_r
    show pv_21_r at right 
    with dissolve
    SM "Oh, a mí me encanta el conflicto." 
    SM "Las miradas de odio de Vainilla son el mejor condimento para mi aburrimiento."

    povH "¡Podemos jugar a algo!"
    povH "Un juego de azar, algo rápido." 
    povH "Sin magia, sin trucos raros... solo para distraernos."

    pov "(Por favor, que acepten...)"

    PV ".{w=0.5}.{w=0.5}.{w=1.0} {nw}"
    PV "Está bien... acepto."

    hide pv_21_r
    show pv_8_r at right 
    with dissolve
    PV "Si eso te hace sentir más segur[terminacion] [povname], por mí no hay problema."

    povH "Solo necesitamos una baraja de cartas... eso es todo."

    PV "Yo... creo que tengo una guardada en la biblioteca,{w=1.0} iré a buscarla si quier—{nw}"

    hide sm_4_l
    scene pasillo at temblor
    show sm_9_l at left 
    hide pv_8_r 
    show pv_21_r at right
    SM "Demasiado lento Nilly..."

    SM "Aquí tienes cartas normales..." 
    SM "Si quisiera hacer trampas, no perdería el tiempo en un juego tan aburrido."

    hide sm_9_l 
    show sm_15_l at left
    with dissolve
    SM "Bien, [povname], explícanos tu pequeño juego y más te vale que sea entretenida, o el próximo juego lo elegiré yo... y no te va a gustar."

    povH "Es simple." 
    povH "Se llama 'Evitar el Comodín'."
    povH "Cada uno tendrá tres cartas en sus manos." 
    povH "Una es el comodín, las otras dos son normales."
    povH "Y el otro debe elegir una carta, si sacas la normal, ganas.. y si sacas el comodín... pierdes."

    SM "¿Un juego de azar puro y duro? hmmm..."
    hide sm_15_l
    show sm_13_l at left 
    with dissolve
    SM "Me gusta." 
    SM "Me gusta el riesgo de la incertidumbre."

    PV "En ese caso, síganme a la sala principal, allí estaremos más cómodos para empezar."
    hide sm_13_l
    hide pv_21_r
    jump antes_juego