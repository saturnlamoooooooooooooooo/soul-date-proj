
# screen para el click
screen libro_click:
    imagebutton:
        idle "libro_romantico"
        xpos 38
        ypos 677
        action [Hide("libro_click"), Jump("comodin_pv")]

# escena principal
label escena_biblioteca:

    pov "Se ve nervioso, mucho más de lo normal... no es ese aire tranquilo que suele tener siempre." 
    pov "Algo en su expresión no encaja del todo, sus movimientos son rápidos pero les falta esa precisión habitual."
    
    povH "No pasa nada,{w=0.5} solo—{nw}"

    PV "No te preocupes, puedo encargarme yo mismo de esto." 
    PV "No es necesario que te incomodes por algo tan simple, de verdad."

    pov "Su voz sigue siendo suave, pero hay algo contenido en él, como si estuviera haciendo un esfuerzo enorme por mantenerse igual a pesar de todo."
    pov "¿Qué pasará por su mente? Quisiera saberlo... {w=0.5} pero..."
    jump evento_libro

label evento_libro:
    show caida_a
    show screen libro_click
    pause 1.5
    hide screen libro_click
    jump libro_tiempo_fuera

# si se acaba el tiempo
label libro_tiempo_fuera:
    scene caida_c
    with dissolve
    pov "Es extraño, hace un momento estábamos en completa paz, pero ahora ese nerviosismo no desaparece, como si algo lo hubiera desestabilizado por completo."
    pov "¿Estaré pensando demasiado o realmente algo cambió en él?" 
    pov"Ni siquiera noté cuándo terminó de recoger los libros."
    pov "Para cuando reaccioné, ya los había dejado en una mesa cercana y estaba de pie frente a mí, intentando actuar como si nada hubiera pasado."
    pov "Pero algo sí pasó... puedo sentirlo vibrar en el aire."

    jump continuar_pv


label comodin_pv:
    if ruta_pv < 4:
        $ ruta_pv += 1

    if femenino:
        $ comodin_pv = True        
        scene luz_pv_f
        with dissolve
        pause 0.5
    if masculino:
        $ comodin_pv = True
        scene luz_pv_m
        with dissolve
        pause 0.5

    pov "Sin pensarlo intenté ayudarlo también, pero terminamos tomando el mismo libro al mismo tiempo, haciendo que nuestros dedos se rozaran por un instante."
    pov "Ahí está otra vez esa sensación... como pequeñas luciérnagas volando en mi estómago." 
    pov "Su mano es tan cálida que resalta demasiado contra la mía."
        
    povH ".{w=0.2}.{w=0.2}.{w=0.5} {nw}"
    PV ".{w=0.2}.{w=0.2}.{w=0.5} {nw}"

    pov "¿Él sentirá lo mismo o solo soy yo reaccionando de esta manera?"

    if femenino:
        scene luz_pv_f_2
        with dissolve
    if masculino:
        scene luz_pv_m_2
        with dissolve
    PV "Lo siento, no era mi intención incomodarte, solo actué sin pensar."

    if femenino:
        scene luz_pv_f
        with dissolve
    if masculino:
        scene luz_pv_m
        with dissolve
    povH "N-No, está bien... yo también fui demasiado rápid[terminacion]"
        
    pov "Ninguno de los dos soltaba el libro aún, como si ese pequeño contacto nos hubiera dejado congelados por un momento."

    PV ".{w=0.5}.{w=0.5}.{w=1.0} {nw}"
    pov "Ajustó ligeramente su agarre, cubriendo casi por completo mi mano con la suya sin darse cuenta."
    pov "Esto no ayuda en nada a mi pobre corazón."
    pov "Nuestras miradas se cruzaron por un instante, haciendo que todo se sintiera mucho más cercano de lo normal."

    if femenino:
        scene luz_pv_f_2
        with dissolve
    if masculino:
        scene luz_pv_m_2
        with dissolve
    PV "Deberíamos continuar, aún queda trabajo por hacer aquí."

    if femenino:
        scene luz_pv_f
        with dissolve
    if masculino:
        scene luz_pv_m
        with dissolve
    povH "S-Sí... claro."
    pov "Dejamos los libros en una mesa cercana mientras él se ponía de pie frente a mí, recuperando su calma habitual."
    pov "Aún siento el rastro de su calor en mi mano."

    jump continuar_pv