label campo:

    SM "¿Que no entiendo? Mmm... hagamos memoria, ¿te parece?~{w=0.5} Una guerra desastrosa, decisiones tomadas desde el miedo, promesas rotas... ¿quieres que siga?"

    PV "Shadow Milk..." 
    hide pv_3_r
    hide pv_21_r
    show pv_23_r at right 
    with dissolve
    PV "No te atrevas."

    SM "¿Y cómo olvidarlo?...{w=0.5} la gran lucha contra Dark Enchantress{w=0.5}." 
    SM "Todos esos ojos brillantes confiando en ti y siguiendo tu luz como polillas..."
    SM "Pero la luz siempre proyecta sombras ¿verdad? especialmente cuando alguien tan cercano a ti... simplemente se desmigaja."
    SM "¿Cómo era su dulce nombre...?{w=0.5} Ah, sí...{w=1} {sc=3}White Lil-{/sc}{nw}"
    stop music
    scene campo at temblor
    hide sm_9_l
    hide sm_19_l
    hide pv_23_r

    show sm_19_l at left 
    show pv_22_r at right 

    PV "¡BASTA!"
    pov "(¡¿Pure Vanilla está gritando?!)"
    pov "(Nunca lo había visto perder el control de esta manera...)"
    play music "audio/fondo_suave.ogg" volume 0.5 fadein 1.0 loop

    PV "No vuelvas a mencionar ese nombre con tu boca llena de mentiras."

    hide sm_19_l
    show sm_14_l at left 
    with dissolve
    SM "¿Por qué tanto dolor?" 
    SM "¿Te duele recordarla o te duele admitir frente a tu nuev[terminacion] amigu[terminacion] que le fallaste a quien más te importaba?"

    hide pv_22_r
    show pv_23_r at right 
    with dissolve
    PV "Yo... yo no le fallé a nadie..."

    hide sm_14_l
    show sm_9_l at left 
    with dissolve
    SM "¿De verdad?{w=0.5} porque desde donde yo miro, parece que tu especialidad es llegar siempre un par de segundos tarde."
    SM "Y lo más gracioso es que sigues repitiendo el ciclo!" 
    SM "Protegiendo, prometiendo... actuando como si esta vez el final fuera a ser diferente."
    SM "¿Vas a intentar salvarme a mí también ahora?"

    PV "No voy a permitir que sig—{nw}"
    hide sm_9_l        
    scene campo at temblor
    show sm_21_l at left 

    show pv_10_r at right 

    povH "¡YA BASTA LOS DOS!"
    povH "Esto es ridículo... ninguno de los dos se está escuchando." 
    povH "Se están comportando como niños heridos destruyendo todo a su paso."
    hide sm_21_l
    show sm_20_l at left 
    with dissolve
    SM "¿N-niños?..."

    hide pv_10_r 
    show pv_21_r at right 
    with dissolve
    PV "L-lo siento mucho..." 
    PV "No debiste presenciar este lado de mí, [povname]... perdoname."

    hide sm_20_l
    show sm_14_l at left
    with dissolve
    SM "Heh... yo diría que fue educativo." 
    SM "Es importante conocer a los héroes cuando se les cae la máscara ¿no crees?"

    povH "No...{w=0.5} esto no es “conocerse” esto es simplemente hacerse daño para sentirse mejor con uno mismo."

    SM "¿Y tú qué propones? ¿palabritas de la paz? ¿un discurso cursi y un abrazo?"
    SM "No es mi estilo, dulzura."

    jump campo_despues


label campo_despues:
    menu:
        "Proponer una solución":
            if ruta_sm < 3:
                $ ruta_sm += 1
            jump solucion
        "Ahuyentar a Shadow Milk":
            if ruta_pv < 4:
                $ ruta_pv += 1
            povH "¡Aléjate de aquí, no tienes nada que hacer aquí!"
            hide sm_14_l
            show sm_8_l at left 
            with dissolve
            SM "¿Eh? ¿me estás echando?" 
            SM "Qué adorable{w=1.0}, pero no creo qu-{nw}"
            hide pv_21_r
            show pv_22_r at right 
            with dissolve
            PV "Ya l[terminacion] oíste..."
            hide sm_8_l 
            show sm_16_l at left 
            with dissolve

            hide sm_16_l
            show sm_17_l at left
            with dissolve
            SM "¿Quiénes se creen que son ustedes para decirme qué hacer?"
            hide pv_22_r 
            show pv_21_r at right 
            with dissolve
            
            if ruta_sm  == 2:
                SM "Tú.... "
                SM "Ibas por buen camino [povname] peeeero tenías que arruinarlo con esa actitud tan molesta..."
                SM "Bien... me iré... pero esto{cps=8} NO ha terminado.{/cps}"

            else:

                SM "Disfruten de su pequeño... 'cuento de hadas' mientras puedan... {cps=8}esto NO ha terminado.{/cps}" 

            hide pv_21_r
            hide sm_17_l
            scene campo
            with fade
            show pv_21
            with dissolve
            pause 1.0
            PV "Se ha ido... al menos por ahora."
            
            pov "Pure Vanilla dejó escapar un suspiro largo, relajando los hombros mientras se giraba hacia mí con una mirada llena de preocupación y alivio."

            PV "No dejes que sus palabras te asusten." 
            PV "Aquí, conmigo... estás a salvo."

            povH "Hmm..."
            if picante_pv:  
                pov "Me sentí un poco agitad[terminacion] por lo que pasó... pero también aliviad[terminacion] de que se haya ido sin causar más problemas."
                hide pv_21
                show pv_17
                with dissolve
                pov "Pure Vanilla me miró con una sonrisa suave, pero no menciona... lo que sucedió anoche..."
                pov "(Supongo que no fue un sueño... y... yo tampoco sé cómo sentirme al respecto)"
                pov "No creo que sea buena idea volver a mencionarlo... pero definitivamente lo recordaré por un buen tiempo..."


            PV "Debemos volver al castillo, no es seguro quedarnos aquí por más tiempo, y no quiero que te pase nada malo."
            hide pv_21
            hide pv_17
            jump drama_pv


label solucion:

    povH "Propongo que paren, que dejen de atacarse como si eso fuera a resolver algo."

    SM "Nada va a cambiar."

    povH "Eso no lo sabes, solo estás asumiendo que será igual que antes."


    PV "Esto no es tan simple como parece."

    povH "Nunca dije que lo fuera, pero quedarse así tampoco ayuda a ninguno."

    hide sm_14_l
    show sm_5_l at left
    with dissolve
    SM "Ush... qué neci[terminacion] y terc[terminacion] que eres"

    povH "Entonces demuéstrame que estoy equivocad[terminacion]."

    SM "¿Hm??!"

    povH "Quédate aquí, en el castillo."

    pause 1.0
    hide pv_21_r
    show pv_20_r at right 
    with dissolve
    hide sm_5_l
    show sm_17_l at left 
    with dissolve
    SM "¿Qué...?"
    SM "¿Hablas en serio o solo estás improvisando?"

    povH "Sí, si tanto tienen que decirse entonces háganlo bien, sin juegos ni ataques innecesarios."

    PV "No creo que eso sea buena idea, no es alguien en quien se pueda confiar así."

    SM "No lo es... {w=0.5}así que {cps=2}NO{/cps}{w=0.5} gracias..."

    povH "Te niegas demasiado rápido, como si ya supieras el resultado."

    hide sm_17_l
    show sm_16_l at left 
    with dissolve
    SM "Porque lo sé, nada cambia realmente."

    hide pv_20_r
    show pv_21_r at right 
    with dissolve
    povH "Entonces quédate y compruébalo por ti mismo."

    SM "No tengo el más mínimo interés."

    povH "Puedo hacer que cambies de opinión."

    SM "...?"
    hide sm_16_l
    show sm_8_l at left 
    with dissolve
    SM "Heh... ten cuidado con lo que prometes, podrías terminar atrapad[terminacion] en algo que no entiendes."

    PV "Esto no es un juego."

    SM "Juego... juego...{w=0.5} ahora que lo mencionas... eso sí suena interesante~"

    jump iniciar_minijuego_sm