#SRIPT TERMINADO (●'◡'●)  





label secuestro:

    play music "audio/inicio.ogg" volume 0.5 fadein 1.0 loop
    if rapto_sm: 
        scene castillo_sm
        with dissolve
        show sm_18 
        with dissolve
        pov "Cuando abrí los ojos, el aire se sentía pesado, saturado de un aroma a azúcar derretida y tinta vieja." 
        pov "Ya no estaba en mi habitación... ni en la calidez del castillo de Pure Vanilla."
        pov "Las paredes se alzaban hacia una oscuridad infinita, decoradas con retratos que parecían seguirme con la mirada y objetos que flotaban quien sabe a donde"
        pov "(¿Dónde... dónde estoy?)" 
        pov "(Mis manos tiemblan y ni siquiera puedo sentir el suelo bajo mis pies de la misma forma.)"


        hide sm_18 
        show sm_3 
        with dissolve
        SM "¡Bienvenid[terminacion] a mi escenario!~"
        SM "A mi pequeño y humilde rincón del mundo... no es perfecto... un poco descascarado quizás pero tiene un encanto que la luz de ese reino aburrido jamás podría tener, ¿no crees?"

        povH "¿Tú... tú me trajiste a este lugar a la fuerza?"

        hide sm_3 
        show sm_13 
        with dissolve
        SM "¡Exacto! no ibas a venir por tu cuenta, y odio esperar a que el público se decida a entrar... aunque admito que una persecución más larga hubiera sido divertida."
        SM "Además... aquí las palabras fluyen mejor." 
        SM "Sin interrupciones molestas... sin héroes de capa dorada... y sobre todo ¡sin reglas que arruinen mi guion!"

        pov "(Este sitio distorsiona mis sentidos... no se siente como un lugar real, pero el miedo que me oprime el pecho es demasiado auténtico para ser un sueño.)"
        pov "(Pure Vanilla... él debe estar buscándome.)" 
        pov "(Tengo que encontrar una salida, lo que sea...)"
        hide sm_13 
        show sm_15 
        with dissolve
        pov "(Pero no hay puertas, solo paredes...)" 
        pov "(Mi cabeza empieza a dar vueltas y el dolor es como un martilleo constante en mi masa...)"
        pov "(Mientras más intento entenderlo... {w=0.5}más me duele la cabez—{nw}"

        if no_responde:
            scene castillo_sm at temblor
            hide sm_15 
            show sm_14 
            with hpunch
            SM "¡HOLA! ¿hay alguien en casa o solo son migajas flotando?" 
            SM "Me ignoraste en tu habitación... ¿y ahora esto?" 
            SM "¡Cuidado, mi paciencia se está desmoronando!"

        else:
            scene castillo_sm at temblor
            hide sm_15 
            show sm_14 
            with hpunch
            SM "¡HOLA! ¿acaso te quedaste sin batería? primero me dejas plantado en mi propio jardín y ahora me prestas menos atención que a una galleta rancia." 
            SM "Qué mal educad[terminacion] eres."


        povH "L-lo siento... mi mente se perdió un segundo... solo estaba pensando."

        if no_responde:
            hide sm_14 
            show sm_7 
            with dissolve
            SM "¡No, no y no!" 
            SM "No acepto tus patéticas y rancias disculpas... qué falta de creatividad." 
            SM "Quiero algo de ti mucho más que una simple disculpa."

        else:
            hide sm_14 
            show sm_4 
            with dissolve
            SM "De acuerdo, dulzura... aceptaré esa excusa por ahora." 
            SM "Pero cambiemos de tema, ¿te parece?" 
            SM "Necesito algo muy específico de ti~"

        povH "¿De mí? ¿qué podrías querer tú de alguien como yo?"
        povH "No pienso caer en tus juegos... ni en cualquier locura que tengas planeada en esto."

        hide sm_4 
        hide sm_7
        show sm_8 
        with dissolve
        SM "¿Nooo?~" 
        SM "¡Qué broma tan graciosa!"
        SM "Lo que tú quieras es irrelevante, porque desde el segundo en que pisaste MI jardín, ya eras parte del elenco... incluso sin darte cuenta."
        if escapo_sm:
            hide sm_8 
            show sm_9 
            with dissolve
            SM "Elegiste huir, si mi memoria no me falla... decidiste cerrar los ojos y correr a ciegas, como si la oscuridad fuera un refugio suficiente para escapar de mi alcance."
            SM "Eso dice mucho de ti... eres puro miedo disfrazado de una falsa decisión." 
            SM "¡Un papel fascinante!"

        
        pov "(...No importa lo que diga o cómo intente defenderme, siempre logra retorcer mis palabras para que encajen en su guion.)"
        hide sm_8 
        hide sm_9
        show sm_9 
        with dissolve
        SM "Así que vamos a darle un giro a la trama para que esto sea más interesante..."
        SM "Deja de fingir que eres una simple víctima y muéstrame qué tan lejos puedes llegar cuando finalmente dejas de contenerte."

        SM "Después de todo... ya estás en el centro de mi escenario, y las luces te están apuntando directamente."
        SM "Te he estado observando con mucho detalle y... al parecer te llevas bastante bien... con cierta galleta que me resulta especialmente molesta."

        povH "No tengo idea de quién me estás hablando... no conozco a nadie que encaje con tus delirios."
        hide sm_9
        show sm_10 
        with dissolve
        jump broche




    else:
        scene castillo_sm
        with dissolve
        pov "Cuando abrí los ojos, el mundo que conocía se había desmoronado." 
        pov "Ya no estaba en el jardín... ni en la seguridad de los muros de Pure Vanilla."
        pov "Las paredes aquí parecen vivas, se alzan hacia una oscuridad que no termina y los objetos vibran con un pulso inquietante si los miro fijamente."
        pov "(¿Dónde... dónde estoy?)"
        pov "(Todo se siente como un reflejo distorsionado de la realidad.)"
        povH "{cps=8}¿Hola?...{/cps} ¿hay alguien aquí?"

        SMsinnombre "¡Oh! despertaste justo a tiempo... ya me estaba aburriendo de ser el único aquí"

        povH "¿Quién dijo eso? ¡muéstrate!"

        show sm_3
        with vpunch
        SMsinnombre "{cps=8}Aquí~{/cps}"
        SMsinnombre "Aunque buscarme es parte del encanto de la función, ¿no crees?" 
        SMsinnombre "Un poco de suspenso nunca viene mal."

        povH ".{w=0.5}.{w=0.5}.{w=1.0} {nw}"
        povH "¿Quién eres y por qué me tienes aquí?"
        
        SMsinnombre "Direct[terminacion] al grano... me gusta esa energía." 
        SMsinnombre "Aunque pensé que lo primero que preguntaría una galleta civilizada sería en qué lugar del mapa se encuentra."

        povH ".{w=0.5}.{w=0.5}.{w=1.0} Está bien, jugaré a tu manera." 
        povH "¿Dónde estoy?"

        SMsinnombre "Me alegra que tu curiosidad sea más fuerte que tu miedo, dulzura." 
        SMsinnombre "Estás en el rincón perfecto para las conversaciones que nadie más se atreve a tener."

        povH "Eso no responde a mi pregunta." 
        povH "Solo son palabras vacías."

        SMsinnombre "Claro que responde, solo que no es la respuesta aburrida y geográfica que tu pequeña cabeza esperaba escuchar."

        povH "¿Tú construiste este sitio? es... perturbador."

        hide sm_3
        show sm_4
        with dissolve
        SMsinnombre "¿No se nota mi toque personal?" 
        SMsinnombre "Cada detalle extraño, cada carta que flota desafiando la gravedad, cada puerta que no lleva a ninguna parte... todo es mío." 
        SMsinnombre "Mi obra maestra."

        povH "Entonces... ¿tú me trajiste aquí contra mi voluntad?"

        SMsinnombre "Mmm... no exactamente." 
        SMsinnombre "Tú mordiste la manzana por cuenta propia, tontuel[terminacion]." 
        SMsinnombre "Yo solo puse el cebo, pero fuiste tú quien decidió saborearlo."

        povH ".{w=0.5}.{w=0.5}.{w=1.0} {nw}"
        povH "Tú eras esa voz... la que estuvo tentándome en el bosque." 
        povH "¡Fue una trampa desde el principio!"

        SMsinnombre "Trampa es una palabra tan... falta de elegancia." 
        SMsinnombre "Prefiero llamarlo una invitación irresistible a la que no pudiste decir que no."

        povH "Pues no me gusta tu forma de invitar a la gente."

        SMsinnombre "Querid[terminacion], nunca dije que tuvieras que disfrutarlo."

        povH "Olvídalo... Dime de una vez quién eres."
        hide sm_4
        show sm_13
        with dissolve
        SMsinnombre "¿Quién soy?... esa es la pregunta del millón de cristales ¿verdad?"
        SMsinnombre "Soy un artista~ y uno de los mejores que jamás ha moldeado este mundo sin sentido."

        povH "Esto debe ser una broma de mal gusto." 
        povH "Nunca respondes con claridad... solo das vueltas."

        hide sm_13
        show sm_14
        with dissolve
        SMsinnombre "Eres tú quien no sabe preguntar bien..." 
        SMsinnombre "Así que... te contaré una pequeña historia para demostrarte lo buen artista que soy."

        hide sm_14
        scene sm_flash
        with fade
        SMsinnombre "Hace mucho tiempo existían galletas escogidas por manos divinas... manos de brujas para ser exactos."
        SMsinnombre "Criaturas perfectas, horneadas con un propósito sagrado y un destino glorioso... o eso fue lo que les hizo creer."
        SMsinnombre "Vivían en reinos que deslumbraban, llenos de luz... donde cada sonrisa era una máscara para ocultar una verdad que nadie se atrevía a cuestionar."
        SMsinnombre "Porque cuando todo parece perfecto en el escenario... es cuando más fácil resulta ocultar las grietas tras las cortinas."

        povH "¿A dónde quieres llegar con todo este cuento?"

        SMsinnombre "Paciencia dulzura~" 
        SMsinnombre "Las mejores historias no se apresuran, se saborean como una buena gomita de oso."
        SMsinnombre "Con el tiempo estas galletas empezaron a dudar de sus hilos... empezaron a preguntarse sobre su existencia."
        SMsinnombre "Ellos se iluminaron... entendieron que su mundo no tenía sentido y trataron de moldearlo con sus propias manos, pero... al pueblo no le gustó la verdad."
        SMsinnombre "Oh sí... sus propios seguidores les dieron la espalda... llamándolos bestias solo por querer ver más allá."

        povH "¿Hablas de las mismas bestias que atacaron los reinos? escuché algo de eso..."

        SMsinnombre "¿Atacar?... qué palabra tan conveniente para los libros de historia."
        SMsinnombre "Dime... si alguien rompe sus cadenas con violencia porque es la única forma de ser libre ¿lo llamarías bestia...?"

        povH "Eso no cambia el hecho de que hubo una guerra y mucho sufrimiento..."

        SMsinnombre "Exacto... una guerra por la narrativa."
        SMsinnombre "Las bestias no nacieron siendo 'bestias'." 
        SMsinnombre "Eran galletas como tú o como cualquier otra... que entendieron demasiado, y cuando intentaron abrir los ojos de los demás fueron silenciados."
        SMsinnombre "Rechazados y convertidos en los villanos del cuento para que el resto pudiera dormir tranquilo." 
        SMsinnombre "Así que lucharon... no por odio, sino por la verdad de su propia existencia."
        SMsinnombre "Pero claro... la historia siempre la escriben los ganadores... es mucho más fácil llamar monstruo a quien incomoda tu paz ficticia."
        SMsinnombre "Las historias bonitas no venden si no tienen un villano claro al que culpar de todas las desgracias."
        SMsinnombre "Pero yo... yo prefiero el realismo." 
        SMsinnombre "Contar las cosas como nadie más se atreve a verlas, porque al final, todo es cuestión de perspectiva."
        SMsinnombre "Héroes... villanos... salvadores... bestias... solo son etiquetas que pone quien sostiene el pincel en ese momento."

        scene castillo_sm
        with fade
        show sm_3
        with dissolve
        voice "audio/voz_sm/sm_presentacion_a.ogg" 
        SMsinnombre "¿Y yo?... yo soy alguien que adora pintar fuera de las líneas y quemar el lienzo... puedes llamarme... Shadow Milk, el GRAN maestro del engaño para mis fans."  


        pov ".{w=0.5}.{w=0.5}.{w=1.0} {nw}"
        hide sm_3        
        show sm_18
        with dissolve        
        voice "audio/voz_sm/sm_presentacion_b.ogg" 
        SM "¿Hm?... ¿ese silencio es por asombro o es que te quedaste sin palabras?" 


        voice "audio/voz_sm/sm_presentacion_c.ogg" 
        SM "Vaya... y yo que ensayé esta entrada en frente al espejo mil veces."


        povH "¿Todo eso que dijiste... fue en serio?"

        voice "audio/voz_sm/sm_presentacion_d.ogg"
        SM "Oh, dulzura... las mejores mentiras siempre tienen un corazón de verdad... y las verdades más crudas son las que nadie quiere creer."

        hide sm_18
        show sm_19
        with dissolve
        voice "audio/voz_sm/sm_presentacion_e.ogg" 
        SM "Además... ¿no te parece una trama encantadora? un artista incomprendido... traicionado por sus creadores... y reabajado a una vil 'bestia'."


        voice "audio/voz_sm/sm_presentacion_f.ogg"
        SM "Tiene un dramatismo simplemente irresistible ¿no crees?"


        povH "Tiene un dramatismo alimentado por un ego gigante, diría yo."
        hide sm_19
        show sm_9
        with dissolve
        voice "audio/voz_sm/sm_presentacion_g.ogg" 
        SM "¡Ouch! un golpe directo al orgullo..."


        voice "audio/voz_sm/sm_presentacion_h.ogg" 
        SM "Pero no te culpo por dudar... si toda tu vida te han alimentado con cuentos de hadas, es normal que la realidad te resulte... indigesta."


        povH "No es solo duda... es que hablas de todo ese caos como si no te importara el dolor que causó."

        SM "Oh, me importa mucho más de lo que tu cabecita puede procesar." 
        SM "Pero no voy a ponerme a llorar frente a una audiencia tan encantadora."
        SM "Prefiero que nuestra función sea algo mucho más... entretenida."

        povH "¿Entretenida de qué manera?"
        hide sm_9
        show sm_10
        with dissolve
        SM "¡Como esto!....{w=0.5} ¡COMO TÚ!"

        povH "¿Yo? ¿Qué tengo que ver en todo esto?"

        SM "Eres una pieza fascinante." 
        SM "No corres aterrad[terminacion], no gritas por ayuda, no me has llamado monstruo de inmediato... eso ya te hace destacar sobre el resto de las galletas mediocres."
        SM "Y no solo eso... eres lo suficientemente especial como para morder una manzana tan extraña." 
        SM "¿Sabías que las manzanas normales son rojas o verdes?"
        SM "¿Qué clase de persona ve una fruta sospechosamente... azul... y decide que es una buena idea darle un bocado? alguien diferente, alguien que no encaja."
        SM "Eso no es normal... y me encanta!" 
        SM "¡HA! debería darte un óscar de azúcar por eso."
        SM "Pero hay un detalle que me molesta... cierta masa mal horneada y empalagosa está intentando alejarte de mi escenario."

        povH "No tengo idea de qué estás hablando ni a quién te refieres."

        jump broche




label broche:

    SM "Claro que lo sabes... ese aroma empalagoso no se puede ocultar." 
    SM "Siempre apesta a vainilla rancia por donde quiera que pasa."

    pov "(¿Está hablando de Pure Vanilla? no puedo dejar que note lo mucho que me afecta que lo mencione de esa manera...)"
    povH "Ya te dije que no tengo idea de quién hablas. Estás montando una obra tú solo y sacando conclusiones que no existen."

    SM "Mmm... qué neci[terminacion].. sigues intentando mantener esa fachada tuya."
    SM "Tengo ojos en cada rincón de ese reino, puedo ver lo que sea... pero los pensamientos... ah~ esos son otros asuntos"
    SM "Y justo ahí es donde entras tú con esa cabecita llena de secretos que podrían serme de mucha utilidad."

    pov "(No me gusta el tono que está usando...)"

    SM "¿Sabías que los recuerdos son los actores más honestos?" 
    SM "No saben mentir, no saben esconderse y sobre todo... no pueden protegerte."
    SM "Solo necesito echar un vistazo rápido a tu memoria... nada invasivo, será un truco de magia muy limpio... lo prometo~"

    povH "¿Qué vas a hacerme? {w=1.5}¡aléjate de—{nw}"
    hide sm_10
    show sm_full
    with vpunch
    SM "No te muevas o el truco podría doler un poco más de lo necesario... y no queremos arruinar tu lindo rostro tan pronto."
    hide sm_full
    scene barrera_a
    with dissolve
    pause 0.5
    scene barrera_b
    with dissolve    
    SM ".{w=0.2}.{w=0.2}.{w=0.2} {nw}"
    pause 1.0

    SM "¿Eh?"

    scene castillo_sm
    show sm_full_2
    with dissolve
    SM "{cps=8}Eso... no debería-{nw}{/cps}"
    SM "Intentemos otra vez..."
    scene barrera_b
    with dissolve    
    pause 1.0
    SM ".{w=0.5}.{w=0.5}.{w=1.0} {nw}"
    scene barrera_a
    with dissolve

    SM "Qué curioso... qué inesperado."
    scene castillo_sm  
    show sm_2
    with dissolve  
    pov "(¿Qué está pasando? Siento una presión extraña en el aire, pero él parece... ¿confundido?)"
    show sm_2
    with vpunch
    povH "¿Acabas de empujarme? {w=0.5}porque definitivamente sentí un golpe en mi pe-{nw}"
    hide sm_2
    scene castillo_sm at temblor
    show sm_2
    with hpunch
    SM "¡SHH!"
    SM "¡Silencio en el set!" 
    SM ".{w=0.5}.{w=0.5}.{w=1.0} {nw}"

    SM "Qué extraño... puedo tocarte sin problemas, pero mi magia simplemente rebota... se resbala."
    SM "Mmm..."

    pov "(¿Intentó entrar en mi mente? esto ya no es un juego, realmente está tratando de romperme.)"
    hide sm_2
    show sm_1
    with dissolve
    SM "Espera un segundo... {w=0.5}ese broche que llevas..."

    SM "¿Él te lo dio?" 
    SM "No me digas que sí, eso es demasiado cliché incluso para mis estándares."

    povH "¿Quién se supone que es ‘él’?" 
    povH "Deja de hablar con acertijos."

    hide sm_1
    show sm_16
    with dissolve
    SM "¡Oh, por favor!"
    SM "Ese tipo de protección no aparece por arte de magia." 
    SM "Es tan brillante, tan molesta... solo alguien como él haría algo tan ridículamente noble sin pedir nada a cambio."

    povH ".{w=0.5}.{w=0.5}.{w=1.0} {nw}"

    SM "Bueno bueno bueno..."
    SM "Esto sí que le da un sabor a mi paladar, visitante misterios[terminacion]... caminando por mi escenario bajo el ala protectora de Pure Vanilla."

    povH "No entiendo por qué te obsesiona tanto un simple adorno... no tiene nada que ver contigo."

    hide sm_16
    show sm_17
    with dissolve
    SM "No necesitas entenderlo, dulzura... el misterio es lo que mantiene al público atento."
    SM "Pero ese pequeño objeto arruina mis planes exactamente igual que él... siempre metiendo sus narices donde no lo llaman."

    povH "Él me lo dio para que me sintiera a salvo... eso es todo."

    SM "¡Oh, claro! eso suena exactamente como algo que ese mártir haría." 
    SM "Siempre tan amable, tan perfecto... tan irritante... me da asco."
    SM "Siempre jugando al protector, intentando salvar a cada galleta del mundo como si eso fuera a llenar su propio vacío."

    SM "Así que dime una cosa... {cps=8}pequeña galletita salida de la nad-{/cps}{nw}"

    povH "[povname]... ese es mi nombre."

    hide sm_17
    show sm_15
    with dissolve

    SM "¡Hmm! Qué carácter... muy bien, [povname]~ ¿qué es lo que ocultas realmente?"
    SM "Cuentame tu historia"

    menu:
        "No contarle":
            $ contar_historia = False

            povH "No tengo por qué darte explicaciones ni contarte mi vida... no te debo absolutamente nada, ni una sola palabra."

            hide sm_15
            show sm_14
            with dissolve
            SM "¡Vaya! Eres bastante groser[terminacion], ¿lo sabías?..." 
            SM "Pero debo admitir que ese carácter espinoso te hace interesante, aunque sea terriblemente inútil."

            povH "¿Inútil? ¿a qué te refieres con eso?"

            SM "¡Claro! porque incluso el silencio más profundo cuenta una historia, y el tuyo..."
            SM "Es un grito bastante ruidoso si sabes escucharlo."

            povH "No sabes nada de mí Shadow Milk... estás suponiendo demasiado basándote en nada."

            SM "¿Segur[terminacion]? las acciones hablan más que los diálogos aburridos."
            if escapo_sm or rapto_sm:
                hide sm_14
                show sm_18
                with dissolve
                SM "Dejaste que yo mismo te raptara ¿quién te mandó a decir mi nombre?"
                SM "Te lo buscaste tu solit[terminacion]"
            else:
                hide sm_14
                show sm_18
                with dissolve
                SM "Llegaste a mi jardín, ignoraste cada advertencia pintada en las sombras y terminaste aquí, frente a mí, en lugar de estar a salvo en una cama cómoda." 
                SM "Eso no es coincidencia."

            povH "Eso no significa nada..."

            if escapo_sm:
                hide sm_18
                show sm_19
                with dissolve
                SM "Significa imprudencia digna de un aplauso, tontuel[terminacion]."
            else:
                hide sm_18
                show sm_19
                with dissolve
                SM "Significa curiosidad... y una imprudencia digna de un aplauso, tontuel[terminacion]."
            
            SM "Y créeme, no necesito que abras la boca por ahora, los secretos son como la levadura... siempre encuentran la forma de subir a la superficie por sí solas."

            jump escape

        "Contarle":
            if ruta_sm < 2:
                $ ruta_sm += 1
            $ contar_historia = True

            povH "Está bien... te lo contaré si eso hace que dejes de divagar, pero no esperes que saber la verdad cambie nada entre nosotros."

            hide sm_15
            show sm_13
            with dissolve
            SM "¡Oh! Qué cooperativ[terminacion] te has vuelto de repente. Un giro de trama que no vi venir, ¡me encanta!"
            SM "Adelante, el escenario es tuyo... soy todo oídos. Sorpréndeme con tu pequeña tragedia."

            povH "Todo empezó en el bosque... no sé exactamente cómo terminé allí, mi memoria era un caos de luces y sombras desde el inicio."
            povH "Mientras intentaba encontrar el camino, apareció un sabueso pastel de la nada... y sus ojos me dijeron que no tenía intenciones amistosas."

            hide sm_13
            show sm_9
            with dissolve
            SM "Mmm... creo que nos estamos yendo demasiado atrás en el prólogo, pero déjame adivinar cómo sigue el cuento..."
            SM "¡Un pequeño héroe con complejo de salvador apareció justo a tiempo para rescatar a la damisela en apuros! ¿Verdad? ¡Qué cliché!"

            if masculino:
                pov "(¿Damisela? que descaro...)"
            povH "Algo así..."
            povH "Él derrotó a la criatura, me ayudó cuando estaba herid[terminacion] y me llevó a un lugar donde la luz no quemaba."
            povH "Fue así como llegué al Reino de Vanilla... y donde lo conocí a él."

            SM "Sí sí... ya puedo ver por dónde se desvía este acto hacia el melodrama barato."

            povH "Me cuidó, curó mi herida con una paciencia que no merecía..."
            povH "Y antes de que me diera cuenta... me dio este broche."

            SM "Oh créeme... eso ya lo había notado." 
            SM "Ese tipo de magia es tan inconfundible como el olor a azúcar quemada."
            SM "Siempre regalando pequeños milagros a completos desconocidos, repartiendo luz como si fuera algo trivial y sin valor."

            povH "Él solo fue amable conmigo cuando nadie más lo fue..."

            SM "¿Amable?" 
            SM "No querid[terminacion]... eso tiene otro nombre."

            hide sm_9
            show sm_10
            with dissolve
            SM "Se llama interferir."

            povH "¿Interferir? con qué podría interferir un simple gesto de bondad?"

            SM "¿de verdad estás tan cegad[terminacion] por su brillo que no lo ves?"

            povH "Yo no soy una pieza de tu tablero Shadow Milk." 
            povH "No soy parte de tu historia."

            SM "¡Oh claro que lo eres! Todos lo son."
            if rapto_sm:
                SM "Y en cualquier historia que valga la pena contar... cada personaje es una necesidad mecánica para el gran final."
            
            else:
                SM "Fuiste tú quien tomó la decisión de entrar, quien mordió la manzana con entusiasmo."
                SM "Y en mi escenario, ese tipo de decisiones siempre traen consecuencias que no se pueden borrar con un simple aplauso."
            jump escape