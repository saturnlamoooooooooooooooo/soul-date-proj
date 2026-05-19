

label arandanos:
    hide pv_8 
    scene campo_arandanos
    with dissolve

    pov "Caminábamos por los alrededores del castillo, buscando esos pequeños arbustos cargados de arándanos maduros."

    if ruta_pv == 4:

        pov "Pure Vanilla caminaba un poco más cerca de mí de lo habitual." 
        pov "A veces nuestras manos casi se rozaban al apartar las hojas... y en esos instantes, el mundo entero parecía quedarse en un silencio expectante."
        if femenino:
            scene arandanos_mujer
            with dissolve
        if masculino:
            scene arandanos_hombre
            with dissolve
        PV "Mira estos... tienen el color exacto." 
        PV"Si el azul que tiene es tan intenso que parece brillar, significa que están en su punto más dulce."

        pov "Su voz, siempre tan tranquila y profunda, hizo que prestara atención a cada detalle..." 
        pov "No solo a los frutos, sino a la forma en que él los trataba con tanta delicadeza, como si cada baya fuera un tesoro."

        povH "Hm... entonces estos de aquí también sirven, ¿no?" 
        povH "Tienen ese mismo brillo."

        PV "Sí, esos están perfectos." 
        PV "Tienes un instinto maravilloso para encontrar la dulzura escondida en este jardín... y fuera de él."

        pov "Me incliné un poco más para alcanzar la rama, sintiendo su presencia justo a mi lado." 
        pov "El aire parecía volverse más cálido, más denso, y de alguna forma... no quería apartarme."
        pov "Poco a poco, el tiempo empezó a sentirse más ligero." 
        pov "Las preocupaciones no desaparecieron, pero junto a él, parecían desvanecerse lo suficiente como para poder respirar en paz."
        pov "Sentía que algo entre nosotros estaba cambiando, volviéndose más profundo que una simple gratitud."

        scene campo_arandanos
        with dissolve
        pov "Recoger arándanos con Pure Vanilla se sintió como un pequeño escape de mis problemas..."
        pov "Nos habíamos distraído tanto, que juntos llenamos una canasta entera de arándanos sin siquiera darnos cuenta del paso del tiempo."
        pov "Satisfechos regresamos al castillo, con las manos manchadas de azul y el corazón un poco más ligero."

    else:
        pov "Caminábamos uno al lado del otro, disfrutando de la brisa fresca." 
        pov "El silencio entre nosotros no era pesado, sino el tipo de silencio que solo compartes con alguien en quien confías plenamente."
        if femenino:
            scene arandanos_mujer
            with dissolve
        if masculino:
            scene arandanos_hombre
            with dissolve
        PV "Mira estos arándanos... tienen el color exacto." 
        PV "Si el azul es tan intenso, significa que están listos para ser recolectados."

        pov "Se agachó con naturalidad, mostrándome cómo elegir los mejores sin dañar la planta." 
        pov "Su paciencia era infinita, incluso para algo tan simple como esto."

        povH "Hm... entonces estos también sirven, ¿no? Parecen tener el mismo tono que los tuyos."

        PV "Sí, están perfectos." 
        PV "Veo que aprendes rápido, me alegra mucho compartir esta tarde contigo."

        pov "Me concentré en la tarea, sintiendo cómo el estrés de los últimos días se disolvía." 
        pov "No hacían falta grandes palabras ni gestos dramáticos."
        pov "Estar allí, simplemente siendo dos amigos recolectando bayas bajo el sol, era exactamente el refugio que necesitaba." 
        pov "La paz que Pure Vanilla emanaba era contagiosa..."
        scene campo_arandanos
        with dissolve
        pov "Recoger arándanos con Pure Vanilla se sintió como un pequeño escape de mis problemas..."
        pov "Gracias a esta actividad me distraje un poco más y logré llenar una canasta entera sin siquiera darme cuenta del paso del tiempo."
        pov "Satisfech[terminacion] seguí a Pure Vanilla de regreso al castillo, con las manos manchadas de azul."
        
        jump cocinar

    scene sala_castillo_tarde
    with dissolve
    show pv_8 
    with dissolve
    pov "Después de regresar con las canastas llenas, una pequeña idea comenzó a formarse en mi mente... algo sencillo, pero especial."
    pov "(Tal vez... podría hacer algo con esto... pero no quiero hacerlo sol[terminacion].)"
    
    pov "Miré a Pure Vanilla con una leve sonrisa, dudando un momento antes de hablar."

    povH "Oye... ¿sabes dónde está la cocina del castillo?"

    PV "Claro... está al final de este pasillo, a la derecha." 

    PV "Es un lugar bastante acogedor."
    hide pv_8         
    show pv_7 
    with dissolve

    PV "Si te parece bien... {w=0.5}me encantaría acompañarte y que cocináramos juntos."

    pov "Su propuesta fue suave, casi natural... pero suficiente para hacer que mi expresión cambiara ligeramente y asintiera con entusiasmo."

    povH "Me gustaría mucho eso..."
    
    pov "Y así, comenzamos a caminar juntos por el pasillo, uno al lado del otro, en un silencio que se sentía reconfortante."
    hide pv_7
    scene cocina_a
    with dissolve
    show pv_8  ###########################################################################################################
    with dissolve

    pov "La cocina era amplia y cálida... iluminada por una luz suave que hacía que todo se sintiera hogareño y seguro."
    pov "Dejé los arándanos sobre la mesa, observando el lugar por un momento antes de volver la mirada hacia él."

    hide pv_8 
    show pv_1
    with dissolve    
    PV "Tengo una receta guardada que podría servirnos para esta ocasión..."

    pov "Lo vi acercarse a uno de los estantes, sacando una hoja de papel cuidadosamente doblada y algo desgastada por el tiempo."

    PV "Es algo simple, un viejo secreto mío... pero creo que quedará maravilloso con los arándanos que tú elegiste."

    pov "Me acerqué un poco más para leerla, quedando tan cerca de él que podía sentir el aroma a vainilla y azúcar que siempre lo rodea."

    povH "Se ve delicioso... hagámoslo entonces."


    pov "Comenzamos a seguir los pasos juntos, midiendo la harina y mezclando la masa con cuidado."
    hide pv_1 
    show pv_9
    with dissolve

    pov "A veces nuestras manos se rozaban al pasarnos los utensilios... pequeños contactos eléctricos que hacían que el ambiente en la cocina se sintiera distinto, más íntimo."

    PV "Lo estás haciendo muy bien... tienes una mano muy delicada para la repostería."

    pov "Le dediqué una pequeña sonrisa, sintiendo una calidez en las mejillas difícil de ignorar."

    povH "Creo que es mucho más fácil... cuando alguien te ayuda así."

    pov "El tiempo pasó volando entre risas suaves y momentos de silencio que no necesitaban ser llenados con palabras."
    pov "Era una paz tranquila, como si estuviéramos en nuestra propia burbuja."

    hide pv_9 
    scene horno_a
    with dissolve
    pov "Con cuidado colocamos el pastel en el horno, juntando nuestras manos por un momento para asegurarnos de que estuviera bien cerrado."
    PV "Listo... ahora solo queda esperar a que se hornee."

    play sound "audio/fuego.ogg" volume 0.5 
    scene horno_b 
    with dissolve
    pov "Cuando finalmente metimos el pastel en el horno, nos quedamos allí cerca, esperando juntos mientras el calor hacía su trabajo."
    stop sound
    pov "Y, de alguna forma... ese simple acto de esperar se sentía más especial de lo que jamás hubiera imaginado."
    pov "El aroma dulce y frutal comenzó a inundar cada rincón de la cocina... envolviéndonos en una calidez casi mágica."

    scene horno_a
    with dissolve
    pov "Cuando finalmente estuvo listo, lo sacamos con cuidado, para comenzar a decorarlo juntos."
    pov "Usamos crema batida y algunas rosas de azúcar para darle un toque especial..." 
    pov "Y cada vez que nuestras manos se rozaban al pasar los ingredientes, sentía que mi corazón se aceleraba un poco más."

    scene pastel
    with dissolve
    pov "El pastel se veía increíble... las rosas azucaradas combinaban perfectamente con el azul suave de los arándanos."
    pov "Corté un pequeño trozo con cuidado, sosteniendo el plato con un leve nerviosismo que me hacía temblar un poco las manos."

    scene cocina_a
    with dissolve
    show pv_16
    with dissolve
    povH "Aquí... tú eres el experto, prueba primero."

    PV "Gracias... se ve increíble."

    pov "Lo observé con atención mientras probaba el pastel, conteniendo el aliento a la espera de su reacción."

    hide pv_16
    show pv_18 
    with dissolve
    PV "Está... ¡delicioso!" 
    PV "De verdad [povname], hacemos un equipo maravilloso."

    pov "No pude evitar sonreír de oreja a oreja, sintiendo cómo esa simple frase hacía que todo el esfuerzo valiera la pena."
    pov "Compartimos el pastel mientras la luz de la luna empezaba a asomarse por la ventana."
    pov "El ambiente era sereno... pero había algo vibrando en el aire, algo que hacía que mi pulso se acelerara cada vez que él me miraba."

    pov "(Creo que... realmente estoy enamorad[terminacion] de él... ¿cómo no estarlo después de hoy?)"
    pov "(O solo estoy imaginando cosas...)"
    pov "(¿Estoy enamorad[terminacion] de Pure Vanilla?)"

menu:
    "Imagino cosas...":
        jump no_confesion

    "Definitivamente sí":
        jump confesion_pv


label confesion_pv:
    pov "El cuenco y el aroma dulce de los arándanos que recogimos esta tarde es lo único que llena el aire."
    pov "Observo a Pure Vanilla concentrado en comer, con esa calma que siempre lo rodea, pero mi pecho se siente extrañamente apretado." 
    pov "Siento que, si no lo digo ahora, el momento se perderá en el vapor de la cocina."

    povH "Pure Vanilla... oye..."
    hide pv_18 
    show pv_10 
    with dissolve
    
    pov "Él se detiene un segundo, dejando que un poco de harina caiga de sus dedos como nieve fina." 
    pov "Me mira con curiosidad, con esa paciencia infinita que me desarma."

    povH "Estar contigo hoy, caminando entre los arbustos de arándanos... se sintió diferente a todo lo demás."
    povH "Me gusta pasar tiempo contigo, Pure Vanilla." 
    povH "Mucho más de lo que alguna vez me atreví a admitir." 
    povH "Estar a tu lado me hace sentir que, por fin, todo estará bien."
    pov "El silencio que sigue es denso, pero no es frío." 
    pov "Es como si el tiempo se hubiera quedado congelado entre nosotros dos."
    stop music fadeout 4.0
    povH "Lo que quiero decir es... {w=0.5}que creo que...{w=0.5} {cps=8}me estoy enamorando de ti.{/cps}"
    povH "Yo siento algo por ti, Pure Vanilla... algo que va más allá de la amistad." 
    povH "No puedo seguir fingiendo que no lo siento..."

    PV ".{w=0.5}.{w=0.5}.{w=1.0} {nw}" 
    hide pv_10 
    show pv_16 
    with dissolve
    play sound "audio/voz_pv/pv_confesion_a.ogg" volume 1.0
    PV "¿Que tú... sientes eso por mí?..."
    stop sound
    play sound "audio/voz_pv/pv_confesion_b.ogg" volume 1.0
    PV "¡Cielos! casi dejo caer.. la harina... me has tomado completamente por sorpresa."
    stop sound
    play music "audio/fondo_suave.ogg" volume 0.2 fadein 1.0 loop
    pov "Sus manos tiemblan apenas un poco mientras deja el cuenco sobre la mesa de madera." 
    pov "Veo cómo sus mejillas comienzan a teñirse de un amarillo brillante, contrastando con la blancura de la harina en su delantal."

    play sound "audio/voz_pv/pv_confesion_c.ogg" volume 1.0
    hide pv_16 
    show pv_7 
    with dissolve
    PV "Por favor, no me mires de esa forma, que vas a hacer que me sonroje más que el horno... aunque, si te soy sincero, mi corazón late mucho más rápido que el tuyo ahora mismo."
    stop sound

    play sound "audio/voz_pv/pv_confesion_d.ogg" volume 1.0
    PV "Me haces muy feliz... no tienes idea de cuánto tiempo he guardado este mismo sentimiento, esperando el instante adecuado para decírtelo."
    stop sound

    pov "Él da un paso hacia mí, acortando esa distancia entre ambos." 
    pov "El calor que emana de él es más reconfortante que cualquier fuego de chimenea."
    pov "Puedo sentir sus manos en mi cintura, empujandome suavemente contra el pastel que acabamos de hornear"
    povH "E-espera... el pastel... no quiero arruinarlo..."

    play sound "audio/voz_pv/pv_confesion_e.ogg" volume 1.0
    PV "Olvida el pastel por un momento.... nada de lo que prepare hoy será tan dulce como escucharte decir esas palabras"
    stop sound
    hide pv_7 
    if femenino:
        scene pv_love_f
        with dissolve
        pause 1.0
    if masculino:
        scene pv_love_m
        with dissolve
        pause 1.0
    pov "Pure Vanilla se abalanzó hacia mi, dejando caer su sombrero al suelo sin importancia alguna"
    pov "Me toma de las manos con una suavidad casi irreal, como si temiera que me fuera a desvanecer si presionaba demasiado fuerte."

    play sound "audio/voz_pv/pv_confesion_f.ogg" volume 1.0
    PV "Prometo cuidar de lo nuestro con la misma delicadeza con la que cuido de mi reino... o mejor dicho, con toda la ternura que tú te mereces."
    stop sound

    play sound "audio/voz_pv/pv_confesion_g.ogg" volume 1.0
    PV "Gracias por elegirme a mí cariño... no hay ningún lugar en el mundo donde prefiera estar que no sea a tu lado."
    stop sound

    pov "Mis ojos se humedecen por la intensidad de su confesión." 
    pov "No hay ruidos, no hay deberes, no hay sombras... solo su aliento cálido mezclándose con el mío."
    
    menu:
        "Besarlo":
            if ruta_pv < 5:
                $ ruta_pv += 1
            pov "Me inclino hacia él, dejando que el instinto guíe mis movimientos."

    if femenino:
        scene pv_love_f_a
        with dissolve
        pause 1.0
    if masculino:
        scene pv_love_m_a
        with dissolve
        pause 1.0
    pov "Cuando finalmente sus labios rozan los míos, el beso sabe a vainilla y a una promesa silenciosa que ambos estábamos desesperados por sellar."
    pov "Es un roce lento, profundo, que parece detener los latidos de mi corazón por un segundo antes de acelerarlos al doble."

    if comodin_pv:
        scene pv_love_c
        with dissolve
        pov "Cuando nos separamos, noté su rostro juguetón"
        pov "Sacándo su lengua atrevidamente para ponerme un poco nervios[terminacion] a propósito"
    else:
        scene cocina_a
        with dissolve
        show pv_24
        with dissolve
        pov "Cuando nos separamos, sus ojos brillan con una luz que nunca antes había visto." 
        pov "Me siento un poco ebobad[terminacion], pero soy la galleta más afortunada del mundo."
        PV "Eres mi luz, mi alegría, mi todo... y no puedo esperar para construir un futuro juntos."
        pov "No puedo evitar sonreír con lágrimas en los ojos, sintiendo que cada palabra que sale de su boca es un regalo que atesoraré por siempre."
        pov "En ese momento, supe que no había nada en el mundo que pudiera separarnos... ni siquiera el tiempo."
        pov "Después de un rato el reloj marcó las 10:00pm sin darnos cuenta de lo tarde que ya era."

    PV "Deberíamos ir a descansar... se ha hecho muy tarde, aunque... mi corazón no quisiera que este momento terminara nunca."
    povH "Tienes razón... pero mañana despertaremos y estaremos juntos otra vez."
    hide pv_24
    scene pasillo_noche
    with dissolve
    show pv_2 
    with dissolve
    pov "Caminamos por los pasillos en un silencio sagrado, como si hablar demasiado fuerte pudiera romper el hechizo de lo que acaba de suceder."

    PV "Buenas noches, [povname]... sueña con cosas bonitas."
    povH "Buenas noches, Pure Vanilla... ya lo estoy haciendo."

    hide pv_2 
    with dissolve
    pov "Me quedo mirando cómo se aleja hacia su habitación, sintiendo todavía el hormigueo de su mano contra la mía."
    
    scene dormitorio_noche_sinojo
    with dissolve
    pov "Al cerrar la puerta de mi dormitorio y dejarme caer en la cama, el techo parece más brillante." 
    pov "La cosecha, el aroma de los arándanos, el calor de la cocina... todo se resume en el eco de su voz llamándome 'cariño'."
    
    pov "(Hoy fue... el inicio de mi verdadera vida.)"
    pov "Cierro los ojos, envuelto en su aroma, sabiendo que mañana el sol saldrá para nosotros dos."
    pov "(Mañana será otro día...)"

    scene fondonegro
    with dissolve
    stop music fadeout 0.5
    $ persistent.finales.append("pv_1")

    jump creditos


label no_confesion:
    pov "Estoy imaginando cosas..." 
    pov "Seguramente él es así de amable con todos." 
    pov "No puedo arriesgar esta paz que tenemos por un impulso."
    pov "Pero no puedo negar que algo cambió hoy... una conexión que no puedo explicar, pero que me asusta y me fascina a la vez."
    pov "No quiero romper la magia de este momento con palabras que quizás él no quiera escuchar..."

    pov "Así que decidí guardar el secreto." 
    pov "Disfrutaría de la tranquilidad que compartimos y me conformaría con su amistad."
    pov "El pastel estuvo delicioso, y el cansancio empezaba a pesar en mis párpados."

    hide pv_18 
    show pv_7 
    with dissolve
    povH "Muchas gracias por todo lo de hoy... de verdad me divertí mucho a tu lado."
    PV "Gracias a ti por la compañía... me alegra mucho que hayamos podido compartir este tiempo juntos."
    pov "Nos despedimos con una sonrisa cálida pero contenida, cada uno siguiendo su camino por el pasillo silencioso."
    hide pv_7 
    scene pasillo_noche
    with dissolve
    pov "Debo aprender a atesorar estos momentos... aunque no sepa ponerles nombre."
    pov "No dejaré que mis sentimientos me traicionen... los guardaré en lo más profundo, como un tesoro que solo me pertenece a mí."
    scene dormitorio_noche_sinojo
    with dissolve
    pov "Al llegar a mi habitación, me tumbé en la cama sintiendo el peso de la jornada."
    pov "Todo lo que vivimos hoy seguía dando vueltas en mi cabeza, mientras mis ojos se cerraban por fin."
    pov "(Hoy fue... un día especial, supongo.)" 
    pov "(Un buen día.)"
    pov "Me quedé dormid[terminacion] con esa sensación cálida en el pecho, soñando con campos de arándanos y cielos de vainilla."
    pov "(Mañana será otro día...)"

    scene fondonegro
    with dissolve
    stop music fadeout 0.5

    jump creditos