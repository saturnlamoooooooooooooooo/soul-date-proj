label no_fin:
    scene dormitorio_noche_sinojo at temblor
    pov "hmm?!..."
    pov "(Había olvidado eso...)"
    pov "(Ya no puedo dormir...)"
    pov "Me froto los ojos con calma y me levanto de la cama... no sé que hora es... pero necesito tomar algo..."
    
    scene pasillo_noche
    with dissolve
    pov ".{w=0.5}.{w=0.5}.{w=1.0} {nw}"
    pov "(Que silencioso...)"

    scene cocina_noche
    with dissolve
    pov "Busco por los estantes algo para tomar... y solo hay té..."
    pov "(Algo es algo...)"
    pov "Me preparo un suave té dulce y caliente... mi mente perdida en... esos pensamientos"
    pov "(Hmm...)"

    if pesadilla_picante_pv:
        jump a_solas_pv
    elif pesadilla_picante_sm:
        jump a_solas_sm
    elif ambos_ok:
        jump a_solas

label a_solas_pv:
    pov "(Pure Vanilla...)"
    pov "(¿No eres tan puro verdad?...)"

    play sound "audio/puerta.ogg"
    pov "(.{w=0.5}.{w=0.5}.{w=1.0} {nw})"
    scene cocina_noche at temblor
    povH "HMm¡?..."
    stop sound
    PV "L-lo siento... solo... solo quería algo de té..."
    pov "(¿¡Pure Vanilla?!...)"

    scene solas_pv_a
    with dissolve
    povH "Ugh... amm... si... está por allá"
    pov "Me sentí muy nervios[terminacion] de repente... sentí un ligero rubor en mis mejillas..."

    scene solas_pv_b
    with dissolve
    PV "¿Estas bien?..."

    scene solas_pv_a
    with dissolve
    povH "A-ah?... s-si por su puesto que estoy bien..."
    povH "Solo.. tomo algo... es todo"

    scene solas_pv_b
    with dissolve
    PV "Tampoco podías dormir ¿verdad?..."
    
    scene solas_pv_a
    with dissolve
    pov "S-sí... supongo que es el frío de la noche."

    scene solas_pv_b
    with dissolve
    PV "Te entiendo"
    PV "Sabes..."

    scene solas_pv_c
    with dissolve
    pov "Noto cómo Pure Vanilla se acerca lentamente para alcanzar una taza del anaquel, acortando la distancia..."
    pov "(¡Está demasiado cerca otra vez!... mi corazón va a saltar de mi pecho...)"

    scene solas_pv_d
    with dissolve
    PV "Lo de anoche... en la habitación..."
    PV "Quería hablar contigo sobre eso... ofrecerte mis disculpas"

    scene solas_pv_e
    with dissolve
    pov "Pure Vanilla baja la mirada mientras un rubor intenso cubre su rostro... esta nervioso tanto cómo yo"

    scene solas_pv_d
    with dissolve
    PV "Fui un egoísta." 
    PV "Me dejé llevar por... por lo mucho que me gusta estar a tu lado." 
    PV "No debí ser tan atrevido contigo siendo mi invitad[terminacion]."

    scene solas_pv_e
    with dissolve
    povH "Pure Vanilla... yo..."
    povH "S-solo me tomaste por sorpresa..."

    scene solas_pv_d
    with dissolve
    PV "Lo sé... y por eso no he podido cerrar los ojos en toda la noche."
    PV "Me asusté de mí mismo..." 
    PV "Me asusté de lo mucho que anhelo cuidarte, de lo mucho que mi alma parece buscarte en cuanto te pierdo de vista."

    scene solas_pv_e
    with dissolve
    pov "(Sus palabras son tan sinceras... siento un nudo en la garganta...)"

    scene solas_pv_d
    with dissolve
    PV "Eres mi invitad[terminacion], pero a veces olvido que el mundo existe cuando estoy contigo." 
    PV "Solo quería... protegerte, pero mi corazón se aceleró de una forma que no pude controlar."
    PV "No quiero que me tengas miedo, ni que te sientas incómod[terminacion] en mi hogar." 
    PV "Eres lo más preciado que ha cruzado estas puertas en mucho tiempo."

    scene solas_pv_e
    with dissolve
    povH "No te tengo miedo... es solo que... nunca nadie me había mirado con tanta devoción."

    scene solas_pv_f
    with dissolve
    voice "audio/voz_pv/solas_pv_a.ogg"
    PV "Entonces déjame decirte esto, aunque sea una noche de desvelo..."

    scene solas_pv_g
    with dissolve
    pause 1.0
    voice "audio/voz_pv/solas_pv_b.ogg"
    PV "No importa cuántas noches pasen, siempre estaré aquí para velar tu sueño..." 
    voice "audio/voz_pv/solas_pv_c.ogg"
    PV "No como un rey, sino como alguien que simplemente no puede evitar amarte con cada fibra de su ser."

    pov "Pure Vanilla se inclinó... su frente contra la mía, un gesto lleno de paz y entrega absoluta." 
    pov "Siento el calor de su respiración y la seguridad de que... en este momento yo soy lo único que importa en su universo."

    pov "(Me siento tan amad[terminacion]... tan a salvo...)"

    voice "audio/voz_pv/solas_pv_d.ogg"
    PV "Quédate un momento así conmigo... solo un momento más."

    if femenino:
        scene solas_pv_abrazo_f_b
        with dissolve
    if masculino:
        scene solas_pv_abrazo_m_b
        with dissolve
    pov "Mis brazos se elevan para hundirme en su cuerpo en un cálido abrazo." 
    pov "Pure Vanilla tarda apenas un segundo en reaccionar, correspondiendo el abrazo con más firmeza y cariño."
    pov "(Es tan cálido... puedo escuchar los latidos de su corazón, van al mismo ritmo que los míos...)"

    if femenino:
        scene solas_pv_abrazo_f_a
        with dissolve
    if masculino:
        scene solas_pv_abrazo_m_a
        with dissolve
    voice "audio/voz_pv/solas_pv_e.ogg"
    PV "Gracias por no alejarte... necesitaba saber que seguíamos siendo 'nosotros'."

    if femenino:
        scene solas_pv_abrazo_f_b
        with dissolve
    if masculino:
        scene solas_pv_abrazo_m_b
        with dissolve
    pov "Pure Vanilla apoya su mejilla sobre mi, suspirando con un alivio profundo que hace que sus hombros finalmente se relajen."

    scene solas_pv_i
    with dissolve
    voice "audio/voz_pv/solas_pv_f.ogg"
    PV "Debes descansar... no quiero que el cansancio nuble tu brillo mañana."

    scene solas_pv_h
    with dissolve
    povH "Tú también deberías dormir Pure Vanilla." 
    povH "Prometo que estaré bien."

    scene solas_pv_i
    with dissolve
    voice "audio/voz_pv/solas_pv_g.ogg"
    PV "Dormiré tranquilo sabiendo que me has perdonado."

    scene solas_pv_h
    with dissolve
    pov "Dejé la taza de té a medio beber, sin necesidad de terminarlo..."

    scene pasillo_noche
    with dissolve
    show pv_24
    with dissolve
    voice "audio/voz_pv/solas_pv_h.ogg"
    PV "Buenas noches... que los sueños sean tan amables contigo como tú lo has sido conmigo."
    povH "Buenas noches, Pure Vanilla..."
    hide pv_24  
    scene dormitorio_noche_sinojo
    with dissolve
    pov "(Me siento ta... bien)"
    pov "(Ya puedo dormir un poco más tranquil[terminacion])"

    scene fondonegro
    with dissolve
    pov "(Mañana será otro día...)"

    scene fondonegro
    with dissolve
    stop music fadeout 0.5
    $ persistent.finales.append("pv_3")


    jump creditos
    
label a_solas_sm:
    pov "(Shadow Milk...)"
    play sound "audio/puerta.ogg"
    pov "(.{w=0.5}.{w=0.5}.{w=1.0} {nw})"
    scene cocina_noche at temblor
    povH "HMm¡?..."
    stop sound
    scene solas_sm_a
    with dissolve
    SM ".{w=0.5}.{w=0.5}.{w=1.0} {nw}"

    scene solas_sm_b
    with dissolve
    SM "No eres [articulo] únic[terminacion] que no puede dormir ¿verdad?..."
    SM "¿Qué bebes?"

    scene solas_sm_a
    with dissolve
    pov "Me sentí muy nervios[terminacion] de repente... sentí un ligero rubor en mis mejillas..."

    scene solas_sm_c
    with dissolve
    SM "¿Te fuiste a marte?"

    scene solas_sm_a
    with dissolve
    povH "S-solo es algo de té... no es nada."

    scene solas_sm_b
    with dissolve
    SM "Vaya... tan simple como siempre." 
    SM "Aunque tus mejillas dicen que estás pensando en otra cosa... ¿no?"
    SM "¿Sigues dándole vueltas... a lo de antes?" 
    SM "Debo decir que tienes una piel muy... fácil de marcar." 
    SM "Fue un experimento fascinante."

    scene solas_sm_a
    with dissolve
    povH "¡Shadow Milk! no deberías... no estuvo bien."

    scene solas_sm_c
    with dissolve
    SM "No estuvo bien... ¿o no estuvo previsto?"
    SM "Ahora me miras como si fuera un monstruo por lo del armario, pero antes... no te alejaste." 
    SM "Y eso es lo que no me deja dormir..."

    scene solas_sm_a
    with dissolve
    pov "(Su voz suena diferente... más baja...)"

    povH "Me asustaste, eso es todo... no sabía que podías ser tan... impulsivo."

    scene solas_sm_b
    with dissolve
    SM "Ni yo tampoco."

    scene solas_sm_a
    with dissolve    
    SM ".{w=0.5}.{w=0.5}.{w=1.0} {nw}"
    pov "(Ya debería irme de nuevo a dormir...)"

    scene solas_sm_e at temblor
    play sound "audio/detener.ogg"
    pov "(¡?...)"
    stop sound
    scene solas_sm_d
    with dissolve    
    SM "No te vallas aún... y-yo... no..."
    voice "audio/voz_sm/solas_sm_a.ogg"
    SM "No suelo perder el control... pero cuando estoy cerca de ti, todo se vuelve un desastre." 
    voice "audio/voz_sm/solas_sm_b.ogg"
    SM "Me irrita lo mucho que ocupas mis pensamientos, incluso cuando trato de ignorarte."
    voice "audio/voz_sm/solas_sm_c.ogg"
    SM "No me pidas que me arrepienta de haberte tocado, porque no puedo hacerlo."

    scene solas_sm_e
    with dissolve    
    pov "(Qué le sucede?... acaso es en serio?)"
    pov "Siento su agarre en mi mano para no irme aún, agarre la cual suavizó..."

    if femenino:
        scene solas_sm_mano_f_a
        with dissolve
        pause 1.5
    if masculino:
        scene solas_sm_mano_m_a
        with dissolve
        pause 1.5

    pov "Entrelazó sus dedos con los mios... se veía nervioso..."

    if femenino:
        scene solas_sm_mano_f_b
        with dissolve    
    if masculino:
        scene solas_sm_mano_m_b
        with dissolve
    voice "audio/voz_sm/solas_sm_d.ogg"
    SM "Pero... lo que sí lamento... es hacerte sentir como un simple juguete." 
    voice "audio/voz_sm/solas_sm_e.ogg"
    SM "Porque no lo eres..."

    if femenino:
        scene solas_sm_mano_f_a
        with dissolve
    if masculino:
        scene solas_sm_mano_m_a
        with dissolve

    pov "(¿Él intenta ser honesto?...)"

    if femenino:
        scene solas_sm_mano_f_b
        with dissolve    
    if masculino:
        scene solas_sm_mano_m_b
        with dissolve
    voice "audio/voz_sm/solas_sm_f.ogg"
    SM "Solo... no me mires con miedo..." 
    voice "audio/voz_sm/solas_sm_g.ogg"
    SM "Prefiero que me odies a que me tengas miedo." 
    voice "audio/voz_sm/solas_sm_h.ogg"
    SM "Porque aunque no sepa cómo decir estas cosas... me importa que estés aquí."
    voice "audio/voz_sm/solas_sm_i.ogg"
    SM "Quédate un rato más... no quiero volver a esa habitación vacía todavía."

    if femenino:
        scene solas_sm_mano_f_a
        with dissolve
    if masculino:
        scene solas_sm_mano_m_a
        with dissolve
    pov "(Nunca pensé verlo así... tan vulnerable, tan... real.)"
    pov "Parece que quiere decir algo más, pero su orgullo le hace guardar silencio." 
    pov "Solo me da un apretón suave en la mano antes de soltarla por completo."

    scene cocina_noche
    with dissolve
    show sm_15 
    with dissolve
    voice "audio/voz_sm/solas_sm_j.ogg"
    SM "Ya es tarde... si te quedas aquí más tiempo, mañana parecerás un fantasma por los pasillos."
    povH "Tú también deberías descansar Shadow Milk..." 
    povH "Gracias por... por hablar conmigo."

    voice "audio/voz_sm/solas_sm_k.ogg"
    SM "No te acostumbres... mañana volveré a ser una molestia."
    povH "Hehe... puedo con eso"

    hide sm_15
    show sm_18
    with dissolve
    pov "Shadow Milk me devolvió la sonrisa, dejé la taza de té a medio beber... y caminamos al pasillo"
    hide sm_18
    scene pasillo_noche
    with dissolve

    hide sm_18
    show sm_12
    with dissolve
    SM "Duerme bien.. y... por si te lo preguntabas, no me arrepiento de nada de lo que pasó, pero me alegra que estemos bien ahora."
    SM "Hasta mañana."
    hide sm_12
    with dissolve    
    pause 1.0
    pov "(Es una molestia... pero es mi molestia favorita.)"

    scene dormitorio_noche_sinojo
    with dissolve
    pov "(Me siento ta... bien)"
    pov "(Ya puedo dormir un poco más tranquil[terminacion])"

    scene fondonegro
    with dissolve
    pov "(Mañana será otro día...)"

    scene fondonegro
    with dissolve
    stop music fadeout 0.5
    $ persistent.finales.append("sm_3")

    jump creditos

label a_solas:
    pov "(Hmm... estos dos...)"

    play sound "audio/puerta.ogg"
    pov "(.{w=0.5}.{w=0.5}.{w=1.0} {nw})"
    scene cocina_noche at temblor
    povH "HMm¡?..."
    stop sound
    pov "(¿Hay alguien más aquí...?)"

    PV "L-lo siento... solo... solo quería algo de té..."
    
    scene solas_pv_a
    with dissolve
    pov "(¿¡Pure Vanilla!?...)"

    povH "Ah— n-no, está bien... la tetera está por allá..."

    pov "De repente, un ligero calor sube a mis mejillas."
    pov "No esperaba encontrarme con él aquí... a esta hora."

    scene solas_pv_b
    with dissolve
    PV "¿Estás bien...?"
    PV "Pareces un poco... nervios[terminacion]."

    scene solas_pv_a
    with dissolve
    povH "Y-yo... umm... es que—"

    SM "¿Por qué tanto ruido...?"

    scene solas_d
    with dissolve

    SM "Al parecer... no fui el único que no pudo dormir."

    povH "S-Shadow Milk..."
    povH "Sí... estábamos... solo tomando algo de té."

    scene solas_a
    with dissolve
    PV "Shadow Milk..."
    PV "¿También buscabas algo para despejar la mente?"

    scene solas_d
    with dissolve
    SM "...algo así."

    scene solas_a
    with dissolve
    PV "Puedes acompañarnos... si quieres."

    scene solas_f
    with dissolve
    pov "Pure Vanilla lo dice con amabilidad, preparando tazas de té para Shadow Milk y él mismo."
    pov "Shadow Milk acepta la invitación y la taza de té sin decir nada."
    pov "(Ahora sí... ninguno parece querer irse...)"
    pov "El vapor del té asciende entre nosotros, envolviendo el ambiente en una calidez suave."

    voice "audio/voz_pv/cocina_pv_a.ogg"
    PV "Así que... no podias dormir tampoco... ¿verdad [povname]?" ########## aquiii van las voces!!
    povH "N-no..."
    povH "Daba vueltas en la cama... pero mi mente no se quedaba quieta."
    SM ".{w=0.5}.{w=0.5}.{w=1.0} {nw}"

    scene solas_e
    with dissolve
    voice "audio/voz_sm/cocina_sm_a.ogg"
    SM "Se te nota."

    povH "Oye... tampoco estoy tan mal."

    voice "audio/voz_sm/cocina_sm_b.ogg"
    SM "Un poco sí."

    scene solas_f
    with dissolve
    pov "Una pequeña risa escapa entre los dos... pero no me molesta en lo absoluto, es mejor que el silencio de la madrugada"

    voice "audio/voz_pv/cocina_pv_c.ogg"
    PV "Es normal sentirse así, después de un día tan inusual"

    povH "Hehe si... y este té ayuda más de lo que esperaba."
    pov "Doy un sorbo a mi té... el calor ayuda a aflojar el nudo en mi pecho."

    povH "...esto ayuda más de lo que esperaba."
    
    voice "audio/voz_pv/cocina_pv_d.ogg"
    PV "Me alegra..."
    voice "audio/voz_pv/cocina_pv_e.ogg"
    PV "A veces lo simple es más que suficiente"

    voice "audio/voz_sm/cocina_sm_c.ogg"
    SM "O te da una razón para no volver a la cama todavía"
    voice "audio/voz_sm/cocina_sm_d.ogg"
    SM "Es mejor que estar... solo"

    povH "(Tiene razón...)"
    pov "Sin darme cuenta... una pequeña sonrisa se dibuja en mis labios."
    pov "(Esto no es lo que esperaba cuando vine por té...)"
    
    pov "Siento a Pure Vanilla a mi lado... su presencia es cálida... tranquila..."
    pov "También a Shadow Milk... firme... silencioso... pero extrañamente sereno..."
    pov "Mis dedos se aferran un poco más a la taza caliente, levanto la mirada casi sin pensarlo..."
    pov "(Mi corazón... va demasiado rápido...)"
    pov "Al terminar nuestro té, el silencio vuelve... pero esta vez no pesa."

    scene solas_b
    with dissolve
    povH "...gracias."
    povH "A ambos... por quedarse conmigo."

    voice "audio/voz_pv/cocina_pv_f.ogg"
    PV "No tienes porque agradecerlo"
    SM ".{w=0.5}.{w=0.5}.{w=1.0} {nw}"

    pov "Su voz era cálida... de verdad estoy muy agradecid[terminacion] de compartir un momento así con ellos..."
    pov "El reloj marcaba las 2:00am..."

    voice "audio/voz_pv/cocina_pv_g.ogg"
    PV "Deberías intentar descansar después de esto."
    voice "audio/voz_pv/cocina_pv_h.ogg"
    PV "No quiero que el cansancio te afecte mañana."

    povH "(Tiene razón... ya es muy tarde)"

    scene solas_c
    with dissolve
    voice "audio/voz_sm/cocina_sm_e.ogg"
    SM "Aunque... si te quedas un poco más... no creo que nadie se queje."
    voice "audio/voz_sm/cocina_sm_f.ogg"
    SM "No hay prisa." ############# hasta aca las voces!!

    pov "Sus palabras quedan flotando en el aire... considerando quedarme más tiempo."

    povH "S-solo... un rato más."

    PV "Claro... si eso es lo que quieres me parece bien"

    SM "Heh... lo imaginaba."

    pov "Nos quedamos ahí... en silencio, pero no es un silencio vacío."
    pov "El sonido suave de la noche se cuela por la ventana..."
    pov "(Esto... se siente bien...)"
    pov "El tiempo pasa sin que lo note."
    pov "Quizá minutos... quizá más... hasta que finalmente..."

    scene solas_g
    with dissolve
    PV "Creo que... ya es hora."

    pov "Su voz es suave, como si no quisiera romper el momento."
    PV "Descansen bien.... ambos"

    scene solas_h
    with dissolve
    SM "Sí... antes de que alguien termine durmiéndose aquí mismo."

    pov "Asiento levemente..."

    pov "Primero se va Pure Vanilla... su paso es silencioso, pero su calidez permanece."
    pov "Luego Shadow Milk... se detiene un segundo antes de salir... como si fuera a decir algo..."
    pov "Pero al final... solo se va."
    pov "Y entonces..."
    scene cocina_noche
    with dissolve
    stop music fadeout 1.0

    pov "Me quedo sol[terminacion] en la cocina otra vez."
    pov "(No... ya no estoy sol[terminacion]...)"
    pov "Apago la luz... y camino de regreso a mi habitación."

    scene dormitorio_noche_sinojo
    with dissolve

    pov "El cansancio finalmente me alcanza... pero esta vez mi mente... está en calma."
    pov "(Mañana será otro día)"

    scene fondonegro
    with dissolve
    stop music fadeout 0.5
    $ persistent.finales.append("poli_3")
    jump creditos