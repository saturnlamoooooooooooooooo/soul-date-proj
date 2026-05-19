#TERMINADO (●'◡'●)
image sm_timer_bg = Movie(play="movies/barra_sm_timer.webm", loop=False)
image sm_timer_bg2 = Movie(play="movies/barra_sm_timer2.webm", loop=False)

screen sm_timer(salto):
    add "sm_timer_bg"
    timer sm_tiempo action Jump(salto)

screen sm_timer2(salto):
    add "sm_timer_bg2"
    timer sm_tiempo action Jump(salto)

label iniciar_minijuego_sm:
    $ sm_puntos = 0

    hide sm_8_l
    show sm_10_l at left 
    with dissolve
    SM "Me encantan los desafíos." 
    SM "Hagámoslo así ¿vale? cinco preguntas para medir qué tan vacía o llena está esa cabecita tuya."
    SM "Si logras que mis hilos vibren de emoción con tus respuestas... quizás, solo quizás, este reino deje de parecerme un basurero de azúcar rancia por unos minutos más."

    hide sm_10_l
    show sm_9_l at left    
    with dissolve
    SM "Pero si me aburres... ¡Puf! Desapareceré antes de que puedas decir '¿q-que?', y no volverás a ver este hermoso rostro jamás."

    SM "¿List[terminacion]? ¡Ah! Un detalle... {w=0.5}{color=#520000}ODIO{/color} los silencios largos. Piensa rápido o el telón caerá antes de empezar~"

    jump sm_p1

# PREGUNTA 1 
label sm_p1:
    hide sm_10_l
    hide sm_9_l
    hide pv_21_r
    scene campo
    with fade
    show sm_18 
    with dissolve    
    pov "(Debo concentrarme. Shadow Milk no busca la lógica, busca algo que alimente su ego o su caos... No puedo dudar.)"

    SM "¡Primera pregunta! Una de calentamiento para ver si ese cerebro está bien horneado."
    SM "Dime... ¿Qué es aquello que mientras más intentas ocultar, más fuerte grita su existencia?"

    show screen sm_timer("sm_p1_tiempo")

menu:
    "Una mentira":
        hide screen sm_timer
        hide sm_18
        show sm_4
        with dissolve
        $ sm_puntos += 1
        SM "Una respuesta clásica, casi aburrida... pero supongo que tiene un toque de ironía deliciosa."
        jump sm_p2

    "El miedo":
        hide screen sm_timer
        hide sm_18
        show sm_8
        with dissolve
        SM "El miedo es tan obvio que ni siquiera vale la pena ocultarlo." 
        SM "Esperaba algo con un poco más de... ¡chispas!"
        jump sm_p2

    "La culpa":
        hide screen sm_timer
        hide sm_18
        show sm_19
        with dissolve
        $ sm_puntos += 2
        SM "¡Oh!~ qué poético." 
        SM "Las migajas del remordimiento siempre hacen el mejor espectáculo." 
        SM "Me gusta eso"
        jump sm_p2


label sm_p1_tiempo:
    hide screen sm_timer
    hide sm_18
    show sm_15
    with dissolve
    SM "¿Te quedaste congelad[terminacion]?" 
    SM "El tiempo es un lujo que no te daré"
    jump sm_p2

# PREGUNTA 2 
label sm_p2:
    SM "Segunda pregunta... subamos un poco el tono de la melodía."
    hide sm_15
    hide sm_8
    hide sm_19
    hide sm_4
    show sm_19
    with dissolve
    SM "¿Qué es aquello que todos dicen desear fervientemente... pero cuando se les muestra de frente, prefieren arrancarse los ojos antes que aceptarlo?"

    show screen sm_timer2("sm_p2_tiempo")

menu:
    "La libertad":
        hide screen sm_timer2
        hide sm_19
        show sm_18
        with dissolve
        SM "¡Ja! Todos creen ser libres..." 
        SM "Respuesta equivocada, demasiado optimista para este juego."
        jump sm_p3


    "La realidad":
        hide screen sm_timer2
        hide sm_19
        show sm_11
        with dissolve
        $ sm_puntos += 2
        SM "¡Exacto! La cruda y amarga realidad." 
        SM "Tan diferente de las mentiras dulces de Pure Vanilla, ¿no crees?~"
        jump sm_p3


    "El conocimiento":
        hide screen sm_timer2
        hide sm_19
        show sm_4
        with dissolve
        $ sm_puntos += 1
        SM "Cerca, muy cerca." 
        SM "Pero el conocimiento a veces es un dulce que muchos devoran sin pensar en la indigestión."
        jump sm_p3





label sm_p2_tiempo:
    hide screen sm_timer2
    hide sm_19
    show sm_2
    with dissolve
    SM "¿La respuesta te da escalofríos?" 
    SM "Qué reacción tan poco... entretenida."
    jump sm_p3

# PREGUNTA 3 
label sm_p3:
    hide sm_2
    hide sm_18
    hide sm_4
    hide sm_11
    show sm_18
    with dissolve
    SM "Tercera pregunta... veamos si logras ver a través de mis ojos."
    SM "Dime... ¿por qué crees que me tomo la molestia de jugar contigo en lugar de haberme ido desde hace un buen rato?"

    show screen sm_timer("sm_p3_tiempo")

menu:

    "Es divertido para ti":
        hide screen sm_timer
        hide sm_18
        show sm_4
        with dissolve
        $ sm_puntos += 1
        SM "A duras penas, pero si me divierto contigo"
        jump sm_p4    


    "Buscas entretenerte":
        hide screen sm_timer
        hide sm_18
        show sm_19
        with dissolve
        $ sm_puntos += 2
        SM "Tal vez..."
        jump sm_p4


    "Te sientes solo":
        hide screen sm_timer
        hide sm_18
        show sm_16
        with dissolve
        SM "No sabes absolutamente nada de mi..."
        jump sm_p4

label sm_p3_tiempo:
    hide screen sm_timer
    hide sm_18
    show sm_8
    with dissolve
    SM "¿Te perdiste? qué decepción, empezabas a caerme bien..."
    jump sm_p4

# PREGUNTA 4 
label sm_p4:
    SM "Cuarta pregunta... pongámonos un poco más... crueles."
    hide sm_19
    hide sm_4
    hide sm_16
    hide sm_8
    show sm_19
    with dissolve
    SM "¿Qué deja una cicatriz más profunda? una traición que esperabas o una lealtad que resultó ser una mentira"

    show screen sm_timer2("sm_p4_tiempo")

menu:

    "La lealtad mentirosa":
        hide screen sm_timer2
        hide sm_19
        show sm_11
        with dissolve
        $ sm_puntos += 2
        SM "¡Oh, sí! No hay nada más delicioso que ver cómo se desmorona la confianza ciega." 
        SM "Es... arte puro."
        jump sm_p5

    "La traición esperada":
        hide screen sm_timer2
        hide sm_19
        show sm_4
        with dissolve
        $ sm_puntos += 1
        SM "Doloroso sí, pero le falta ese factor sorpresa que hace que el corazón se rompa con un sonido tan dulce."
        jump sm_p5

    "Ambas duelen igual":
        hide screen sm_timer2
        hide sm_19
        show sm_2
        with dissolve
        SM "¡Aburrido y mediocre!" 
        SM "No acepto respuestas tibias." 
        SM "¡Elige un bando o baja del escenario!"
        jump sm_p5


        

label sm_p4_tiempo:
    hide screen sm_timer2
    hide sm_19
    show sm_15
    with dissolve
    SM "El silencio es la respuesta de los cobardes." 
    SM "Me estás aburriendo galletita."
    jump sm_p5

# PREGUNTA 5 
label sm_p5:
    hide sm_4
    hide sm_11
    hide sm_15
    hide sm_2
    show sm_3
    with dissolve
    SM "¡El gran final!" 
    SM "La pregunta que decidirá si bajo el telón o si te concedo un bis."
    hide sm_3 
    show sm_18
    with dissolve
    SM "¿Qué razón podrías darme para quedarme?"

    show screen sm_timer("sm_p5_tiempo")

menu:

    "Pure Vanilla puede redimirte":
        hide screen sm_timer
        hide sm_18
        show sm_5
        with dissolve
        SM "¡¿QUÉ?!" 
        SM "¡No menciones a ese pedazo de masa rancia y santurrona!" 
        jump sm_resultado    

    "Podrías aprender algo nuevo":
        hide screen sm_timer
        hide sm_18
        show sm_8
        with dissolve
        $ sm_puntos += 1
        SM "¿Aprender? podría aprender más de ti... solo si vales la pena"
        jump sm_resultado        

    "Será... interesante":
        hide screen sm_timer
        hide sm_18
        show sm_19
        with dissolve
        $ sm_puntos += 2
        SM "Hmmm..."
        jump sm_resultado



label sm_p5_tiempo:
    hide screen sm_timer
    hide sm_18
    show sm_14
    with dissolve
    SM "Tic, tac... el tiempo se acabó y mi paciencia también." 
    jump sm_resultado


# RESULTADO
label sm_resultado:
    if sm_puntos == 10:
        if ruta_sm < 4:
                $ ruta_sm += 1
        $ picante_sm = True
        hide sm_14
        hide sm_5
        hide sm_8
        hide sm_19 
        show sm_19 
        with dissolve
        SM "{size=35}{color=#8cc0ffa4}Vaya, vaya... ni un solo.. error... me has dejado... intrigado~{/color}{/size}{nw}"
        $ comodin_sm = True

    if sm_puntos >= 7:
        hide sm_14
        hide sm_5
        hide sm_8
        hide sm_19
        show sm_3 
        with dissolve
        SM "¡RING RING RING! ¡La función ha terminado y el público {size=35}...yo por su puesto{/size} está satisfecho!"
        jump sm_post_juego

    else:
        hide sm_14
        hide sm_5
        hide sm_8
        hide sm_19
        show sm_3 
        with dissolve
        SM "¡RING RING RING! El espectáculo ha sido un completo desastre." 
        hide sm_3
        show sm_14
        with dissolve
        SM "¡Devuélvanme mi tiempo!"

        hide sm_14
        show sm_9
        with dissolve
        SM "Este reino es un desierto de aburrimiento y tú solo eres una galleta más del montón." 
        SM "¡C'est la vie!~"
        SM "¡Adiós para siempre! no te molestes en buscarme, me dan alergia los perdedores como tú."
        hide sm_9
        jump comodin_perdido

label comodin_perdido:
    scene campo
    with fade
    show pv_21
    with dissolve
    pov "Se desvaneció... desapareció en una carcajada burlona sin dejar rastro..."
    povH "Supongo que... no fui lo suficientemente interesante para él..."

    PV "No te castigues así... tratar con él es como intentar atrapar el humo con las manos."
    PV "Por favor, no dejes que sus palabras te afecten." 
    PV "Él vive para sembrar esa duda en los demás..." 
    PV "Vámonos de aquí."
    PV "Este lugar me trae demasiados recuerdos amargos y no es seguro." 
    PV "Debemos volver al castillo ahora mismo."

    pov "Asentí con la mirada baja, sintiendo un peso extraño en el pecho."
    if rapto_sm:
        pov "(Siento que perdí una oportunidad única de entender qué ocurrió entre ellos dos... ahora ese secreto se ha ido con él.)"
    else:
        pov "(Shadow Milk hablaba de Pure Vanilla con un odio tan personal... me pregunto qué pecado del pasado los mantiene atados de esta forma.)"
    hide pv_21
    jump drama_pv