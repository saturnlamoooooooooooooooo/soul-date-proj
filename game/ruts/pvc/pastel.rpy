


label final_pacifico:

    pov "Me acerqué un poco más a él." 
    pov "En este momento no parecía un rey ni un líder... solo se veía como alguien realmente roto por la preocupación."

    povH "Oye... mírame." 
    povH "Nada de esto fue tu culpa."

    hide pv_23
    show pv_20 
    with dissolve
    PV "Pero yo juré que estarías a salvo... {w=0.5}y—{nw}"

    povH "En serio, Pure Vanilla...." 
    povH "No podías haber adivinado que algo así pasaría."
    povH "Estoy aquí, ¿ves? estoy bien y al final no pasó nada grave."

    pov "Intenté forzar una pequeña sonrisa para transmitirle algo de la paz que él siempre intentaba darme."

    hide pv_20 
    show pv_19 
    with dissolve
    PV "Aun así... mi error fue dejarte sin compañía." 
    PV "No debí perderte de vista ni un solo segundo."

    povH "No puedes cargar con el peso de todo el mundo tú solo." 
    povH "También eres una galleta, no un monumento de piedra."

    PV "...Gracias." 
    PV "Escuchar eso de tu parte significa mucho más de lo que imaginas."

    PV "Deberíamos regresar de inmediato al castillo." 
    PV"Estarás mucho más segur[terminacion]..."

    povH "Tienes razón... vamos."

    hide pv_19 
    scene castillo
    with dissolve

    pov "El camino de regreso fue extrañamente tranquilo, pero mi mente era un caos." 
    pov "Las imágenes del castillo de Shadow Milk seguían grabadas en mis ojos."
    pov "(No puedo guardarme esto... Pure Vanilla merece saber la verdad de lo que ocurrió anoche.)"

    pov "Una vez cruzamos el umbral del castillo, me detuve en seco... mis pies pesaban."
    povH "Pure Vanilla... espera." 
    povH"Hay algo más que necesito decirte."

    show pv_4 
    with dissolve
    PV "¿Hm? ¿Qué ocurre?" 
    PV"Te ves pálid[terminacion]... {w=0.5}¿te sientes mal? ¿necesitas que cure algo de ti?"

    pov "Respiré hondo... sentía un nudo amargo en la garganta que me impedía soltar las palabras, pero finalmente logré romper el silencio."

    if rapto_sm:
        hide pv_4 
        show pv_20 
        with dissolve
        povH "Sobre Shadow Milk... no fue solo un encuentro casual en el campo."
        povH "Él... él me raptó."
        if no_manzana:
            povH "Todo empezó en ese jardín... vi una manzana azul." 
            povH "No llegué a comerla, pero aun así..."
        povH"Esa misma noche apareció en mi habitación y me llevó a un lugar distorsionado." 
        povH "No sé cuánto tiempo estuve atrapad[terminacion] allí."
        povH "Pareció una eternidad, aunque fuera una noche." 
        povH "No te lo dije en el campo porque no quería que tu angustia fuera peor..."
    else:
        hide pv_4 
        show pv_20 
        with dissolve
        povH "Todo empezó en el jardín... vi una manzana azul y... caí en su trampa." 
        povH "La comí y todo se volvió oscuro." 
        povH "Me llevó a un lugar extraño que desafiaba toda lógica... perdí la noción del tiempo por completo."

    PV ".{w=0.5}.{w=0.5}.{w=1.0} {nw}"
    hide pv_20 
    show pv_5 
    with dissolve
    PV "Gracias por tener el valor de confiar en mí para decírmelo..." 
    PV "Mientras lleves ese broche contigo, su magia no podrá tocarte de nuevo."
    PV "Estarás a salvo si te mantienes cerca de mi."

    pov "Sus palabras lograron calmar un poco el latido errático de mi corazón, aunque una parte de mí seguía sintiendo que algo no encajaba del todo."

    PV "Ven conmigo... conozco un lugar en el castillo donde el ruido del mundo no llega." 
    PV "Allí podremos estar más tranquilos."

    pov "Asentí en silencio, sintiendo un leve alivio, y lo seguí por los pasillos bañados por el sol..."
    
    jump drama_pv


label drama_pv:
    hide pv_5 
    scene sala_castillo
    with dissolve

    pov "Entramos en una sala vasta y solemne." 
    pov "El silencio aquí se siente sagrado, roto solo por la luz que atraviesa un enorme vitral, tiñendo el suelo de mil colores suaves."
    pov "(Qué paz transmite este lugar... es hermoso.)"
    pov "Me acerqué lentamente, atraíd[terminacion] por la figura central que dominaba el cristal de colores..."

    povH "Esa chica... se ve tan serena, casi angelical."
    pov "Incliné la cabeza, tratando de descifrar la historia detrás de esos ojos de vidrio."
    povH "¿Quién es ella, Pure Vanilla?"
    show pv_21 
    with dissolve
    PV ".{w=0.5}.{w=0.5}.{w=1.0} {nw}"

    pov "El aire en la habitación pareció volverse más denso tras mi pregunta." 
    pov "No fue un cambio brusco, pero la calidez de Pure Vanilla se tornó en una melancolía palpable."

    PV "Ella es White Lily Cookie..."
    PV "Mi mejor amiga desde que apenas éramos niños..."

    pov "Su voz bajó de tono, cargada de un peso que los años no habían logrado aligerar."

    PV "Siempre poseyó una curiosidad infinita... y una fuerza inquebrantable, incluso cuando ella misma dudaba de su valor."

    PV "Durante la gran guerra contra Dark Enchantress... ella... tomó una decisión..." 
    PV "Se sacrificó por todos nosotros... luchó con valentía hasta el final"
    PV "Gracias a ella pudimos prevalecer... pero esa victoria fue también el día más oscuro de mi vida." 
    hide pv_21 
    show pv_19 
    with dissolve
    PV "El día en que la perdí para siempre."

    pov "Me quedé sin aliento." 
    pov "No sabía qué decir... la sinceridad en su voz me oprimió el pecho." 
    pov "No había rastro de drama forzado, solo un vacío genuino."

    PV "Este memorial... lo erigí para asegurarme de que el mundo nunca olvide quién fue, ni el tamaño del regalo que nos dejó a todos."

    pov "(.{w=0.5}.{w=0.5}.){w=1.0} {nw}"

    pov "Volví a mirar el vitral." 
    pov "Ahora ya no solo veía una imagen bonita... veía un recordatorio de una pérdida..."
    povH "Debió ser alguien verdaderamente especial para dejar una huella tan profunda en ti."

    PV "Lo fue..."

    pov "Un silencio cómodo se instaló entre nosotros." 
    pov "No era una ausencia de palabras, sino un momento de respeto compartido por alguien que ya no estaba."

    PV ".{w=0.5}.{w=0.5}.{w=1.0} {nw}"
    PV "Hm... perdoname." 
    PV "Creo que me dejé llevar por el pasado." 
    PV "Deberíamos cambiar de aires."
    hide pv_19 
    show pv_8 
    with dissolve
    pov "Él parpadeó y levantó la mirada con una sonrisa valiente, esforzándose por no dejar que la tristeza se apoderara de la tarde."

    PV "Es la temporada de los arándanos dulces." 
    PV "Crecen en abundancia en los rincones de los jardines del reino."
    PV "¿Te gustaría acompañarme a recoger algunos?" 
    PV "Dicen que el aire fresco ayuda a sanar los pensamientos."

    povH "¿Arándanos? me parece una idea fantástica." 
    povH "Creo que a los dos nos vendría bien un poco de distracción."

    PV "Entonces, sigamos el rastro del aroma dulce."


    jump arandanos



label cocinar:

    scene sala_castillo_tarde
    with dissolve
    show pv_8 
    with dissolve

    pov "De regreso al castillo con la canasta llena, una idea comenzó a dar vueltas en mi cabeza." 
    pov "Quería agradecerle de alguna forma."
    pov "(Quizás pueda darle una sorpresa... algo hecho por mí.)"
    
    povH "Oye... ¿podrías decirme dónde queda la cocina?"

    PV "Por supuesto." 
    PV "Al final de este pasillo, a la derecha." 
    PV "Es un lugar muy acogedor, seguro te sentirás como en casa allí."

    pov "Asentí con gratitud y me despedí de él temporalmente, encaminándome hacia mi pequeño proyecto secreto."
    hide pv_8 
    scene cocina_a
    with dissolve

    pov "La cocina era un lugar lleno de aromas deliciosos y luz suave." 
    pov "Dejé los arándanos sobre la mesa de madera y suspiré hondo, preguntándome por dónde empezar."

    pov "Revisando entre los estantes, encontré una receta escrita con una caligrafía elegante..."
    pov "Parecía una receta antigua, con ingredientes simples pero que prometían un resultado delicioso."
    pov "(Un pastel de arándanos... perfecto, voy a intentarlo.)"
    
    pov "Con mucha paciencia, comencé a mezclar los ingredientes." 
    pov "Me concentré en cada paso, disfrutando de la textura de la masa y el aroma de los frutos frescos."
    pov "Cada movimiento me hacía sentir más conectada con este lugar... como si por fin estuviera encontrando mi propio espacio."

    scene horno_a
    with dissolve
    pov "Con cuidado coloqué la masa en el horno, ajustando la temperatura según las indicaciones de la receta."

    play sound "audio/fuego.ogg" volume 0.5 
    scene horno_b
    with dissolve
    pov "(¿No es demasiado-...?)"
    stop sound
    pov "Volví a leer la receta y así era al parecer, pero no pude evitar sentir un poco de nerviosismo."

    scene horno_a
    with dissolve
    pov "Finalmente, saqué el pastel del horno y lo dejé enfriar un poco para después decorarlo con unas rosas de azucar y algunos arándanos frescos por encima." 

    scene pastel
    with dissolve
    pov "El resultado era hermoso... el aroma era irresistible, y aunque no tenía experiencia cocinando, me sentía orgullos[terminacion] de lo que había logrado."
    pov "Corte un trozo de pastel para probarlo y... ¡estaba delicioso! No podía esperar para compartirlo con Pure Vanilla."
    pov "Corte otro trozo para llevarselo a él, envolviéndolo cuidadosamente para que no se estropeara durante el camino."
    pov "Tendre que adivinar dónde se encuentra ahora... espero que no se haya alejado mucho..."
    jump buscar_vainilla

    label buscar_vainilla:
    menu:
        "La biblioteca":       
            scene biblioteca
            with dissolve
            pause 0.5
            pov "(hmmm... no está aquí...)" 
            jump buscar_vainilla
        "Sala principal":
            scene sala_castillo_noche
            with dissolve
            pov "Al llegar a la sala principal, lo encontré mirando por la ventana, perdido en sus pensamientos."
            jump continuar
        "Su dormitorio":
            pov "(Ni si quiera sé en donde está su dormitorio...)" 
            jump buscar_vainilla
    
    label continuar:
    scene sala_castillo_noche
    with dissolve
    pov "La mirada de Pure Vanilla se iluminó de una forma preciosa en cuanto me vio entrar con el pastel." 
    show pv_1
    with dissolve
    pov "Su sonrisa fue el mejor premio."
    
    povH "Preparé esto con los arándanos que recogimos esta tarde... por favor, toma una rebanada." 
    povH "Quería agradecerte por todo."

    PV "Oh... [povname], esto es realmente tierno de tu parte." 
    PV "Huele de maravilla, muchas gracias."

    pov "Lo observé mientras probaba el pastel, esperando su reacción con nerviosismo."

    hide pv_1
    show pv_18 
    with dissolve
    PV "¡Wow! esto es increíble, no sabía que tenías habilidades culinarias increibles."
    PV "De verdad, esto es delicioso... me has sorprendido gratamente."

    povH "Me alegra que te guste... quería hacer algo especial por nuestra amistad."

    PV "Bueno, no solo me has hecho un pastel delicioso, sino que también has demostrado ser una persona increíblemente dulce y considerada."

    pov "Su sonrisa se volvió aún más cálida, y sentí que mi corazón se derretía un poco más con cada palabra amable que me decía."
    povH "B-bueno... ya creo que es hora de que me vaya a descansar... ha sido un día largo y creo que lo necesito."

    hide pv_18 
    show pv_8
    with dissolve
    PV "Claro, entiendo perfectamente, ha sido un día agradable."
    PV "Descansa bien [povname]."

    povH "Gracias, Pure Vanilla... buenas noches."
    pov "Asentí con una sonrisa, sintiendo una mezcla de gratitud y alegría."

    hide pv_8
    scene dormitorio_noche_sinojo
    with dissolve

    pov "Después de despedirme, volví a mi habitación con el corazón ligero."
    pov "He encontrado un amigo... alguien que realmente ve quién soy y que se preocupa por mí."
    pov "Me recosté en la cama, sintiendo una paz que no había experimentado en mucho tiempo."
    pov "(Mañana será otro día...)"

    scene fondonegro
    with dissolve
    stop music fadeout 0.5
    centered "{size=60}{color=#8B0000}| 0/5 ¿amigos eh? |{/color}{/size}"


    jump creditos