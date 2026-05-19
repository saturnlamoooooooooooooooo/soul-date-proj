#TERMINADO (●'◡'●)



default rapto_sm = False
default no_responde = False


image sm_video = Movie(play="movies/sm_manos.webm", loop=False)

label sm_dormitorio:
    pov "(Siento... una pequeña ventizca cálida en mi oído pero no puedo moverme)"

    menu:
        "Responderle":
            if ruta_sm < 1:
                $ ruta_sm += 1
            jump sm_responder
        "Mantenerse en silencio":
            jump sm_silencio







label sm_responder:

    pov "(No debería seguirle el juego... pero tampoco puedo ignorarlo.)"
    povH "¿Sahdow Milk?"

    SMsinnombre "Qué amable~ al menos alguien se toma la molestia de decir mi nombre."

    pov "(No suena agradecido)"
    povH "Entonces sí eres tú."

    SMsinnombre "Depende"

    povH "¿Eh?... ¿depende de qué?"

    SMsinnombre "De lo que creas que soy."

    povH "No estoy para acertijos..."

    SMsinnombre "Y aún así me llamaste... curioso, ¿no?"


    povH "No intentaba—{w=1.5} {nw}"

    SMsinnombre "¿Invocarme?{w=0.5} solo tenía curiosidad."
    SMsinnombre "No eres el primero que dice mi nombre sin pensar, pero sí eres de los pocos que... se quedan"

    povH "No me estoy quedando... yo solo estoy intentando entender qué está pasando."
    
    SMsinnombre "Mmm... claro{w=0.5}, {wave=5,55,#8CC0FF} entender {/wave}... siempre empiezan así."
    SMsinnombre "Después de todo... solo escuchas una voz y ni siquiera puedes verme... entonces yo podría ser cualquier cosa, ¿no?"

    povH "...{w=0.5} entonces deja de esconderte." 
    povH "Si de verdad estás aquí... preséntate." 
    povH "No voy a seguir hablando con algo que ni siquiera puedo ver."

    SMsinnombre "{wave=4,55,#8CC0FF}Oh~{/wave}... ¿Eso fue una invitación? qué direct[terminacion] eres."

    pov "(…¿Qué?)"
    povH "No es una invitación, es una petición."

    SMsinnombre "¿Estás seguro?" 
    SMsinnombre "Porque suena mucho a que quieres que aparezca frente a ti~"
    SMsinnombre "Así, sin más... en tu habitación... y a estas horas."

    povH "Solo quiero ver con quién estoy hablando."

    SMsinnombre "Mmm... claro “ver con quién hablo”, “que se muestre frente a mí”... suena bastante personal para alguien que dice no estar interesad[terminacion]."

    pov "(Esto se está desviando demasiado.)"
    povH "Estás cambiando lo que dije."

    SMsinnombre "¿Lo estoy?" 
    SMsinnombre "Tal vez solo estoy escuchando lo que realmente quieres decir."

    povH "No." 
    povH "Solo quiero respuestas claras."

    SMsinnombre "Y yo te las daría... pero entonces se acabaría la parte interesante."

    povH "No estoy aquí para entretenerte."

    SMsinnombre "¿No?"
    SMsinnombre "Porque desde mi punto de vista... entraste en tu habitación, dijiste mi nombre... y ahora me estás pidiendo que me acerque."
    SMsinnombre "Es difícil no tomarlo de otra forma~"

    povH "Te estás imaginando cosas."

    SMsinnombre "¿Yo? pensé que [articulo] que imaginaba cosas eras tú porque sigues hablando con una voz que no puedes ver" 
    SMsinnombre "¿No eres tú quién imagina cosas? hehe..."

    povH "Si tan seguro estás, entonces aparece... o simplemente no puedes hacerlo."

    SMsinnombre "Cuidado..."
    SMsinnombre "Eso ya suena como un reto y no es buena idea retarme cuando ni siquiera sabes con quién estás tratando."
    stop music  
    SMsinnombre "Además... {color=#520000}¿Quién dijo que no estoy lo suficientemente cerca ya?{/color}"
    play sound "audio/efecto.ogg" volume 0.5
    pause 2.0
    show sm_video at temblor

    povH "¿Qué quier-{nw}"
    stop sound 

    hide sm_video
    scene fondonegro
    pause 1.0
    SMsinnombre "¿Ya estoy lo suficientemente cerca de ti dulzura?"
    SMsinnombre "Tengo muchas cosas que quiero mostrarte pero no aquí... duerme un poco ¿quieres?"

    pov "(¿Qué es esto? esta sensación... {w=0.5}me siento.. con sueñ-...sueño...)"

    SMsinnombre "hehehe~"
    $ rapto_sm = True
    pause 1.0
    jump secuestro














label sm_silencio:
    $ rapto_sm = True
    $ no_responde = True

    pov "(Si me quedo inmóvil y no emito ningún sonido, tal vez la ilusión se rompa y él desaparezca.)"

    SMsinnombre "...{w=1.0} ¿Así que elegimos el mutismo?" 
    SMsinnombre "Qué decepción... esperaba que fueras algo más interesante que una estatua de azúcar."

    pov "(El pánico me sube por mi garganta... no quiero responder, pero su voz es demasiado real como para ignorarla.)" 

    SMsinnombre "No me gusta tener monólogos cuando sé que mis palabras están bailando en tus oídos." 
    SMsinnombre "Fingir que no estoy aquí es muuuuuuy aburrido."
    povH ".{w=0.5}.{w=0.5}.{w=1.0} {nw}"
    SMsinnombre "Vaya... ¿se te quedaron las migajas atravesadas en la garganta?"
    SMsinnombre "En ese caso no te muevas... yo mismo te ayudaré a hablar, aunque tenga que ser a la fuerza"

    play sound "audio/efecto.ogg" volume 0.5
    pause 2.0
    show sm_video at temblor


    povH "¿Qué quier—{nw}"
    stop sound 
    hide sm_video 
    scene fondonegro
    pause 1.0

    pov "(Todo se oscureció.)"
    pov "(No vi nada, pero el aire se movió con fuerza... alguien estaba demasiado cerca de mí.)"
    stop music fadeout 1.0
    SMsinnombre "Shhh... ni un sonido... eres expert[terminacion] en eso querid[terminacion]... no querrás que esa masa mal horneada nos escuche."

    pov "(Su voz está pegada a mi nuca, vibrando directamente en mi cabeza.)"

    SMsinnombre ".{w=0.2}.{w=0.2}.{w=0.5} {nw}"
    SMsinnombre ".{w=0.5}.{w=0.5}.{w=1.0} {nw}"
    SMsinnombre "Se fue..."
    povH "¿Eres Shadow Milk, verdad? Pure Vanilla me advirtió sobre ti... sé quién eres."

    SM "¡Bingo! Siii, soy yo~" 
    SM "Pero también soy alguien que detesta ser ignorado cuando el público tiene tantas ganas de gritar."

    pov "Sigo sin verlo, pero su presencia es asfixiante." 
    pov "Siento que observa cada una de mis reacciones."

    if escapo_sm:
        SM "Además... ya tenemos historia, ¿no crees? todo depende de qué lado de la máscara quieras mirar."
        SM "Fue divertido verte huir en aquel jardín... cerraste los ojos como si el mundo fuera a desaparecer."
        SM "Corriste con un pavor muy auténtico... como si supieras que hay verdades que no puedes aceptar."

        pov "(Lo recuerda perfectamente, entonces no fue una pesadilla... él estuvo allí todo el tiempo.)"

    SM "Pero basta de introducciones... ahora que te tengo aquí, sería un desperdicio dejar la función a medias."

    povH "¿A qué te refieres... qué piensas hacer?"

    SM "A que este lugar es demasiado aburrido y pequeño para una conversación que cambie el destino, ¿no crees?"
    SM "Te llevaré a un escenario mucho más adecuado." 
    SM "Sin interrupciones, ni reyes santos, ni salvadores molestos."
    SM "Oh tranquil[terminacion]... no te vas a romper." 
    SM "Al menos... aún no." 
    SM "¡La función apenas comienza!..."

    pause 1.0

    jump secuestro