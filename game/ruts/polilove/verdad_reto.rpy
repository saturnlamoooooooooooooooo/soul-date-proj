label verdad_reto:  ##amistoso, divertido
    stop music fadeout 0.5
    play music "audio/convivir.ogg" fadein 0.5 loop
    SM "Estamos demasiado despiertos... ¡Hagamos esto más divertido!"
    SM "¿Qué les parece un juego de verdad o reto?" 
    SM "Y el que se oponga simplemente esconde algún secreto sucio."
    hide pv_8_r
    show pv_17_r at right 
    with dissolve
    PV "Dadas las circunstancias... acepto el desafío." 
    PV "¿Qué dices tú, [povname]?"
    
    povH "Supongo que no tengo opción ¿verdad? acepto"

    SM "¡Bien! como YO propuse la idea yo empezaré a preguntar yyyy"
    SM "Veamos... hmmm..."
    SM "Dime Pure Vanilla... ¿verdad o reto?"

    PV "Hmm... eligiré verdad"

    SM "Empezamos tranquilos... bien tengo una pregunta para ti"

    if comodin_pv:
        SM "Es verdad que anoche... en la habitación de [povname]... estuviste a punto...{w=0.5} de cog-{nw}"
        hide pv_17_r
        hide sm_9_l
        scene dormitorio_pv_b at temblor
        show sm_10_l at left
        show pv_16_r at right
        PV "E-Eh¡?.. RETO...{w=0.5} e-escojo reto..."
        SM "HA!... te lo dejaré pasar por esta vez..."
        jump retos

    else:
        hide sm_9_l
        show sm_8_l at left 
        with dissolve
        SM "¿Alguna vez se te ha escapado alguna groseria? me refiero a una fuerte por su puesto"
        hide pv_17_r
        show pv_4_r at right 
        with dissolve
        pov "Pure Vanilla desvió ligeramente la mirada, creo que esta tratando de recordarlo."

        PV "Si soy honesto..."
        PV "Mis ‘groserías’ probablemente no sean lo que esperas."

        hide sm_8_l
        show sm_13_l at left 
        with dissolve
        SM "Oh, esto tengo que oírlo."

        PV "En momentos de frustración... he llegado a decir cosas como...{cps=8}{size=35}‘maldición’.{/size}{/cps}"

        hide sm_13_l
        show sm_2_l at left 
        with dissolve
        SM ".{w=0.5}.{w=0.5}.{w=1.0} {nw}"
        SM "¿Eso es todo?"

        hide pv_4_r
        show pv_21_r at right 
        with dissolve
        PV "Para mí, lo es."
        PV "No me parece apropiado expresarme de esa manera."

        SM "Heh..."
        SM "Eres peor de lo que imaginaba."

        PV "Prefiero llamarlo... moderación."

        povH "Eso fue... sorprendentemente inocente."

        SM "Voy a hacer que digas algo peor algún día."

        PV "Hehe... lo dudo mucho Shadow Milk pero me gustaría verte intentarlo"

        SM "¿Eso es un reto para mi?"
        SM "Ni siquiera me preguntaste verdad o reto"
        hide sm_2_l
        show sm_4_l at left 
        with dissolve
        SM "Eso cuenta como una falta, y eso quiere decir que te toca reto"
        hide pv_21_r
        show pv_15_r at right 
        with dissolve
        PV "¿Eh?... {w=0.5}eso n-{nw}"
        SM "¡SHH! reglas del juego Pure Vanilla"
        hide pv_15_r
        show pv_17_r at right 
        with dissolve
        PV "Hmm... esta bien... acepto"
        SM "Heh~"

label retos:
    hide sm_4_l
    hide pv_17_r
    hide pv_16_r
    hide sm_10_l
    scene reto_a
    with dissolve
    SM "Te reto a..."
    pov "Shadow Milk se inclinó hacia él lentamente, luego llevó una mano a su boca y le susurró algo al oído."

    scene reto_b
    with dissolve
    PV "Hmmp—!..."
    PV "E-eso es..."

    scene reto_c at temblor
    SM "¿Vas a echarte atrás?"

    scene reto_d
    with dissolve
    PV "N-no..."
    PV "Yo acepté el reto... solo... dame un momento."

    scene reto_c
    with dissolve
    SM "Heh... no tardes demasiado."

    scene dormitorio_pv_b
    with dissolve
    show sm_18
    with dissolve
    pov "Pure Vanilla salió de la habitación con algo de prisa pero incómodo..."
    pov "El silencio que dejó detrás se sintió... curioso."

    povH "¿Qué le dijiste?"

    SM "Ya lo sabrás"
    SM "Confía en mí, valdrá la pena."

    pov "Pasaron unos minutos.. más de los que esperaba.."

    povH "Está tardando..."

    hide sm_18
    show sm_19
    with dissolve
    SM "Paciencia..."

    pov "Finalmente, la puerta se abrió."
    hide sm_19
    scene ropa_pv_a
    with dissolve
    pov "Pure Vanilla regresó, pero no como antes."
    pov "Las telas claras habían desaparecido, reemplazadas por túnicas oscuras que caían pesadamente sobre su figura."
    pov "El conjunto le daba un aire más apagado... más distante."
    pov "El contraste era imposible de ignorar, ya no parecía el mismo de hace unos minutos."

    scene ropa_pv_b
    with dissolve
    PV ".{w=0.5}.{w=0.5}.{w=1.0} {nw}"

    pov "Mantenía sus ojos cerrados, visiblemente avergonzado."

    SM ".{w=0.5}.{w=0.5}.{w=1.0} {nw}"
    SM "Heh..."
    SM "Te queda mejor de lo que recordaba."

    scene ropa_pv_c
    with dissolve
    PV "No es algo que me guste usar..."
    PV "Pero... cumplí el reto."

    scene ropa_pv_d
    with dissolve
    SM "Y vaya que lo hiciste."

    pov "No supe muy bien qué decir, había algo en esa versión de él.. que se sentía distinta..."

    scene dormitorio_pv_b
    with dissolve
    show sm_18_l at left
    with dissolve
    show pv_26_r at right 
    with dissolve
    PV "Ahora es mi turno."

    hide sm_18_l
    show sm_15_l at left
    with dissolve
    SM "¿Hm?"

    PV "Shadow Milk... ¿verdad o reto?"

    SM "Heh... ¿de verdad preguntas?"
    hide sm_15_l
    show sm_3_l at left
    with dissolve
    SM "Reto."

    hide pv_26_r
    show pv_28_r at right 
    with dissolve
    PV ".{w=0.5}.{w=0.5}.{w=1.0} {nw}"
    PV "Entonces..."
    PV "Te reto a usar tu atuendo también."

    SM ".{w=0.5}.{w=0.5}.{w=1.0} {nw}"
    hide sm_3_l
    show sm_17_l at left 
    with dissolve
    SM "¿Perdón?"

    PV "Escogiste reto... son las reglas ¿no?... ¿vas a hecharte atrás?"

    SM "Tch... por su puesto que no me voy a hechar hacia atrás.. pero eres muy rencoroso"

    PV "Solo estoy siguiendo las reglas."

    SM "No me gusta ese atuendo."

    hide pv_28_r
    show pv_27_r at right 
    with dissolve
    PV "A mí tampoco me gusta este."
    hide sm_17_l
    hide pv_27_r
    scene ropa_sm_a
    with dissolve
    pause 1.0
    scene ropa_sm_b
    with dissolve
    pause 1.5
    pov "Con un simple chasquido de dedos, la apariencia de Shadow Milk cambió al instante."
    pov "Las telas habituales desaparecieron, reemplazadas por un atuendo más estructurado y tonos claros."
    pov "Detalles más definidos, más formales... casi ceremoniales."

    scene dormitorio_pv_b
    with dissolve
    show sm_26_l at left 
    with dissolve
    show pv_28_r at right 
    with dissolve
    SM ".{w=0.5}.{w=0.5}.{w=1.0} {nw}"

    SM "Ya está, espero que esto solo se quede entre nosotros tres."
    SM "Para asegurarme que ninguno hable... tal vez debería cocerles la boca"
    SM "Estoy considerandolo de hecho hehe."

    hide pv_28_r
    show pv_26_r at right 
    with dissolve
    PV "¿Eso es un poco excesivo no crees?... nadie contará nada"

    povH "U-ustedes dos... se ven completamente distintos..."

    hide sm_26_l 
    show sm_27_l at left 
    with dissolve
    hide pv_26_r
    show pv_28_r at right 
    with dissolve
    pov "Ambos se observaron por un breve momento..."

    povH "...¿Sucede algo?"

    SM "Hmm... hay algo que no encaja."
    hide sm_27_l
    show sm_29_l at left 
    with dissolve
    SM "Míranos, y luego mírate a ti [povname]."

    povH "¿Eh?..."

    hide pv_28_r
    show pv_25_r at right 
    with dissolve
    PV "No tiene nada de malo tu atuendo, es solo que... si nosotros hemos dejado de lado nuestras vestiduras habituales, no sería justo que tú te quedaras igual."

    SM "Exacto." 
    SM "Además, si vamos a estar así de... 'diferentes', lo ideal es que estemos coordinados." 

    povH "¿Qué están planeando ustedes dos?"

    hide sm_29_l
    show sm_26_l at left 
    with dissolve
    SM "Oh ¿qué no es obvio dulzura?" 
    SM "Solo un pequeño... cambio de look."

    hide pv_25_r
    show pv_29_r at right 
    with dissolve
    PV "Queremos que te sientas parte de esto." 
    if femenino:
        PV "Que no seas solo una espectadora."
    if masculino:
        PV "Que no seas solo un espectador."

    PV "Confía en nosotros... te verás genial."
    hide sm_26_l
    show sm_29_l at left 
    with dissolve

    SM "De eso no hay duda... tengo el traje ideal"

    pov "De repente, una sensación de calidez envolvió todo mi cuerpo." 
    hide pv_29_r
    hide sm_29_l
    if femenino:
        scene ropa_f
        with dissolve
        pause 1.0
    if masculino:
        scene ropa_m 
        with dissolve
        pause 1.0
    pov "Vi destellos dorados y sombras azuladas mezclarse a mi alrededor."
    pov "Cuando la luz se disipó, bajé la mirada hacia mi ropa..."
    pov "Mi ropa habitual había desaparecido." 
    pov "En su lugar, llevaba un atuendo que parecía una mezcla perfecta de ambos."
    pov "Telas finas y elegantes, con detalles dorados que recordaban a Pure Vanilla."
    pov "Pero con toques de azul profundo que representaban a Shadow Milk."

    povH "Es... increíble." 
    povH "Se siente tan ligero..."


    scene dormitorio_pv_b
    with dissolve
    show sm_27_l at left 
    with dissolve
    show pv_29_r at right 
    with dissolve
    PV "Te queda... perfecto!" 

    pov "Pure Vanilla se acercó, ajustando suavemente una de las telas sobre mi hombro." 
    pov "Shadow Milk caminó alrededor de mí, observando el resultado con una satisfacción evidente, hasta quedar a mi otro lado."

    SM "Ahora sí pareces alguien decente."
    SM "Mucho mejor que hace unos minutos, definitivamente."

    hide pv_29_r
    show pv_30_r at right 
    with dissolve
    PV "Shadow Milk..."

    SM "¿Qué?"
    SM "Es un cumplido, a mi manera."

    pov "No pude evitar soltar una pequeña risa."

    povH "Supongo que lo tomaré como tal."

    hide pv_30_r
    show pv_25_r at right 
    with dissolve
    PV "En verdad te queda muy bien."
    PV "Los detalles... encajan perfectamente contigo."

    pov "Bajé la mirada una vez más, observando el conjunto."

    povH "Se siente raro... pero en el buen sentido."

    hide sm_27_l
    show sm_26_l at left 
    with dissolve
    SM "HEY [povname]! se terminó la limonada!!"
    SM "Ve a traer más por el amor de las brujas"

    if femenino:
        hide pv_25_r
        show pv_30_r at right 
        with dissolve
        PV "Shadow Milk!... ella no es una sirvienta"
    if masculino:
        hide pv_25_r
        show pv_30_r at right 
        with dissolve
        PV "Shadow Milk!... él no es un sirviente"


    SM "¡Era broma! ¿en dónde está tu sentido del humor?" 
    SM "Solo quería saber si me hacía caso"

    PV "Ya empezaste..."

    pov "(Estos dos no cambian ni con ropa nueva...)"

    SM "Bueno... ya que estamos todos vestidos para la ocasión..." 
    hide sm_26_l
    show sm_29_l at left 
    hide pv_30_r
    show pv_28_r at right 
    with hpunch
    SM "¡Guerra de almohadas!"

    hide pv_28_r
    show pv_27_r at right 
    with dissolve
    PV "E-espera al menos que se-{nw}"

    play sound "audio/almohada.ogg"
    hide sm_29_l
    if femenino:
        scene almohada_f at temblor 
        pause 1.0
    if masculino:
        scene almohada_m at temblor 
        pause 1.0
    stop sound

    pov "Una almohada voló directo a la cara de Pure Vanilla antes de que terminara la frase."
    pov "Afortunadamente Pure Vanilla logró esquivarlo pero... la almohada me golpeó a mi"

    PV "¡Shadow Milk!"

    SM "¡HAAHAHA!" 
    SM "¡Preparence los dos porque esta guerra apenas empieza!"

    pov "La habitación se convirtió en un caos de almohadas volando y risas." 
    pov "Shadow Milk esquivaba flotando por la habitación mientras Pure Vanilla intentaba ser preciso con sus lanzamientos."
    pov "(Es una gran ventaja volar...)"
    pov "Es divertido verlos convivir de esa manera."

    pov "Shadow Milk chasqueó los dedos con una sonrisa competitiva." 
    if femenino:
        scene pastelazo_f
        with dissolve
        pause 1.0
    if masculino:
        scene pastelazo_m 
        with dissolve
        pause 1.0
    pov "De repente aparecieron dos pasteles flotando en el aire detrás de él."

    SM "¡Hey!... ¿se les apetece algo dulce? aquí les va un postre de media noche"
    pov "Un pastel voló directo a mi rostro, el otro pastel atacando el rostro de Pure Vanilla"
    pov "Mucha crema azulada esparcida por todos lados..."

    PV "¡Shadow Milk...!" 
    PV "Esto es trampa..."

    SM "Es comedia... relájate un poco ¿quieres?"

    pov "Pure Vanilla con la cara llena de crema... se acercó lo suficiente a Shadow Milk para tirar de la capa de él y bajarlo a nuestra altura"

    scene pv_sm_final
    with dissolve
    pause 1.0


    pov "Sin piedad embarró el rostro de Shadow Milk con el restante de crema que Pure Vanilla tenía en su rostro."

    SM "¡Pff—¿! "
    SM "E-esta frío..!"

    pov "Aprovechando que Shadow Milk estaba a mi alcance, decidí tomar algunas plumas de almohada del suelo y pegarlas en el rostro de Shadow Milk"

    pov "Pure Vanilla se rió un poco y mantuvo quieto a Shadow Milk en el proceso"
    scene dormitorio_pv_b
    show sm_31
    with hpunch

    SM "¿¡..Q-qué hacen??!... dejenme ya!"
    SM "¡Traición de ambos bandos!"

    hide sm_31
    show sm_32_l at left 
    with dissolve
    show pv_31_r at right 
    with dissolve
    pov "El rostro de Shadow Milk quedó lleno de crema azulada con algunas plumas pegadas, se veía un poco sorprendido y ligeramente enojado"

    SM "Ambos me deben una cita de spa completa"

    PV "Yo estoy todo pegajoso... pero admito que fue divertido."

    povH "Nunca había tenido una noche tan divertida... hehe"

    PV "La habitación quedó hecha un desastre..."

    SM "Naah.. lo limpiamos mañana." 

    PV "¿Eh?.. pero si yo duermo aquí"

    SM "¿tienes jardín no?"

    pov "Shadow Milk se dejó caer en la cama sin ningún tipo de vergüenza, manchando un poco las sábanas con restos de crema."

    hide pv_31_r
    show pv_32_r at right 
    with dissolve
    PV "¡Oye.. q-que-... eso ensucia más!"

    hide sm_32_l
    show sm_33_l at left 
    with dissolve
    SM "Relájate ya está todo sucio de todas maneras"

    povH "Tiene razón..."

    PV "No, no la tiene..."

    pov "Pure Vanilla suspiró... claramente resignado al desastre absoluto."

    hide pv_32_r
    show pv_31_r at right 
    with dissolve
    PV "En fin..."
    PV "Es hora de irnos a dormir, ya casi son las 3:00am"

    povH "Tienes razón... buenas noches a ambos"

    hide sm_33_l
    show sm_32_l at left 
    with dissolve
    SM "¿Se les olvida alguien o qué? ¿¿HOLA?? yo no tengo habitación"

    PV "Oh lo siento... tengo otra habitación de huéspedes, déjame guiarte Shadow Milk"

    SM "Aja... espero que sea de primera clase..."

    PV "Es adecuada y cómoda, no te preocupes por eso"

    SM "Más te vale, después de esta humillación pública mínimo merezco eso."

    povH "Tú empezaste..."

    SM "Detalles sin importancia."
    hide sm_32_l
    hide pv_31_r
    scene pasillo_noche
    with dissolve
    pov "Los tres salimos de la habitación." 
    pov "El pasillo estaba en silencio, contrastando completamente con el caos de hace unos minutos."
    pov "Nos despedimos ahí... y Pure Vanilla guió a Shadow Milk por el pasillo mientras yo tomaba el camino hacia mi habitación."

    scene dormitorio_noche_sinojo
    with dissolve

    pov "Al cerrar la puerta el silencio finalmente regresó."
    pov "Aún podía sentir la ligereza del atuendo... y el eco de las risas de hace un momento."
    povH "Qué noche..."
    pov "Sin darme cuenta una pequeña sonrisa se quedó en mi rostro antes de caer rendid[terminacion] en la cama."
    pov "(Mañana... será otro día)"
    $ persistent.finales.append("poli_2")

    scene fondonegro
    with dissolve
    stop music fadeout 0.5
    jump creditos 






