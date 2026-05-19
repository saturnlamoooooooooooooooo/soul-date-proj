

label pasillo:
    play music "audio/fondo.ogg" volume 0.2 fadein 1.0 loop
    scene pasillo_noche
    with dissolve
    show pv_8 
    with dissolve
    pov "Al dejar atrás el balcón, el aire se vuelve más denso, este pasillo es estrecho y profundo, envuelto en un silencio que parece devorar cualquier sonido."

    PV "Quisiera... agradecerte por escucharme." 
    PV "Hacía una eternidad que no hablaba con tanta honestidad con alguien y... resultó ser más sencillo de lo que imaginaba."

    pov "(Su voz suena distinta ahora... más aterciopelada, como si hubiera soltado una carga que llevaba años sosteniendo.)"
    povH "No tienes nada que agradecer, Pure Vanilla." 
    povH "Estoy aquí porque disfruto de tu compañía, no por compromiso."

    PV "Creo que... eso es precisamente lo que le da tanto valor para mí."

    pov "(Lo observo de reojo... es bastante tarde, y él no parece el tipo de persona que sacrifica sus horas de descanso sin un motivo de peso.)"
    povH "¿Acaso no tienes pensado ir a dormir?"
    hide pv_8
    show pv_17 
    with dissolve
    PV "Lo intenté, de verdad... pero el sueño me rehúye." 
    PV "Cada vez que cerraba los ojos, mi mente regresaba a los eventos del día..."
    extend " y a ti.{w=1.0} {nw}"
    PV ".{w=0.1}.{w=0.1}.{w=0.2} {nw}" #########################################################################################################################################################################################################################################################################################################################

    hide pv_17 
    show pv_16 
    with dissolve
    PV "Q-quiero decir... a tu situación en el bosque." 
    PV "No deja de darme vueltas en la cabeza... m-me preocupa."

    pov "(Siento un latido acelerado en mi corazón, no estoy segur[terminacion] de si fue un desliz honesto o si solo intentó corregir la frase.)"
    povH "Entonces parece que no soy la mejor ayuda para que logres conciliar el sueño."

    PV "Todo lo contrario." 
    hide pv_16 
    show pv_17
    with dissolve
    PV "Hablar contigo me da una paz que no encuentro en el silencio, es solo que... aún no deseo que esta noche termine." 
    PV "¿Te apetecería hacer algo más?"

    povH "¿A estas horas de la madrugada?"

    PV "Podríamos refugiarnos en la biblioteca." 
    PV "Es el lugar más pacífico del castillo a estas horas y... me encantaría pasar un poco más de tiempo a tu lado, si no te resulta molesto."

    menu:
        "Aceptar":
            if ruta_pv < 3:
                $ ruta_pv += 1
            povH "Para nada, me encantaría acompañarte."
            hide pv_17
            show pv_18 
            with dissolve
            PV "¡Genial! vamos entonces."

        "Rechazar":
            povH "Lo siento, pero creo que es mejor que me retire a descansar."
            hide pv_17
            show pv_19 
            with dissolve
            PV "Oh... claro, lo entiendo perfectamente."
            PV "Descansa bien [povname]."

            povH "Tú también... descansa Pure Vanilla."
            pov "Nos despedimos con una sonrisa, pero siento que hay una sombra de decepción en su mirada, como si realmente hubiera querido que aceptara su invitación."
            scene dormitorio_noche
            with dissolve
            pov "Regresé a mi habitación con una mezcla de sentimientos, por un lado, me sentí aliviada de poder descansar." 
            pov "Pero por otro, no pude evitar sentir que había perdido una oportunidad de acercarme un poco más a él."
            pov "También me preoucpa lo que hablamos..."
            jump rechazar_biblioteca

    hide pv_18 
    hide pv_19 
    scene biblioteca
    with dissolve

    pov "La biblioteca de noche tiene un aura mística." 
    pov "Las pocas luces del cristal crean islas de claridad entre las sombras de los estantes." 
    pov "Haciendo que el espacio se sienta reducido, casi privado... muy íntimo."

    PV "Suelo buscar refugio aquí cuando las preocupaciones no me dejan descansar." 
    pov "Es de los pocos sitios donde el ruido de mi mente finalmente se apaga."

    povH "Es comprensible, el aroma al papel viejo y el silencio ayudan a poner las ideas en orden."

    PV "Siéntete libre de elegir cualquier lectura." 
    PV "No quiero que te sientas obligad[terminacion] a solo observar."

    scene biblioteca_a
    with dissolve

    pov "Antes de que pueda elegir algo, lo veo acercarse a un estante." 
    pov "Toma varios libros con cierta prisa, pero noto que sus dedos tiemblan ligeramente, como si su mente siguiera atrapada en otro lugar."
    play sound "audio/libros.ogg" volume 0.5
    povH "Oye, {w=0.8}ve con cuidado—{nw}"


    scene biblioteca_b at temblor
    PV "¡Ah—!{w=1.0} {nw}"


    scene caida_a
    with dissolve
    PV "Lo lamento tanto... no sé qué me ha pasado." 
    stop sound    
    PV "Normalmente mis movimientos son más precisos, no suelo ser tan... {w=0.5}tan... torpe."

    pov "(Está claro que no está bien... intenta mantener su fachada de soberano sereno, pero hay algo que lo está perturbando mucho más de lo que admite.)"
    
    jump escena_biblioteca


label continuar_pv:
    
    scene biblioteca
    with dissolve
    pov "(Es mejor no darle más vueltas a su comportamiento por ahora.)" 
    pov "(Si sigo intentando descifrarlo, terminaré perdiéndome en mis propios pensamientos.)"
    pov "Al azar, rescato un libro de una mesa cercana y me acomodo, fingiendo interés en sus páginas para disipar la tensión del momento previo."
    pov "Mis ojos recorren las líneas con monotonía, pero las palabras se deslizan por mi mente sin echar raíces... solo veo tinta sobre papel, nada más."

    pov "(Concéntrate... es solo un párrafo... ¿Por qué mi mente insiste en volver a lo que pasó hace un momento?)"
    pov "(¿Eh?...)"
    
    scene hombro_b
    with dissolve

    pov "Pure Vanilla se sienta a mi lado." 
    pov "Sus movimientos son lentos, casi calculados para parecer casuales, pero el rubor en su rostro y la rigidez de su espalda lo delatan." 
    pov "Guarda silencio, pero su cercanía es tan tangible que puedo sentir el calor que emana de él." 
    pov "Es una presencia constante, difícil de ignorar." 
    pov "El ambiente en la biblioteca cambia, el roce de las páginas y el suave silbido del viento contra los vitrales crean una atmósfera de refugio compartido."
    pov "Hago un esfuerzo sobregalletil por fijar la vista en el libro... pero es una batalla perdida." 
    pov "Mi atención salta traicioneramente hacia él a cada segundo."
    
    scene hombro_d
    with dissolve
    pov "(Una página más... solo lee una más y deja de distraerte... no debería ser tan complicado ignorar su aroma a vainilla.)"
    pov "Siento su mirada intermitente sobre mí." 
    pov "Es una mirada... como si tuviera las palabras en la punta de la lengua pero temiera romper el frágil hechizo de este momento."

    scene hombro_a
    with dissolve
    PV "E-es una lectura interesante… ¿no crees?"
    PV "Digo... si me permites la observación, pareces… estar profundamente cautivad[terminacion] por ese ejemplar."

    scene hombro_b
    with dissolve
    pov "Su voz es apenas un susurro." 
    pov "Cuando levanto la mirada, lo descubro esquivando mi contacto visual, ocultando sus nervios tras una sonrisa pequeña que no llega a ser del todo firme."
    
    scene hombro_d
    with dissolve
    scene hombro_c
    with dissolve
    PV "Realmente me hace feliz… poder compartir este momento así, contigo."
    PV "No es una costumbre que me permita a menudo, pero… a tu lado, el mundo se siente… en paz."

    scene hombro_d
    with dissolve
    pov "Sus palabras dejan una estela de calidez en el aire." 
    pov "El peso de la noche y el silencio envolvente comienzan a surtir efecto en mis sentidos."
    pov "Trato de retomar la lectura, pero el tiempo parece estirarse, volviéndose denso y somnoliento."
    pov "El silencio ya no es un vacío, es una manta suave que me invita a cerrar los ojos."
    pov "(Estoy... realmente cansad[terminacion]…)"
    pov "(Pero este calor... no quiero alejarme de él ahora.)"
    pov "Es una sensación reconfortante, como si este fuera el lugar exacto donde debería estar."
    pov "Sin darme cuenta, mi resistencia cede." 
    pov "Mis párpados caen pesadamente y mi cabeza busca, instintivamente, un punto de apoyo."
    
    scene fondonegro
    with dissolve
    pov "Finalmente, el cansancio me gana y termino apoyándome contra algo cálido… firme… y maravillosamente cómodo."

    PV ".{w=0.5}.{w=0.5}.{w=1.0}{cps=8} ¿Cómod[terminacion]?{/cps}"

    pov "Siento cómo Pure Vanilla se queda petrificado." 
    pov "Es como si hubiera dejado de respirar para no perturbar el momento, como si cualquier movimiento pudiera romper el cristal de esta cercanía."
    pov "Pero pronto, su respiración vuelve, volviéndose lenta, rítmica y extremadamente protectora... cuidando cada exhalación."

    if comodin_pv:
        PV "{size=35}Debería apartarme... pero... esto se siente tan bien que no tengo fuerzas para moverme, [povname]~.{/size}"
        PV "{size=35}Duerme tranquila, {cps=8}cariño mío~{/cps}{/size}"
        
    pov "El sueño me reclama por completo." 
    pov "Me quedo dormid[terminacion] en el hombro de Pure Vanilla, conservando apenas la vaga y dulce sensación de ser sostenid[terminacion] con una ternura infinita."
    pov "(Todo es borroso... pero por alguna razón, se siente como el lugar más seguro del mundo.)"
    pov "Pude sentir brevemente su mano acariciando mi cabello, como si quisiera asegurarse de que estoy bien, de que no me falta nada."
    pov "Fue gentil conmigo... pero después sentí cómo me elevava del suelo."
    pov "Me estaba cargando... que sensación tan... agradable"


    if comodin_pv:
        jump sueño

    jump despertar_pv

label sueño:
    $ picante_pv = True
    pov "Siento la suavidad de las sábanas bajo mis dedos, pero de pronto, el colchón cede." 
    pov "No es el peso de una manta... es algo firme, cálido y peligrosamente real."
    stop music
    pov "Eh....?"
    pov "Siento un toque cálido pasando por mi brazo, recorriéndome como si de una delicada flor se tratara." 
    pov "Es una caricia tan lenta que me eriza la piel por completo."

    voice "audio/voz_pv/pv_picante_a.ogg"
    PV "{size=35}Lo siento... pero es que te ves tan...{/size}"

    scene pv_picante_a
    with dissolve
    pov "Abro los ojos apenas un milímetro, luchando contra el sueño que me encadena." 
    pov "Entre las sombras de la habitación, lo veo." 
    pov "Pure Vanilla está sobre mí, acorralándome con sus manos apoyadas a ambos lados de mi cabeza."
    scene pv_picante_c
    with dissolve
    voice "audio/voz_pv/pv_picante_b.ogg"
    PV "{size=35}Eres muy suave... déjame sentirte un poco... más{/size}"

    scene pv_picante_b
    with dissolve
    pov "Su mirada es distinta... me observa de una forma extraña, cargada de una intensidad que me corta la respiración." 
    scene pv_picante_c
    with dissolve
    voice "audio/voz_pv/pv_picante_c.ogg"
    PV "{size=35}Mírame... solo a mi porfavor... escogeme....{/size}"

    scene pv_picante_b
    with dissolve
    pause 1.0

    scene pv_picante_e
    with dissolve
    voice "audio/voz_pv/pv_picante_d.ogg" 
    PV "{size=35}Haces que mi cuerpo... queme{/size}"

    voice "audio/voz_pv/pv_picante_e.ogg" 
    PV "{size=35}¿Comprendes cariño?... te necesito.... a ti{/size}"

    scene pv_picante_d
    with dissolve
    pov "No respondo nada." 
    pov "Mi mente no logra distinguir si esto es una fantasía o la realidad, pero no me importa en lo absoluto... estoy exactamente donde quiero estar."
    pov "Elevo mis brazos con una pesadez dulce hasta acomodarlos en su cuello." 
    pov "Siento el ligero temblor de sorpresa en su cuerpo, una descarga que lo recorre por completo, pero no intenta alejarse."
    if femenino:
        scene pv_picante_m_a
        with dissolve
        pause 1.0
    if masculino:
        scene pv_picante_h_b
        with dissolve
        pause 1.0
    voice "audio/voz_pv/pv_picante_f.ogg"
    PV "{size=35}[povname]... ¿me lo permites?...{/size}"


    if femenino:
        scene pv_picante_m_b
        with dissolve
    if masculino:
        scene pv_picante_h_a
        with dissolve
    pov "Ni siquiera termina su pregunta cuando lo siento inclinarse más." 
    pov "Su peso se vuelve una realidad absoluta, acomodándose prácticamente entre mis piernas sin dejar de mirarme ni un solo segundo."
    pov "Oh por... puedo sentirlo completamente... pero..."

    scene fondonegro
    with dissolve

    voice "audio/voz_pv/pv_picante_g.ogg" 
    PV "{size=35}No... no debería... perdóname{/size}"
    $ persistent.finales.append("pv_2")

    pov "A través de mis parpadeos pesados y somnolientos, noto cómo la duda lo tortura por un instante." 
    pov "Su rostro es una batalla abierta entre su deber y lo que siente ahora mismo."
    
    scene dormitorio_noche 
    with fade

    play music "audio/fondo_suave.ogg" volume 0.2 fadein 1.0 loop

    pov "Solo parpadeo un segundo... un solo instante en el que cierro los ojos... y se había ido de mi vista de repente." 
    pov "El calor se esfuma y el aroma a vainilla se disuelve, dejándome a solas con el eco de sus palabras."
    pov "Me despierto de golpe, con la respiración entrecortada y la piel todavía encendida."
    
    pov "(¿Eso fue un sueño? ¿soñé con algo así? Dios... qué me pasa...)"
    pov "Se sintió demasiado real... todavía puedo oír su voz... ¿realmente mi mente es capaz de inventar algo así?"
    pov "Debó volver a dormir..." 

    scene fondonegro
    with dissolve
    pov "Aunque aún siento escalofríos en mi brazo... y no me siento sol[terminacion] aún."    
    jump despertar_pv
