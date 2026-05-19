
label retroceder:

    pov "(No... esto no está bien, hay algo en este lugar que no encaja, algo que me está empujando a hacer algo que no quiero.)"
    pov "Di un paso hacia atrás, intentando apartar la mirada de la manzana, pero incluso eso se sentía difícil."

    SMsinnombre "¿Hm...?"
    SMsinnombre "¿Te vas... justo ahora?"

    pov "Su voz cambió apenas un poco, como si estuviera decepcionado, pero aún juguetón."

    pov "(No mires... no la mires otra vez... solo aléjate.)"

    pov "Retrocedí un poco más, con cuidado, sintiendo cómo el suelo crujía levemente bajo mis pies."

    SMsinnombre "Qué desperdicio... parecía que ibas a hacer algo interesante~"

    pov "Apreté los ojos por un momento, intentando ignorar la voz, ignorar la sensación de que algo me observaba desde todos lados."

    pov "Di otro paso atrás..."

    play sound "audio/madera.ogg" 
    pause 0.5

    pov "Y entonces lo sentí."
    stop sound

    pov "Una grieta bajo mi pie, una superficie inestable que no estaba ahí antes."

    pov "(¿Eh...?)"

    pov "Miré hacia abajo rápidamente, notando una abertura entre el suelo, como si el jardín no fuera más que una capa frágil sobre algo más."

    pov "(¿Esto... es una salida...?)"

    SMsinnombre "Si das otro paso..."

    pause 0.5

    SMsinnombre "...no podrás volver"

    pov "(No me importa... solo quiero salir de aquí.)"

    pov "Sin pensarlo más, cerré los ojos con fuerza y di el siguiente paso."

    scene fondonegro
    with dissolve
    stop music fadeout 1.0
    play music "audio/fondo.ogg" fadein 0.5

    pov "El suelo desapareció bajo mí otra vez, pero esta vez no sentí la caída como antes, fue más rápido, más brusco."

    pov "Corrí."

    pov "No sabía hacia dónde, no sabía si realmente había un camino, pero mis piernas se movían solas, como si huir fuera lo único que importara."

    pov "(No mires atrás... no escuches... solo sigue... sigue...)"

    pov "El aire cambió de repente, ya no era pesado ni silencioso, sino frío, más real."

    pov "Di un último paso—"

    play sound "audio/choque.ogg"
    scene pasillo_noche at temblor
    pause 1.0
    stop sound 
    pov "Y choqué contra algo... no, contra alguien."    
    PV "¡Oh—!"

    pov "Abrí los ojos de golpe, encontrándome frente a Pure Vanilla, que parecía igual de sorprendido por el impacto."

    show pv_19 
    with dissolve
    pov "(¿Pure Vanilla...? ¿aquí?)"   ########################################################################################  expresion de choque

    pov "Miré alrededor rápidamente, el jardín había desaparecido por completo."

    pov "Ahora estábamos en un pasillo del castillo... pero algo era diferente."

    pov "La iluminación era tenue, las sombras más largas... y el silencio más profundo."

    pov "(¿De noche...? ¿Cuándo pasó eso...?)"

    hide pv_19 
    show pv_21 
    with dissolve
    povH "L-lo siento... yo..."

    PV "¿Estás bien...? venías corriendo, casi no te detuviste."

    pov "(No puedo decirle lo del jardín... ni la voz... ni la manzana... ni siquiera sé si fue real.)"
    pov "(Pero... se sintió demasiado real como para ignorarlo.)"

    povH "Sí, yo... estaba un poco distraíd[terminacion], no me fijé por dónde iba."

    pov "Pure Vanilla me observó por un momento más, como si intentara notar algo más allá de mis palabras."
    hide pv_21 
    show pv_5 
    with dissolve
    PV ".{w=0.5}.{w=0.5}.{w=1.0} {nw}"

    PV "Ya veo..."

    pov "(No me cree del todo... o tal vez sí, pero no quiere presionar.)"

    PV "Aun así... te ves algo agitad[terminacion]."
    PV "Dime, ¿has dormido bien desde que llegaste al reino...?"

    pov "(Dormir... ni siquiera estoy seguro de cuánto tiempo ha pasado desde que llegué.)"
    pov "(Y después de lo de hace un momento... no sé si podría dormir aunque quisiera.)"

    povH "Sí... bueno, más o menos, aún me estoy acostumbrando a todo esto."

    pov "Desvié ligeramente la mirada, evitando entrar en más detalles de los necesarios."

    pov "(No quiero hablar de eso... no ahora.)"

    povH "De hecho... hay algo que quería preguntarte."

    PV "¿Hm?"

    povH "Desde que llegué al reino hay muchas cosas que no entiendo del todo, y pensé que tal vez podrías explicarme algunas."

    hide pv_5
    show pv_8 
    with dissolve
    pov "Su expresión cambió suavemente, dejando de lado la preocupación para centrarse en lo que decía."

    PV "Claro... haré lo posible por ayudarte."

    PV "Pero... no creo que este sea el mejor lugar para hablar de eso."

    pov "Miró alrededor del pasillo, como si buscara un sitio más tranquilo."

    PV "Ven conmigo."

    $ escapo_sm = True
    jump conversacionpv



label descansar:  

    pov "(Pure Vanilla dijo que descansara.)"
    pov "(Tal vez tenga razón, mi cabeza todavía da vueltas.)"
    pov "Me recosté lentamente sobre la cama."
    pov "Las sábanas eran suaves y olían ligeramente a vainilla."
    pov "(Solo cerraré los ojos un momento...)"
    
    scene fondonegro
    with fade
    stop music fadeout 1.0
    play music "audio/inicio.ogg" volume 0.5 fadein 1.0 loop
    pov "El silencio del castillo era profundo y a lo lejos, se escuchaba el eco de los gnomos trabajando."
    pov "Al principio solo era silencio, pero poco a poco algo comenzó a sentirse...{w=0.5}{color=#2764af} extraño{/color}"
    pov "Una sensación fría recorrió mi espalda como si alguien estuviera observándome desde algún lugar que no podía ver." 
    pov "Intenté moverme, pero mi cuerpo no respondía y entonces los susurros comenzaron. "
    SMsinnombre "{cps=8}Oh?... ¿qué es lo que tenemos aquí?~{/cps}{nw}"
    pov "?!..."
    pov "No podía entenderlo del todo esas palabras." 
    pov "Eran apenas fragmentos, voces suaves que parecían deslizarse entre mis pensamientos."
    SMsinnombre "{wave=4,30,#82b0ffa9}Curioso...{/wave}"
    pov "La voz no sonaba cercana pero tampoco distante."
    SMsinnombre "{cps=8}Esto será interesante...{/wave}"
    pov "Sentí un escalofrío por todo mi cuerpo, como si alguien estuviese colocando todo su peso encima de mí, quise despertar, pero el sueño se volvía cada vez más pesado."
    pause 1.5
    stop music fadeout 1.0
    scene dormitorio_noche at temblor
    pause 1.0
    play music "audio/fondo.ogg" volume 0.2 fadein 1.0 loop
    pov "Abrí los ojos de golpe y no habia nadie conmigo." 
    pov "Mi respiración era agitada y mi corazón latía con fuerza."
    pov "Durante unos segundos no entendí dónde estaba y luego recordé."
    pov "El castillo{w=0.5}, Pure Vanilla.{w=0.5} La habitación estaba iluminada por una tenue luz azul de la noche."
    pov "(Solo fue un sueño... pero se sintió demasiado real.)"
    pov "Me senté en la cama, intentando ordenar mis pensamientos." 
    pov "Había muchas cosas que todavía no entendía."
    pov "(Tal vez deba salir a caminar un poco... para despejar mi mente.)"

    scene pasillo_noche
    with dissolve
    pov "Salí al pasillo todavía con el corazón acelerado por la pesadilla." 
    pov "Mi mente seguía revuelta, y lo único que quería era ver a alguien más."
    pov "Di un par de pasos rápidos hacia el corredor {w=0.5}y en el siguiente instante..."

    play sound "audio/choque.ogg"
    scene pasillo_noche at temblor
    pause 1.0
    stop sound 
    povH "¡Ah—!"
    pov "Retrocedí un paso, llevándome una mano a la frente." 

    show pv_19 
    with dissolve
    pov "Había chocado con Pure Vanilla...{w=0.5} ¿qué hace caminando por aquí a estas horas?" ########################################################################################  expresion de choque

    PV "Veo que descansaste... y despertaste con bastante energía."

    povH "¡Lo siento! no estaba mirando por dónde iba."
    pov "Me acomodé un poco, todavía algo avergonzad[terminacion]." 

    hide pv_19 
    show pv_21 
    with dissolve

    PV "No te preocupes [povname]. "
    PV "Aunque debo admitir que no esperaba que salieras de la habitación de forma tan... abrupta."
    povH "Sí... lo siento, no fue mi intención."
    pov "Dudé un momento." 
    pov "La pesadilla seguía rondando en mi cabeza."
    povH "Yo... {w=0.5}tuve un sueño extraño y cuando desperté... no pude volver a dormirme."
    hide pv_21 
    show pv_5 
    with dissolve
    PV "Ya veo."

    pov "Hubo un breve silencio en el pasillo y aproveché ese momento para hacerle las preguntas que llevaban rato dando vueltas en mi mente."
    povH "Oye... Pure Vanilla antes mencionaste algo sobre bestias.{w=0.5} ¿qué eran o son exactamente?"

    PV "Las bestias...{w=0.5} son criaturas que no pertenecen a este reino." 
    PV "Hace mucho tiempo fueron desterradas a un continente lejano."

    povH "¿Y la guerra? escuché que hubo una hace poco ¿también fue por ellos?"

    PV "...{w=0.5} Sí." 
    PV "Hace aproximadamente tres meses."

    pov "Sentí un pequeño escalofrío recorrer toda mi columna vertebral...{w=0.5} si es que tengo una"
    povH "¿Entonces siguen existiendo?" 
    povH "¿Podrían volver?"
    pov "Pure Vanilla levantó la mirada hacia mí otra vez y por primera vez parecía un poco incómodo por mis preguntas."

    PV "Eso es… difícil de decir." 
    PV "Por ahora la situación está bajo control."

    pov "Noté que su tono intentaba mantenerse tranquilo." 
    pov "Pero también parecía querer terminar el tema."
    povH "¿Y cómo son? las bestias, digo... ¿son muy peligrosas?"

    PV "Tienes muchas preguntas, supongo que es normal después de todo, este lugar debe resultarte muy confuso."
    PV "Si quieres... {w=0.5} podemos hablar de eso con más calma."
    PV "Pero no en medio del pasillo ¿esta bien?"

    povH "Tienes razón..."

    PV "Descuida... ven conmigo"
    hide pv_5 
    with dissolve   
    jump conversacionpv

















label conversacionpv:
    scene balcon
    with dissolve
    pause 1.0    
    pov "Seguí los pasos de Pure Vanilla por los pasillos, el silencio de la noche hacía que todo se sintiera más cerrado, pero finalmente llegamos a un pequeño balcón."
    pov "Pure Vanilla caminó hasta el borde, apoyando suavemente una mano mientras miraba hacia el exterior, las estrellas apenas iluminaban su silueta" 
    pov "Por un momento, pareció más cansado de lo que quería mostrar, dejando escapar un suspiro antes de girarse hacia mí con una leve sonrisa."

    scene balcon_d
    with dissolve

    PV "Ahora sí... puedo responder a todas tus preguntas con más tranquilidad, sin interrupciones ni prisas... ¿qué deseas saber?"

default menu_estado = 0


label inicio_menu:

    menu:

        "La guerra" if menu_estado == 0:
            $ menu_estado = 1

            scene balcon_b
            with dissolve
            povH "Entonces... la guerra que mencionaste antes, ¿qué fue lo que pasó realmente?, porque no sonaba como algo pequeño."

            scene balcon_a
            with dissolve
            PV "Hace unos meses... una galleta conocida como Galleta Dark Enchantress intentó conquistar el mundo de las galletas, su poder creció hasta un punto aterrador, tanto que dejó de parecer una simple galleta y se convirtió en algo mucho más cercano a una bruja."
            PV "Su ejército avanzó sin detenerse, atravesando reinos completos y dejando destrucción a su paso, pero al final... no luchamos solos."
            PV "Mis amigos y yo nos reunimos, y muchas otras galletas de distintos reinos también se unieron a la batalla, todos peleamos juntos... aunque perdí a alguien importante en el proceso, fue gracias a ese sacrificio que logramos detenerla."

            scene balcon_e
            with dissolve
            povH "Entonces... ¿todo terminó ahí?, ¿de verdad ya no hay peligro?"

            scene balcon_c
            with dissolve
            PV "Por ahora... sí, la paz regresó al mundo, aunque no siempre es tan permanente como nos gustaría creer."

            jump inicio_menu



        "Las galletas Bestias" if menu_estado == 1:
            $ menu_estado = 2
            jump galletas_bestias


label galletas_bestias:

    scene balcon_e
    with dissolve
    povH "¿Y las bestias?... ¿qué son exactamente?, porque no suena a algo normal."

    scene balcon_a
    with dissolve
    PV "Las Galletas Bestia son entidades muy antiguas, incluso más que la mayoría de los reinos actuales, cada una posee una mermelada de alma, una fuente de poder extremadamente poderosa."
    PV "En su origen... eran guardianes de ese poder, pero con el tiempo, algo cambió, ese mismo poder comenzó a corromperlos hasta convertirlos en lo que ahora conocemos como Bestias."
    PV "Seres inestables, peligrosos... y difíciles de detener."

    scene balcon_f
    with dissolve
    pov "(¿De verdad existían galletas así?... supongo que tuve suerte de no haber visto algo como eso de cerca.)"
    povH "¿Tú llegaste a enfrentarte a alguno de ellos?"

    PV "..."

    scene balcon_a
    with dissolve
    PV "Sí... sabía de la existencia de todos ellos, pero con quien realmente me enfrenté fue alguien llamado... {color=#06499b}Shadow Milk.{/color}"
    PV "Él... era la otra mitad de mi mermelada de alma."

    scene balcon_f
    with dissolve
    povH "¿La otra mitad?... ¿te refieres a esa joya que llevas?"

    scene balcon_a
    with dissolve
    PV "Sí, nuestros poderes provienen del mismo origen, durante mucho tiempo nuestras existencias estuvieron conectadas... por eso fui yo quien tuvo que detenerlo."

    scene balcon_e
    with dissolve
    povH "¿Y qué pasó con él y las demás bestias?... ¿murieron?"

    scene balcon_a
    with dissolve
    PV "No... nada de eso, fueron desterrados al continente de Bestias Levaduras, separé los territorios para mantenerlos alejados... pero aún así..."
    PV "A veces...{color=#550b0b} puedo sentirlo.{/color}"

    scene balcon_e
    with dissolve
    povH "¿Sentirlo?... si está desterrado, ¿cómo es posible eso?"

    scene balcon_f
    with dissolve
    PV ".{w=0.5}.{w=0.5}.{w=1.0} {nw}"

    scene balcon_c
    with dissolve
    PV "No me refería exactamente a eso... es más complicado de explicar..."

    scene balcon
    with dissolve
    PV ".{w=0.5}.{w=0.5}.{w=1.0} {nw}"

    povH "Pure Vanilla... ¿puedes sentir a Shadow Milk?"

    PV ".{w=0.5}.{w=0.5}.{w=1.0} {nw}"

    povH "Entonces eso significa que... ¿no está sellado?"

    PV "No... {w=0.5}{color=#550b0b}Shadow Milk está en este reino.{/color}"

    povH "¿Aquí...?"

    scene pvbalcon_b
    with dissolve
    PV "Puedo sentir su presencia... pero no sé dónde está exactamente, y eso es lo que más me preocupa."
    PV "No debería haberte contado esto..."

    scene pvbalcon_a
    with dissolve
    povH "¿Por qué no?"

    scene pvbalcon_b
    with dissolve
    PV "Porque fue un error... uno que nunca debió ocurrir."
    PV "Yo fui quien creó el sello, quien separó los continentes para mantenerlos alejados... pero nunca estuve completamente satisfecho de que fuera la única solución."
    PV "Siempre pensé que tal vez... si el mundo cambiaba... ellos también podrían hacerlo."

    scene pvbalcon_a
    with dissolve
    povH "¿Intentaste traerlo de vuelta...?"

    scene pvbalcon_b
    with dissolve
    PV "{sc=3}Sí.{/sc}"
    PV "Solo a él... porque era a quien mejor conocía, quería que viera el mundo en paz, creí que tal vez... podría cambiar."
    PV "Pero me equivoqué... y él escapó de mi control."
    PV "Nadie sabe esto... ni siquiera Ginger Brave, todos confían en mí, creen que siempre hago lo correcto... si supieran la verdad, probablemente se sentirían traicionados."

    scene pvbalcon_a
    with dissolve
    povH "Pero no lo hiciste con malas intenciones..."

    scene pvbalcon_b
    with dissolve
    PV "Eso no cambia el resultado... si algo ocurre, será mi responsabilidad."

    show balcon_video
    with dissolve
    pause 0.5

    pov "(Las luciérnagas... el ambiente cambió un poco, pero su expresión sigue siendo pesada... tal vez debería decir algo.)"
    povH "Pure Vanilla..."



menu:

        "Consolarlo":
            if ruta_pv < 2:
                $ ruta_pv += 1
            stop music fadeout 1.0
            play music "audio/fondo_suave.ogg" volume 0.2 fadein 1.0 loop
            povH "No puedo imaginarte tomando una decisión por egoísmo, si elegiste ese camino... fue porque tu corazón realmente anhelaba un futuro mejor para todos." 
            povH "Tu bondad no es un error."
            
            PV "Aun así tal vez fui demasiado ingenuo."
            povH "Quizás lo fuiste, pero esa ingenuidad es solo el reflejo de que aún crees en la luz de los demás... y eso es algo que el mundo necesita, no algo de lo que debas avergonzarte."

            show balcon_video_e
            with dissolve
            PV ".{w=0.5}.{w=0.5}.{w=1.0} {nw}"

            show balcon_video_c
            with dissolve
            hide balcon_video_e
            voice "audio/voz_pv/pv_balcon_a.ogg" 
            PV "Mmm... hay algo en ti..." 

            voice "audio/voz_pv/pv_balcon_b.ogg" 
            PV "Eres un poco... diferente." 


            show balcon_video_b
            with dissolve
            hide balcon_video_c
            povH "Jeje... ¿diferente en el buen sentido? ¿o debería empezar a preocuparme por mi reputación ante el rey Vanilla?"

            show balcon_video_c
            with dissolve
            hide balcon_video_b
            voice "audio/voz_pv/pv_balcon_c.ogg"
            PV "No es algo malo, en serio..."

            voice "audio/voz_pv/pv_balcon_d.ogg" 
            PV "Es solo que... la mayoría de las personas, cuando escuchan algo así... tienden a juzgar sin pensarlo."

            voice "audio/voz_pv/pv_balcon_e.ogg" 
            PV "Pero tú... solo intentas consolarme."


            show balcon_video_e
            with dissolve
            hide balcon_video_c
            povH "Bueno, alguien tenía que recordarte lo que vales, ¿no? no podía dejar que cargaras con todo ese peso tú solo."

            show balcon_video_c
            with dissolve
            hide balcon_video_e
            voice "audio/voz_pv/pv_balcon_f.ogg" 
            PV "Gracias... supongo que necesitaba decírselo a alguien"

            voice "audio/voz_pv/pv_balcon_g.ogg" 
            PV "Y me alegra que hayas sido tú."


            show balcon_video_c
            with dissolve
            hide balcon_video_d
            voice "audio/voz_pv/pv_balcon_h.ogg" 
            PV "Hace tiempo que no veía algo así..."

            voice "audio/voz_pv/pv_balcon_i.ogg"
            PV "Son bonitas... ¿Verdad?{w=2.0} las luciérnagas"


            show balcon_video_b
            with dissolve
            hide balcon_video_c
            povH "Son hermosas..."

            show balcon_video_c
            with dissolve
            hide balcon_video_b
            voice "audio/voz_pv/pv_balcon_j.ogg"
            PV "Pero creo que... no las estaría disfrutando tanto si no estuvieras aquí conmigo."

            show balcon_video_b
            with dissolve
            hide balcon_video_c
            pov "(Siento como si el tiempo se hubiera detenido... mi pecho se aprieta con una calidez extraña, como si las luciérnagas hubieran escapado del jardín para revolotear dentro de mi estómago.)"
            pov "No sé cuánto tiempo nos quedamos ahí, atrapados en ese silencio compartido, pero cuando finalmente regresamos al pasillo, el mundo se sentía un poco más brillante."

            hide balcon_video_b
            stop music fadeout 1.0
            jump pasillo


        "No decir nada":
            pov "(No sé qué decir... y tal vez lo peor sería decir algo incorrecto ahora mismo, así que mejor darle espacio.)"

            scene pasillo_noche
            with dissolve

            pov "El pasillo estaba en silencio, mucho más que antes, y cada paso que daba parecía resonar más de lo normal en la oscuridad."
            pov "(¿Habrá sido buena idea dejar la conversación así...?)"
            pov "(No dejo de pensar en lo que dijo... ni en cómo lo dijo.)"

            scene dormitorio_noche
            with dissolve

            pov "Entré a mi habitación lentamente, cerrando la puerta detrás de mí mientras el silencio volvía a envolver todo."
            jump rechazar_biblioteca

label rechazar_biblioteca:
    pov "(Debería dormir... pero mi mente no se detiene.)"
    pov "(¿Esa galleta bestia está libre?... ¿en este mismo reino?)"
    pov "(Supongo que eso explica por qué me sentía observad[terminacion] desde antes...)"

    pov "(Cómo era su nombre...)"
    pov "(Shadow...?)"
    stop music
    povH "{size=35}{cps=8}Shadow...Milk{/cps}{/size}"

    pause 0.5
    play music "audio/inicio.ogg" volume 0.5 fadein 1.0 loop

    if escapo_sm:
        
        voice "audio/voz_sm/sm_cuarto_a.ogg"
        SMsinnombre "¿Siiii?~"


        voice "audio/voz_sm/sm_cuarto_b.ogg" 
        SMsinnombre "Qué curiosidad tan jugos- ¿ehh? un momento..." 


        voice "audio/voz_sm/sm_cuarto_c.ogg" 
        SMsinnombre "Yo te recuerdo... eres la galletita que huyó de mí, ¿verdad? me dejaste totalmente solito en mi jardín."

        pov "(Siento un escalofrío... esa voz suena como mil cristales rompiéndose al mismo tiempo.)"

        voice "audio/voz_sm/sm_cuarto_d.ogg" 
        SMsinnombre "Cerraste los ojos y corriste sin mirar atrás... ¿de verdad pensaste que un simple parpadeo bastaría para borrarme? ¿A MI? ¡HA!"


        jump sm_dormitorio
    
    SMsinnombre "¿Siiii?~"
    SMsinnombre "Qué curiosidad tan jugosa ¿verdad?" 
    jump sm_dormitorio
