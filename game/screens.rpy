# Elimina el bloque "python early" y pon solo esto:
default persistent.finales = []

################################################################################
## Inicialización
################################################################################

init offset = -1
default quick_menu = True


################################################################################
## Estilos
################################################################################

style default:
    properties gui.text_properties()
    language gui.language

style input:
    properties gui.text_properties("input", accent=True)
    adjust_spacing False

style hyperlink_text:
    properties gui.text_properties("hyperlink", accent=True)
    hover_underline True

style gui_text:
    properties gui.text_properties("interface")


style button:
    properties gui.button_properties("button")

style button_text is gui_text:
    properties gui.text_properties("button")
    yalign 0.5


style label_text is gui_text:
    properties gui.text_properties("label", accent=True)

style prompt_text is gui_text:
    properties gui.text_properties("prompt")


style bar:
    ysize gui.bar_size
    left_bar Frame("gui/bar/left.png", gui.bar_borders, tile=gui.bar_tile)
    right_bar Frame("gui/bar/right.png", gui.bar_borders, tile=gui.bar_tile)

style vbar:
    xsize gui.bar_size
    top_bar Frame("gui/bar/top.png", gui.vbar_borders, tile=gui.bar_tile)
    bottom_bar Frame("gui/bar/bottom.png", gui.vbar_borders, tile=gui.bar_tile)

style scrollbar:
    ysize gui.scrollbar_size
    base_bar Frame("gui/scrollbar/horizontal_[prefix_]bar.png", gui.scrollbar_borders, tile=gui.scrollbar_tile)
    thumb Frame("gui/scrollbar/horizontal_[prefix_]thumb.png", gui.scrollbar_borders, tile=gui.scrollbar_tile)

style vscrollbar:
    xsize gui.scrollbar_size
    base_bar Frame("gui/scrollbar/vertical_[prefix_]bar.png", gui.vscrollbar_borders, tile=gui.scrollbar_tile)
    thumb Frame("gui/scrollbar/vertical_[prefix_]thumb.png", gui.vscrollbar_borders, tile=gui.scrollbar_tile)

style slider:
    ysize gui.slider_size
    base_bar Frame("gui/slider/horizontal_[prefix_]bar.png", gui.slider_borders, tile=gui.slider_tile)
    thumb Transform("gui/slider/horizontal_[prefix_]thumb.png", zoom=0.25)

style slider_thumb:
    background None

style vslider:
    xsize gui.slider_size
    base_bar Frame("gui/slider/vertical_[prefix_]bar.png", gui.vslider_borders, tile=gui.slider_tile)
    thumb "gui/slider/vertical_[prefix_]thumb.png"


style frame:
    padding gui.frame_borders.padding
    background Frame("gui/frame.webp", gui.frame_borders, tile=gui.frame_tile)



################################################################################
## Pantallas internas del juego
################################################################################


## Pantalla de diálogo #########################################################
##
## La pantalla de diálogo muestra el diálogo al jugador. Acepta dos parámetros,
## 'who' y 'what', es decir, el nombre del personaje que habla y el texto que ha
## de ser mostrado respectivamente. (El parámetro 'who' puede ser 'None' si no
## se da ningún nombre.)
##
## Esta pantalla debe crear un texto visualizable con id "what" que Ren'Py usa
## para gestionar la visualización del texto. Puede crear también visualizables
## con id "who" y id "window" para aplicar propiedades de estilo.
##
## https://www.renpy.org/doc/html/screen_special.html#say

screen say(who, what):

    window:
        id "window"

        if who is not None:

            window:
                id "namebox"
                style "namebox"

                text who:
                    id "who"
                    style "say_label"

        text what:
            id "what"
            style "say_dialogue"


    ## Si hay una imagen lateral, la muestra encima del texto. No la muestra en
    ## la variante de teléfono - no hay lugar.
    if not renpy.variant("small"):
        add SideImage() xalign 0.0 yalign 1.0


## Permite que el 'namebox' pueda ser estilizado en el objeto 'Character'.
init python:
    config.character_id_prefixes.append('namebox')

style window is default
style say_label is default
style say_dialogue is default
style say_thought is say_dialogue

style namebox is default
style namebox_label is say_label


style window:
    xalign 0.5
    xfill True
    yalign gui.textbox_yalign
    ysize gui.textbox_height

    background Image("gui/textbox.webp", xalign=0.5, yalign=1.0)

style namebox:
    xpos gui.name_xpos
    xanchor gui.name_xalign
    xsize gui.namebox_width
    ypos gui.name_ypos
    ysize gui.namebox_height

    background Frame("gui/namebox.webp", gui.namebox_borders, tile=gui.namebox_tile, xalign=gui.name_xalign)
    padding gui.namebox_borders.padding

style say_label:
    properties gui.text_properties("name", accent=True)
    xalign gui.name_xalign
    yalign 0.5

style say_dialogue:
    properties gui.text_properties("dialogue")

    xpos gui.dialogue_xpos
    xsize gui.dialogue_width
    ypos gui.dialogue_ypos

    adjust_spacing False

## Pantalla de introducción de texto ###########################################
##
## Pantalla usada para visualizar 'renpy.input'. El parámetro 'prompt' se usa
## para pasar el texto presentado.
##
## Esta pantalla debe crear un displayable 'input' con id "input" para aceptar
## diversos parámetros de entrada.
##
## https://www.renpy.org/doc/html/screen_special.html#input

screen input(prompt):
    style_prefix "input"

    window:

        vbox:
            xanchor gui.dialogue_text_xalign
            xpos gui.dialogue_xpos
            xsize gui.dialogue_width
            ypos gui.dialogue_ypos

            text prompt style "input_prompt"
            input id "input"

style input_prompt is default

style input_prompt:
    xalign gui.dialogue_text_xalign
    properties gui.text_properties("input_prompt")

style input:
    xalign gui.dialogue_text_xalign
    xmaximum gui.dialogue_width


## Pantalla de menú ############################################################
##
## Esta pantallla presenta las opciones internas al juego de la sentencia
## 'menu'. El parámetro único, 'items', es una lista de objetos, cada uno los
## campos 'caption' y 'action'.
##
## https://www.renpy.org/doc/html/screen_special.html#choice

screen choice(items):
    style_prefix "choice"

    vbox:
        for i in items:
            textbutton i.caption action i.action


style choice_vbox is vbox
style choice_button is button
style choice_button_text is button_text

style choice_vbox:
    xalign 0.5
    ypos 405
    yanchor 0.5

    spacing gui.choice_spacing

style choice_button is default:
    properties gui.button_properties("choice_button")

style choice_button_text is default:
    properties gui.text_properties("choice_button")


## Pantalla de menú rápido #####################################################
##
## El menú rápido se presenta en el juego para ofrecer fácil acceso a los menus
## externos al juego.

screen quick_menu():

    ## Asegura que esto aparezca en la parte superior de otras pantallas.
    zorder 100

    if quick_menu:

        hbox:
            style_prefix "quick"
            style "quick_menu"

            textbutton _("Saltar") action Skip() alternate Skip(fast=True, confirm=True)
            textbutton _("Auto") action Preference("auto-forward", "toggle")
            textbutton _("Ajustes") action ShowMenu('preferences')



## Este código asegura que la pantalla 'quick_menu' se muestra en el juego,
## mientras el jugador no haya escondido explícitamente la interfaz.
init python:
    config.overlay_screens.append("quick_menu")

style quick_menu is hbox
style quick_button is default
style quick_button_text is button_text

style quick_menu:
    xalign 0.5
    yalign 1.0

style quick_button:
    properties gui.button_properties("quick_button")

style quick_button_text:
    properties gui.text_properties("quick_button")


################################################################################
## Principal y Pantalla de menu del juego.
################################################################################

## Pantalla de navegación ######################################################
##
## Esta pantalla está incluída en el menú principal y los menús del juego y
## ofrece navegación a los otros menús y al inicio del juego.

screen navigation():

    vbox:
        style_prefix "navigation"

        xpos gui.navigation_xpos
        yalign 0.0

        spacing gui.navigation_spacing

        # CONDICIÓN BASE
        if main_menu and not renpy.get_screen("load") and not renpy.get_screen("preferences") and not renpy.get_screen("about"):

            # =========================
            # 💻 PC
            # =========================
            if not renpy.variant("small"):

                imagebutton:
                    idle "gui/start_button1.webp"
                    hover "gui/start_button2.webp"
                    xpos 1300
                    ypos 70
                    action Start()

                imagebutton:
                    idle "gui/cargar_button1.webp"
                    hover "gui/cargar_button2.webp"
                    xpos 1450
                    ypos 90
                    action ShowMenu("load")

                imagebutton:
                    idle "gui/opciones1.webp"
                    hover "gui/opciones2.webp"
                    xpos 850
                    ypos 100
                    action ShowMenu("preferences")

                imagebutton:
                    idle "gui/acercade1.webp"
                    hover "gui/acercade2.webp"
                    xpos 1200
                    ypos -250
                    action ShowMenu("about")

                imagebutton:
                    idle "gui/salir1.webp"
                    hover "gui/salir2.webp"
                    xpos 10
                    ypos -500
                    action Quit(confirm=True)
                imagebutton:
                    idle Transform("gui/window_icon.webp", zoom=0.3)
                    xpos 1670
                    ypos -670
                    
                    action Show("menu_finales", transition=dissolve)

            # =========================
            # 📱 MÓVIL
            # =========================
            else:

                imagebutton:
                    idle "gui/start_button1_movil.webp"
                    hover "gui/start_button2_movil.webp"
                    xpos 1200
                    ypos 50
                    action Start()

                imagebutton:
                    idle "gui/cargar_button1_movil.webp"
                    hover "gui/cargar_button2_movil.webp"
                    xpos 1400
                    ypos 20
                    action ShowMenu("load")

                imagebutton:
                    idle "gui/opciones1_movil.webp"
                    hover "gui/opciones2_movil.webp"
                    xpos 800
                    ypos 10
                    action ShowMenu("preferences")

                imagebutton:
                    idle "gui/acercade1_movil.webp"
                    hover "gui/acercade2_movil.webp"
                    xpos 1130
                    ypos -350
                    action ShowMenu("about")

                imagebutton:
                    idle "gui/salir1_movil.webp"
                    hover "gui/salir2_movil.webp"
                    xpos 30
                    ypos -640
                    action Quit(confirm=True)
                imagebutton:
                    idle Transform("gui/window_icon.webp", zoom=0.3)
                    xpos 1670
                    ypos -790
                    
                    action Show("menu_finales", transition=dissolve)

        # BOTONES FUERA DEL MAIN MENU
        if not main_menu:

            textbutton _("Historial") action ShowMenu("history")
            textbutton _("Guardar") action ShowMenu("save")

            if _in_replay:
                textbutton _("Finaliza repetición") action EndReplay(confirm=True)
            else:
                textbutton _("Menú principal") action MainMenu()




style navigation_button is gui_button
style navigation_button_text is gui_button_text

style navigation_button:
    size_group "navigation"
    properties gui.button_properties("navigation_button")

style navigation_button_text:
    properties gui.text_properties("navigation_button")


## Pantalla del menú principal #################################################
##
## Usado para mostrar el menú principal cuando Ren'Py arranca.
##
## https://www.renpy.org/doc/html/screen_special.html#main-menu

screen main_menu():

    tag menu

    # 🔥 PONER EL VIDEO COMO FONDO REAL (no como add normal)
    if renpy.variant("small"):
        add Movie(play="movies/portada_movil.webm", loop=True) at truecenter
    else:
        add Movie(play="movies/portada.webm", loop=True) at truecenter

    frame:
        style "main_menu_frame"
        background None

    use navigation

    if gui.show_name:

        vbox:
            style "main_menu_vbox"

            text "[config.name!t]":
                style "main_menu_title"

            text "[config.version]":
                style "main_menu_version"


style main_menu_frame is empty
style main_menu_vbox is vbox
style main_menu_text is gui_text
style main_menu_title is main_menu_text
style main_menu_version is main_menu_text

style main_menu_frame:
    xsize 420
    yfill True

style main_menu_vbox:
    xalign 1.0
    xoffset -30
    xmaximum 1200
    yalign 1.0
    yoffset -30

style main_menu_text:
    properties gui.text_properties("main_menu", accent=True)

style main_menu_title:
    properties gui.text_properties("title")

style main_menu_version:
    properties gui.text_properties("version")


## Pantalla del menú del juego #################################################
##
## Esto distribuye la estructura de base del menú del juego. Es llamado con el
## título de la pantalla y presenta el fondo, el título y la navegación.
##
## El parámetro 'scroll' puede ser 'None', "viewport" o "vpgrid". Se usa esta
## pantalla con uno o más elementos, que son transcluídos (situados) en su
## interior.

screen game_menu(title, scroll=None, yinitial=0.0, spacing=0):

    style_prefix "game_menu"

    if main_menu:
        add gui.main_menu_background
    else:
        add gui.game_menu_background

    frame:
        style "game_menu_outer_frame"

        hbox:

            ## Reservar espacio para la sección de navegación.
            frame:
                style "game_menu_navigation_frame"

            frame:
                style "game_menu_content_frame"

                if scroll == "viewport":

                    viewport:
                        yinitial yinitial
                        scrollbars "vertical"
                        mousewheel True
                        draggable True
                        pagekeys True

                        side_yfill True

                        vbox:
                            spacing spacing

                            transclude

                elif scroll == "vpgrid":

                    vpgrid:
                        cols 1
                        yinitial yinitial

                        scrollbars "vertical"
                        mousewheel True
                        draggable True
                        pagekeys True

                        side_yfill True

                        spacing spacing

                        transclude

                else:

                    transclude

        use navigation

    textbutton "Volver":
        xpos 20
        ypos 950
        action Return()

    label title

    if main_menu:
        key "game_menu" action ShowMenu("main_menu")


style game_menu_outer_frame is empty
style game_menu_navigation_frame is empty
style game_menu_content_frame is empty
style game_menu_viewport is gui_viewport
style game_menu_side is gui_side
style game_menu_scrollbar is gui_vscrollbar

style game_menu_label is gui_label
style game_menu_label_text is gui_label_text

style return_button is navigation_button
style return_button_text is navigation_button_text

style game_menu_outer_frame:
    bottom_padding 45
    top_padding 180

    background "gui/overlay/game_menu.png"

style game_menu_navigation_frame:
    xsize 0
    yfill True
    background None

style game_menu_content_frame:
    left_margin 60
    right_margin 30
    top_margin 15

style game_menu_viewport:
    xsize 1380

style game_menu_vscrollbar:
    unscrollable gui.unscrollable

style game_menu_side:
    spacing 15

style game_menu_label:
    xpos 75
    ysize 180

style game_menu_label_text:
    size 75
    color gui.accent_color
    yalign 0.5

style return_button:
    xpos gui.navigation_xpos
    yalign 1.0
    yoffset -45


## Pantalla 'acerca de' ########################################################
##
## Esta pantalla da información sobre los créditos y el copyright del juego y de
## Ren'Py.
##
## No hay nada especial en esta pantalla y por tanto sirve también como ejemplo
## de cómo hacer una pantalla personalizada.

screen about():

    tag menu

    add gui.game_menu_background

    fixed:
        xfill True
        yfill True

        vbox:
            align (0.5, 0.5)
            spacing 30
            xmaximum 1000

            text _("Acerca del juego") size 60 xalign 0.5


            text _("Este videojuego fue desarrollado por el usuario Corew con fines recreativos y entretenimiento para la comunidad.") xalign 0.5 text_align 0.5 size 40

            text _("Los personajes utilizados no son de mi autoría y pertenecen al videojuego Cookie Run Kingdom: https://www.cookierun-kingdom.com/en/") xalign 0.5 text_align 0.5 size 40

            text _("Este proyecto es una creación independiente, sin afiliación ni respaldo oficial por parte de la empresa desarrolladora.") xalign 0.5 text_align 0.5 size 40

            text _("¡Puedes encontrarme cómo @C0r3w en TikTok! ;)") xalign 0.5 text_align 0.5 size 40

        textbutton _("Volver"):
            align (0.05, 0.95)
            action Return()


screen save():

    tag menu

    use file_slots(_("Guardar"))


screen load():

    tag menu

    use file_slots(_("Cargar"))


screen file_slots(title):

    default page_name_value = FilePageNameInputValue(pattern=_("Página {}"), auto=_("Grabación automática"), quick=_("Grabación rápida"))

    use game_menu(title):

        fixed:

            ## Esto asegura que 'input' recibe el evento 'enter' antes que otros
            ## botones.
            order_reverse True

            ## El nombre de la pagina, se puede editar haciendo clic en el
            ## botón.
            button:
                style "page_label"

                key_events True
                xalign 0.5
                action page_name_value.Toggle()

                input:
                    style "page_label_text"
                    value page_name_value

            ## La cuadrícula de huecos de guardado.
            grid gui.file_slot_cols gui.file_slot_rows:
                style_prefix "slot"

                xalign 0.5
                yalign 0.5

                spacing gui.slot_spacing

                for i in range(gui.file_slot_cols * gui.file_slot_rows):

                    $ slot = i + 1

                    button:
                        action FileAction(slot)

                        has vbox

                        add FileScreenshot(slot) xalign 0.5

                        text FileTime(slot, format=_("{#file_time}%A, %d de %B %Y, %H:%M"), empty=_("vacío")):
                            style "slot_time_text"

                        text FileSaveName(slot):
                            style "slot_name_text"

                        key "save_delete" action FileDelete(slot)

            ## Botones de acceso a otras páginas
            vbox:
                style_prefix "page"

                xalign 0.5
                yalign 1.0

                hbox:
                    xalign 0.5

                    spacing gui.page_spacing

                    textbutton _("<") action FilePagePrevious()
                    key "save_page_prev" action FilePagePrevious()

                    if config.has_autosave:
                        textbutton _("{#auto_page}A") action FilePage("auto")

                    if config.has_quicksave:
                        textbutton _("{#quick_page}R") action FilePage("quick")

                    ## range(1, 10) da los números del 1 al 9.
                    for page in range(1, 10):
                        textbutton "[page]" action FilePage(page)

                    textbutton _(">") action FilePageNext()
                    key "save_page_next" action FilePageNext()

                if config.has_sync:
                    if CurrentScreenName() == "save":
                        textbutton _("Subir Sync"):
                            action UploadSync()
                            xalign 0.5
                    else:
                        textbutton _("Descargar Sync"):
                            action DownloadSync()
                            xalign 0.5


style page_label is gui_label
style page_label_text is gui_label_text
style page_button is gui_button
style page_button_text is gui_button_text

style slot_button is gui_button
style slot_button_text is gui_button_text
style slot_time_text is slot_button_text
style slot_name_text is slot_button_text

style page_label:
    xpadding 75
    ypadding 5
    xalign 0.5

style page_label_text:
    textalign 0.5
    layout "subtitle"
    hover_color gui.hover_color

style page_button:
    properties gui.button_properties("page_button")

style page_button_text:
    properties gui.text_properties("page_button")

style slot_button:
    properties gui.button_properties("slot_button")

style slot_button_text:
    properties gui.text_properties("slot_button")


## Pantalla de preferencias ####################################################
##
## La pantalla de preferencias permite al jugador configurar el juego a su
## gusto.
##
## https://www.renpy.org/doc/html/screen_special.html#preferences

screen preferences():

    tag menu

    use game_menu(_("Opciones"), scroll="viewport"):

        vbox:

            hbox:
                box_wrap True

                if renpy.variant("pc") or renpy.variant("web"):

                    vbox:
                        style_prefix "radio"
                        label _("Pantalla")
                        textbutton _("Ventana") action Preference("display", "window")
                        textbutton _("Pantalla completa") action Preference("display", "fullscreen")

                vbox:
                    style_prefix "check"
                    label _("Saltar")
                    textbutton _("Texto no visto") action Preference("skip", "toggle")
                    textbutton _("Tras elecciones") action Preference("after choices", "toggle")
                    textbutton _("Transiciones") action InvertSelected(Preference("transitions", "toggle"))

                ## Aquí se pueden añadir 'vboxes' adicionales del tipo
                ## "radio_pref" o "check_pref" para nuevas preferencias.

            null height (4 * gui.pref_spacing)

            hbox:
                style_prefix "slider"
                box_wrap True

                vbox:

                    label _("Veloc. texto")

                    bar value Preference("text speed")

                    label _("Veloc. autoavance")

                    bar value Preference("auto-forward time")

                vbox:

                    if config.has_music:
                        label _("Volumen música")

                        hbox:
                            bar value Preference("music volume")

                    if config.has_sound:

                        label _("Volumen sonido")

                        hbox:
                            bar value Preference("sound volume")

                            if config.sample_sound:
                                textbutton _("Prueba") action Play("sound", config.sample_sound)


                    if config.has_voice:
                        label _("Volumen voz")

                        hbox:
                            bar value Preference("voice volume")

                            if config.sample_voice:
                                textbutton _("Prueba") action Play("voice", config.sample_voice)

                    if config.has_music or config.has_sound or config.has_voice:
                        null height gui.pref_spacing

                        textbutton _("Silenciar todo"):
                            action Preference("all mute", "toggle")
                            style "mute_all_button"


style pref_label is gui_label
style pref_label_text is gui_label_text
style pref_vbox is vbox

style radio_label is pref_label
style radio_label_text is pref_label_text
style radio_button is gui_button
style radio_button_text is gui_button_text
style radio_vbox is pref_vbox

style check_label is pref_label
style check_label_text is pref_label_text
style check_button is gui_button
style check_button_text is gui_button_text
style check_vbox is pref_vbox

style slider_label is pref_label
style slider_label_text is pref_label_text
style slider_slider is gui_slider
style slider_button is gui_button
style slider_button_text is gui_button_text
style slider_pref_vbox is pref_vbox

style mute_all_button is check_button
style mute_all_button_text is check_button_text

style pref_label:
    top_margin gui.pref_spacing
    bottom_margin 3

style pref_label_text:
    yalign 1.0

style pref_vbox:
    xsize 338

style radio_vbox:
    spacing gui.pref_button_spacing

style radio_button:
    properties gui.button_properties("radio_button")
    foreground "gui/button/radio_[prefix_]foreground.png"

style radio_button_text:
    properties gui.text_properties("radio_button")

style check_vbox:
    spacing gui.pref_button_spacing

style check_button:
    properties gui.button_properties("check_button")
    foreground "gui/button/check_[prefix_]foreground.png"

style check_button_text:
    properties gui.text_properties("check_button")

style slider_slider:
    xsize 525

style slider_button:
    properties gui.button_properties("slider_button")
    yalign 0.5
    left_margin 15

style slider_button_text:
    properties gui.text_properties("slider_button")

style slider_vbox:
    xsize 675


## Pantalla de historial #######################################################
##
## Esta pantalla presenta el historial de diálogo al jugador, almacenado en
## '_history_list'.
##
## https://www.renpy.org/doc/html/history.html

screen history():

    tag menu

    ## Evita la predicción de esta pantalla, que podría ser demasiado grande.
    predict False

    use game_menu(_("Historial"), scroll=("vpgrid" if gui.history_height else "viewport"), yinitial=1.0, spacing=gui.history_spacing):

        style_prefix "history"

        for h in _history_list:

            window:

                ## Esto distribuye los elementos apropiadamente si
                ## 'history_height' es 'None'.
                has fixed:
                    yfit True

                if h.who:

                    label h.who:
                        style "history_name"
                        substitute False

                        ## Toma el color del texto 'who' de 'Character', si ha
                        ## sido establecido.
                        if "color" in h.who_args:
                            text_color h.who_args["color"]

                $ what = renpy.filter_text_tags(h.what, allow=gui.history_allow_tags)
                text what:
                    substitute False

        if not _history_list:
            label _("El historial está vacío.")


## Esto determina qué etiquetas se permiten en la pantalla de historial.

define gui.history_allow_tags = { "alt", "noalt", "rt", "rb", "art" }


style history_window is empty

style history_name is gui_label
style history_name_text is gui_label_text
style history_text is gui_text

style history_label is gui_label
style history_label_text is gui_label_text

style history_window:
    xfill True
    ysize gui.history_height

style history_name:
    xpos gui.history_name_xpos
    xanchor gui.history_name_xalign
    ypos gui.history_name_ypos
    xsize gui.history_name_width

style history_name_text:
    min_width gui.history_name_width
    textalign gui.history_name_xalign

style history_text:
    xpos gui.history_text_xpos
    ypos gui.history_text_ypos
    xanchor gui.history_text_xalign
    xsize gui.history_text_width
    min_width gui.history_text_width
    textalign gui.history_text_xalign
    layout ("subtitle" if gui.history_text_xalign else "tex")

style history_label:
    xfill True

style history_label_text:
    xalign 0.5


## Pantalla de ayuda ###########################################################
##
## Una pantalla que da información sobre el uso del teclado y el ratón. Usa
## otras pantallas con el contenido de la ayuda ('keyboard_help', 'mouse_help',
## y 'gamepad_help').

screen help():

    tag menu

    default device = "keyboard"

    use game_menu(_("Ayuda"), scroll="viewport"):

        style_prefix "help"

        vbox:
            spacing 23

            hbox:

                textbutton _("Teclado") action SetScreenVariable("device", "keyboard")
                textbutton _("Ratón") action SetScreenVariable("device", "mouse")

                if GamepadExists():
                    textbutton _("Mando") action SetScreenVariable("device", "gamepad")

            if device == "keyboard":
                use keyboard_help
            elif device == "mouse":
                use mouse_help
            elif device == "gamepad":
                use gamepad_help


screen keyboard_help():

    hbox:
        label _("Intro")
        text _("Avanza el diálogo y activa la interfaz.")

    hbox:
        label _("Espacio")
        text _("Avanza el diálogo sin seleccionar opciones.")

    hbox:
        label _("Teclas de flecha")
        text _("Navega la interfaz.")

    hbox:
        label _("Escape")
        text _("Accede al menú del juego.")

    hbox:
        label _("Ctrl")
        text _("Salta el diálogo mientras se presiona.")

    hbox:
        label _("Tabulador")
        text _("Activa/desactiva el salto de diálogo.")

    hbox:
        label _("Av. pág.")
        text _("Retrocede al diálogo anterior.")

    hbox:
        label _("Re. pág.")
        text _("Avanza hacia el diálogo siguiente.")

    hbox:
        label "H"
        text _("Oculta la interfaz.")

    hbox:
        label "S"
        text _("Captura la pantalla.")

    hbox:
        label "V"
        text _("Activa/desactiva la asistencia por {a=https://www.renpy.org/l/voicing}voz-automática{/a}.")

    hbox:
        label "Shift+A"
        text _("Abre el menú de accesibilidad.")


screen mouse_help():

    hbox:
        label _("Clic izquierdo")
        text _("Avanza el diálogo y activa la interfaz.")

    hbox:
        label _("Clic medio")
        text _("Oculta la interfaz.")

    hbox:
        label _("Clic derecho")
        text _("Accede al menú del juego.")

    hbox:
        label _("Rueda del ratón arriba")
        text _("Retrocede al diálogo anterior.")

    hbox:
        label _("Rueda del ratón abajo")
        text _("Avanza hacia el diálogo siguiente.")


screen gamepad_help():

    hbox:
        label _("Gatillo derecho\nA/Botón inferior")
        text _("Avanza el diálogo y activa la interfaz.")

    hbox:
        label _("Gatillo izquierdo\nBotón sup. frontal izq.")
        text _("Retrocede al diálogo anterior.")

    hbox:
        label _("Botón sup. frontal der.")
        text _("Avanza hacia el diálogo siguiente.")

    hbox:
        label _("D-Pad, Sticks")
        text _("Navega la interfaz.")

    hbox:
        label _("Inicio, Guía, B/Botón Derecho")
        text _("Accede al menú del juego.")

    hbox:
        label _("Y/Botón superior")
        text _("Oculta la interfaz.")

    textbutton _("Calibrar") action GamepadCalibrate()


style help_button is gui_button
style help_button_text is gui_button_text
style help_label is gui_label
style help_label_text is gui_label_text
style help_text is gui_text

style help_button:
    properties gui.button_properties("help_button")
    xmargin 12

style help_button_text:
    properties gui.text_properties("help_button")

style help_label:
    xsize 375
    right_padding 30

style help_label_text:
    size gui.text_size
    xalign 1.0
    textalign 1.0



################################################################################
## Pantallas adicionales
################################################################################


## Pantalla de confirmación ####################################################
##
## Ren'Py llama la pantalla de confirmación para presentar al jugador preguntas
## de sí o no.
##
## https://www.renpy.org/doc/html/screen_special.html#confirm

screen confirm(message, yes_action, no_action):

    ## Asegura que otras pantallas no reciban entrada mientras se muestra esta
    ## pantalla.
    modal True

    zorder 200

    style_prefix "confirm"

    add "gui/overlay/confirm.png"

    frame:

        vbox:
            xalign .5
            yalign .5
            spacing 45

            label _(message):
                style "confirm_prompt"
                xalign 0.5

            hbox:
                xalign 0.5
                spacing 150

                textbutton _("Sí") action yes_action
                textbutton _("No") action no_action

    ## Clic derecho o escape responden "no".
    key "game_menu" action no_action


style confirm_frame is gui_frame
style confirm_prompt is gui_prompt
style confirm_prompt_text is gui_prompt_text
style confirm_button is gui_medium_button
style confirm_button_text is gui_medium_button_text

style confirm_frame:
    background Frame([ "gui/confirm_frame.webp", "gui/frame.webp"], gui.confirm_frame_borders, tile=gui.frame_tile)
    padding gui.confirm_frame_borders.padding
    xalign .5
    yalign .5

style confirm_prompt_text:
    textalign 0.5
    layout "subtitle"

style confirm_button:
    properties gui.button_properties("confirm_button")

style confirm_button_text:
    properties gui.text_properties("confirm_button")


## Pantalla del indicador de salto #############################################
##
## La pantalla de indicador de salto se muestra para indicar que se está
## realizando el salto.
##
## https://www.renpy.org/doc/html/screen_special.html#skip-indicator

screen skip_indicator():

    zorder 100
    style_prefix "skip"

    frame:

        hbox:
            spacing 9

            text _("Saltando")

            text "▸" at delayed_blink(0.0, 1.0) style "skip_triangle"
            text "▸" at delayed_blink(0.2, 1.0) style "skip_triangle"
            text "▸" at delayed_blink(0.4, 1.0) style "skip_triangle"


## Esta transformación provoca el parpadeo de las flechas una tras otra.
transform delayed_blink(delay, cycle):
    alpha .5

    pause delay

    block:
        linear .2 alpha 1.0
        pause .2
        linear .2 alpha 0.5
        pause (cycle - .4)
        repeat


style skip_frame is empty
style skip_text is gui_text
style skip_triangle is skip_text

style skip_frame:
    ypos gui.skip_ypos
    background Frame("gui/skip.webp", gui.skip_frame_borders, tile=gui.frame_tile)
    padding gui.skip_frame_borders.padding

style skip_text:
    size gui.notify_text_size

style skip_triangle:
    ## Es necesario usar un tipo de letra que contenga el glifo BLACK RIGHT-
    ## POINTING SMALL TRIANGLE.
    font "DejaVuSans.ttf"


## Pantalla de notificación ####################################################
##
## La pantalla de notificación muestra al jugador un mensaje. (Por ejemplo, con
## un guardado rápido o una captura de pantalla.)
##
## https://www.renpy.org/doc/html/screen_special.html#notify-screen

screen notify(message):

    zorder 100
    style_prefix "notify"

    frame at notify_appear:
        text "[message!tq]"

    timer 3.25 action Hide('notify')


transform notify_appear:
    on show:
        alpha 0
        linear .25 alpha 1.0
    on hide:
        linear .5 alpha 0.0


style notify_frame is empty
style notify_text is gui_text

style notify_frame:
    ypos gui.notify_ypos

    background Frame("gui/notify.png", gui.notify_frame_borders, tile=gui.frame_tile)
    padding gui.notify_frame_borders.padding

style notify_text:
    properties gui.text_properties("notify")


## Pantalla NVL ################################################################
##
## Esta pantalla se usa para el diálogo y los menús en modo NVL.
##
## https://www.renpy.org/doc/html/screen_special.html#nvl


screen nvl(dialogue, items=None):

    window:
        style "nvl_window"

        has vbox:
            spacing gui.nvl_spacing

        ## Presenta el diálogo en una 'vpgrid' o una 'vbox'.
        if gui.nvl_height:

            vpgrid:
                cols 1
                yinitial 1.0

                use nvl_dialogue(dialogue)

        else:

            use nvl_dialogue(dialogue)

        ## Presenta el menú, si lo hay. El menú puede ser presentado
        ## incorrectamente si 'config.narrator_menu' está ajustado a 'True'.
        for i in items:

            textbutton i.caption:
                action i.action
                style "nvl_button"

    add SideImage() xalign 0.0 yalign 1.0


screen nvl_dialogue(dialogue):

    for d in dialogue:

        window:
            id d.window_id

            fixed:
                yfit gui.nvl_height is None

                if d.who is not None:

                    text d.who:
                        id d.who_id

                text d.what:
                    id d.what_id


## Esto controla el número máximo de entradas en modo NVL que pueden ser
## mostradas de una vez.
define config.nvl_list_length = gui.nvl_list_length

style nvl_window is default
style nvl_entry is default

style nvl_label is say_label
style nvl_dialogue is say_dialogue

style nvl_button is button
style nvl_button_text is button_text

style nvl_window:
    xfill True
    yfill True

    background "gui/nvl.png"
    padding gui.nvl_borders.padding

style nvl_entry:
    xfill True
    ysize gui.nvl_height

style nvl_label:
    xpos gui.nvl_name_xpos
    xanchor gui.nvl_name_xalign
    ypos gui.nvl_name_ypos
    yanchor 0.0
    xsize gui.nvl_name_width
    min_width gui.nvl_name_width
    textalign gui.nvl_name_xalign

style nvl_dialogue:
    xpos gui.nvl_text_xpos
    xanchor gui.nvl_text_xalign
    ypos gui.nvl_text_ypos
    xsize gui.nvl_text_width
    min_width gui.nvl_text_width
    textalign gui.nvl_text_xalign
    layout ("subtitle" if gui.nvl_text_xalign else "tex")

style nvl_thought:
    xpos gui.nvl_thought_xpos
    xanchor gui.nvl_thought_xalign
    ypos gui.nvl_thought_ypos
    xsize gui.nvl_thought_width
    min_width gui.nvl_thought_width
    textalign gui.nvl_thought_xalign
    layout ("subtitle" if gui.nvl_text_xalign else "tex")

style nvl_button:
    properties gui.button_properties("nvl_button")
    xpos gui.nvl_button_xpos
    xanchor gui.nvl_button_xalign

style nvl_button_text:
    properties gui.text_properties("nvl_button")


## Pantalla de globos ##########################################################
##
## La pantalla de burbujas se utiliza para mostrar el diálogo al jugador cuando
## se utilizan burbujas de diálogo. La pantalla de burbujas toma los mismos
## parámetros que la pantalla "say", debe crear un visualizable con el id de
## "what", y puede crear visualizables con los ids "namebox", "who", y "window".
##
## https://www.renpy.org/doc/html/bubble.html#bubble-screen

screen bubble(who, what):
    style_prefix "bubble"

    window:
        id "window"

        if who is not None:

            window:
                id "namebox"
                style "bubble_namebox"

                text who:
                    id "who"

        text what:
            id "what"

        default ctc = None
        showif ctc:
            add ctc

style bubble_window is empty
style bubble_namebox is empty
style bubble_who is default
style bubble_what is default

style bubble_window:
    xpadding 30
    top_padding 5
    bottom_padding 5

style bubble_namebox:
    xalign 0.5

style bubble_who:
    xalign 0.5
    textalign 0.5
    color "#000"

style bubble_what:
    align (0.5, 0.5)
    text_align 0.5
    layout "subtitle"
    color "#000"

define bubble.frame = Frame("gui/bubble.png", 55, 55, 55, 95)
define bubble.thoughtframe = Frame("gui/thoughtbubble.png", 55, 55, 55, 55)

define bubble.properties = {
    "bottom_left" : {
        "window_background" : Transform(bubble.frame, xzoom=1, yzoom=1),
        "window_bottom_padding" : 27,
    },

    "bottom_right" : {
        "window_background" : Transform(bubble.frame, xzoom=-1, yzoom=1),
        "window_bottom_padding" : 27,
    },

    "top_left" : {
        "window_background" : Transform(bubble.frame, xzoom=1, yzoom=-1),
        "window_top_padding" : 27,
    },

    "top_right" : {
        "window_background" : Transform(bubble.frame, xzoom=-1, yzoom=-1),
        "window_top_padding" : 27,
    },

    "thought" : {
        "window_background" : bubble.thoughtframe,
    }
}

define bubble.expand_area = {
    "bottom_left" : (0, 0, 0, 22),
    "bottom_right" : (0, 0, 0, 22),
    "top_left" : (0, 22, 0, 0),
    "top_right" : (0, 22, 0, 0),
    "thought" : (0, 0, 0, 0),
}



################################################################################
## Variantes móviles
################################################################################

style pref_vbox:
    variant "medium"
    xsize 675

## Ya que puede carecer de ratón, se reempleza el menú rápido con una versión
## con menos botones y más grandes, más fáciles de tocar.
screen quick_menu():
    variant "touch"

    zorder 100

    if quick_menu:

        hbox:
            style "quick_menu"
            style_prefix "quick"

            textbutton _("Atrás") action Rollback()
            textbutton _("Saltar") action Skip() alternate Skip(fast=True, confirm=True)
            textbutton _("Auto") action Preference("auto-forward", "toggle")
            textbutton _("Menú") action ShowMenu()


style window:
    variant "small"
    background "gui/phone/textbox.png"

style radio_button:
    variant "small"
    foreground "gui/phone/button/radio_[prefix_]foreground.png"

style check_button:
    variant "small"
    foreground "gui/phone/button/check_[prefix_]foreground.png"

style nvl_window:
    variant "small"
    background "gui/phone/nvl.png"

style main_menu_frame:
    variant "small"
    background "gui/phone/overlay/main_menu.png"

style game_menu_outer_frame:
    variant "small"
    background "gui/phone/overlay/game_menu.png"

style game_menu_navigation_frame:
    xsize 440
    ysize 200

style game_menu_content_frame:
    variant "small"
    top_margin 0

style game_menu_viewport:
    variant "small"
    xsize 1305

style pref_vbox:
    variant "small"
    xsize 600

style bar:
    variant "small"
    ysize gui.bar_size
    left_bar Frame("gui/phone/bar/left.png", gui.bar_borders, tile=gui.bar_tile)
    right_bar Frame("gui/phone/bar/right.png", gui.bar_borders, tile=gui.bar_tile)

style vbar:
    variant "small"
    xsize gui.bar_size
    top_bar Frame("gui/phone/bar/top.png", gui.vbar_borders, tile=gui.bar_tile)
    bottom_bar Frame("gui/phone/bar/bottom.png", gui.vbar_borders, tile=gui.bar_tile)

style scrollbar:
    variant "small"
    ysize gui.scrollbar_size
    base_bar Frame("gui/phone/scrollbar/horizontal_[prefix_]bar.png", gui.scrollbar_borders, tile=gui.scrollbar_tile)
    thumb Frame("gui/phone/scrollbar/horizontal_[prefix_]thumb.png", gui.scrollbar_borders, tile=gui.scrollbar_tile)

style vscrollbar:
    variant "small"
    xsize gui.scrollbar_size
    base_bar Frame("gui/phone/scrollbar/vertical_[prefix_]bar.png", gui.vscrollbar_borders, tile=gui.scrollbar_tile)
    thumb Frame("gui/phone/scrollbar/vertical_[prefix_]thumb.png", gui.vscrollbar_borders, tile=gui.scrollbar_tile)

style slider:
    variant "small"
    ysize gui.slider_size
    base_bar Frame("gui/phone/slider/horizontal_[prefix_]bar.png", gui.slider_borders, tile=gui.slider_tile)
    thumb "gui/phone/slider/horizontal_[prefix_]thumb.png"

style vslider:
    variant "small"
    xsize gui.slider_size
    base_bar Frame("gui/phone/slider/vertical_[prefix_]bar.png", gui.vslider_borders, tile=gui.slider_tile)
    thumb "gui/phone/slider/vertical_[prefix_]thumb.png"

style slider_vbox:
    variant "small"
    xsize None

style slider:
    variant "small"
    thumb Transform("gui/phone/slider/horizontal_[prefix_]thumb.png", zoom=0.2)


# =========================
# MINI MENÚ DE MISIONES
# =========================














screen menu_finales():
    tag menu
    add "gui/menu_finales.webp" 
    
    # Tu botón para cerrar el menú
    imagebutton:
        idle Transform("gui/window_icon.webp", zoom=0.3)
        xpos 1730 ypos 915
        action Return()

    # PV
    if "pv_1" in persistent.finales:
        imagebutton:
            idle Transform("gui/extras/pv_1.webp")
            xpos 407 ypos 85
            action Show("pv_1", transition=dissolve)



    if "pv_2" in persistent.finales:
        imagebutton:
            idle Transform("gui/extras/pv_2.webp") 
            xpos 710 ypos 85
            action Show("pv_2", transition=dissolve)

    if "pv_3" in persistent.finales:
        imagebutton:
            idle Transform("gui/extras/pv_3.webp")
            xpos 1010 ypos 85
            action Show("pv_3", transition=dissolve)



    #SM
    if "sm_1" in persistent.finales:
        imagebutton:
            idle Transform("gui/extras/sm_1.webp")
            xpos 380 ypos 466
            action Show("sm_1", transition=dissolve)

    if "sm_2" in persistent.finales:
        imagebutton:
            idle Transform("gui/extras/sm_2.webp") 
            xpos 685 ypos 466
            action Show("sm_2", transition=dissolve)

    if "sm_3" in persistent.finales:
        imagebutton:
            idle Transform("gui/extras/sm_3.webp")
            xpos 985 ypos 468
            action Show("sm_3", transition=dissolve)




    
    #POLI
    if "poli_1" in persistent.finales:
        imagebutton:
            idle Transform("gui/extras/poli_1.webp")
            xpos 400 ypos 743
            action Show("poli_1", transition=dissolve)

    if "poli_2" in persistent.finales:
        imagebutton:
            idle Transform("gui/extras/poli_2.webp") 
            xpos 698 ypos 742
            action Show("poli_2", transition=dissolve)

    if "poli_3" in persistent.finales:
        imagebutton:
            idle Transform("gui/extras/poli_3.webp") 
            xpos 999 ypos 742
            action Show("poli_3", transition=dissolve)

    if "poli_4" in persistent.finales:
        imagebutton:
            idle Transform("gui/extras/poli_4.webp")
            xpos 1298 ypos 742
            action Show("poli_4", transition=dissolve)



########################################################################################################################################################################################




default pv_1 = [
    "images/pv/pv_love_f.webp",
    "images/pv/pv_love_m.webp",
    "images/pv/pv_love_f_a.webp"
]

default pv_1_index = 0

screen pv_1():
    tag menu

    add pv_1[pv_1_index]

    imagebutton:
        idle "gui/finales.webp"
        xpos 10 ypos 10
        action If(
            pv_1_index < len(pv_1) - 1,
            [SetVariable("pv_1_index", pv_1_index + 1), With(dissolve)],
            [SetVariable("pv_1_index", 0), Show("menu_finales"), With(dissolve)]
        )




default pv_2 = [
    "images/pv/pv_picante_a.webp",
    "images/pv/pv_picante_b.webp",
    "images/pv/pv_picante_c.webp",
    "images/pv/pv_picante_d.webp",
    "images/pv/pv_picante_e.webp",
    "images/pv/pv_picante_h_a.webp",
    "images/pv/pv_picante_m_a.webp"

]

default pv_2_index = 0

screen pv_2():
    tag menu

    add pv_2[pv_2_index]

    imagebutton:
        idle "gui/finales.webp"
        xpos 10 ypos 10
        action If(
            pv_2_index < len(pv_2) - 1,
            [SetVariable("pv_2_index", pv_2_index + 1), With(dissolve)],
            [SetVariable("pv_2_index", 0), Show("menu_finales"), With(dissolve)]
        )










default pv_3 = [
    "images/pv/solas_pv_a.webp",
    "images/pv/solas_pv_b.webp",
    "images/pv/solas_pv_c.webp",
    "images/pv/solas_pv_d.webp",
    "images/pv/solas_pv_e.webp",
    "images/pv/solas_pv_f.webp",
    "images/pv/solas_pv_g.webp",
    "images/pv/solas_pv_h.webp",
    "images/pv/solas_pv_i.webp",
    "images/pv/solas_pv_abrazo_f_a.webp",
    "images/pv/solas_pv_abrazo_m_a.webp",
    "images/pv/solas_pv_abrazo_m_b.webp",
    "images/pv/solas_pv_abrazo_f_b.webp"

]

default pv_3_index = 0

screen pv_3():
    tag menu

    add pv_3[pv_3_index]

    imagebutton:
        idle "gui/finales.webp"
        xpos 10 ypos 10
        action If(
            pv_3_index < len(pv_3) - 1,
            [SetVariable("pv_3_index", pv_3_index + 1), With(dissolve)],
            [SetVariable("pv_3_index", 0), Show("menu_finales"), With(dissolve)]
        )








default sm_1 = [
    "images/sm/nervios_a.webp",
    "images/sm/nervios_c.webp",
    "images/sm/nervios_b.webp",
    "images/sm/confesion_f_a.webp",
    "images/sm/confesion_f_b.webp",
    "images/sm/confesion_f_c.webp",
    "images/sm/confesion_f_d.webp",
    "images/sm/confesion_m_a.webp",
    "images/sm/confesion_m_b.webp",
    "images/sm/confesion_m_c.webp",
    "images/sm/confesion_m_d.webp",
    "images/sm/jardin_sm_a.webp",
    "images/sm/jardin_sm_b.webp",
    "images/sm/jardin_sm_c.webp",
    "images/sm/jardin_sm_d.webp",
    "images/sm/rosa_a.webp",
    "images/sm/rosa_b.webp",
    "images/sm/rosa_c.webp"

]
default sm_1_index = 0

screen sm_1():
    tag menu

    add sm_1[sm_1_index]

    imagebutton:
        idle "gui/finales.webp"
        xpos 10 ypos 10
        action If(
            sm_1_index < len(sm_1) - 1,
            [SetVariable("sm_1_index", sm_1_index + 1), With(dissolve)],
            [SetVariable("sm_1_index", 0), Show("menu_finales"), With(dissolve)]
        )


default sm_2 = [
    "images/sm/armario_a.webp",
    "images/sm/armario_b.webp",
    "images/sm/armario_c.webp",
    "images/sm/armario_d.webp",
    "images/sm/armario_e.webp",
    "images/sm/cintura_f.webp",
    "images/sm/cintura_m.webp",
    "images/sm/armario_f.webp",
    "images/sm/morder_f.webp",
    "images/sm/morder_m.webp",
    "images/sm/armario_g.webp",    
    "images/sm/lamer_f.webp",
    "images/sm/lamer_m.webp",
    "images/sm/armario_h.webp"

]
default sm_2_index = 0

screen sm_2():
    tag menu

    add sm_2[sm_2_index]

    imagebutton:
        idle "gui/finales.webp"
        xpos 10 ypos 10
        action If(
            sm_2_index < len(sm_2) - 1,
            [SetVariable("sm_2_index", sm_2_index + 1), With(dissolve)],
            [SetVariable("sm_2_index", 0), Show("menu_finales"), With(dissolve)]
        )



default sm_3 = [
        "images/sm/solas_sm_a.webp",
        "images/sm/solas_sm_b.webp",
        "images/sm/solas_sm_c.webp",
        "images/sm/solas_sm_d.webp",
        "images/sm/solas_sm_e.webp",
        "images/sm/solas_sm_mano_f_a.webp",
        "images/sm/solas_sm_mano_f_b.webp",
        "images/sm/solas_sm_mano_m_a.webp",
        "images/sm/solas_sm_mano_m_b.webp"


]
default sm_3_index = 0

screen sm_3():
    tag menu

    add sm_3[sm_3_index]

    imagebutton:
        idle "gui/finales.webp"
        xpos 10 ypos 10
        action If(
            sm_3_index < len(sm_3) - 1,
            [SetVariable("sm_3_index", sm_3_index + 1), With(dissolve)],
            [SetVariable("sm_3_index", 0), Show("menu_finales"), With(dissolve)]
        )










default poli_1 = [
    "images/poli/poli_f.webp",
    "images/poli/poli_m.webp"


]
default poli_1_index = 0

screen poli_1():
    tag menu

    add poli_1[poli_1_index]

    imagebutton:
        idle "gui/finales.webp"
        xpos 10 ypos 10
        action If(
            poli_1_index < len(poli_1) - 1,
            [SetVariable("poli_1_index", poli_1_index + 1), With(dissolve)],
            [SetVariable("poli_1_index", 0), Show("menu_finales"), With(dissolve)]
        )










default poli_2 = [
    "images/poli/reto_a.webp",
    "images/poli/reto_b.webp",
    "images/poli/reto_c.webp",
    "images/poli/reto_d.webp",
    "images/poli/ropa_pv_a.webp",
    "images/poli/ropa_pv_b.webp",
    "images/poli/ropa_pv_c.webp",
    "images/poli/ropa_pv_d.webp",
    "images/poli/ropa_sm_a.webp",
    "images/poli/ropa_sm_b.webp",
    "images/poli/ropa_f.webp",
    "images/poli/ropa_m.webp",
    "images/poli/almohada_f.webp",
    "images/poli/almohada_m.webp",
    "images/poli/pastelazo_f.webp",
    "images/poli/pastelazo_m.webp",
    "images/poli/pv_sm_final.webp"


]
default poli_2_index = 0

screen poli_2():
    tag menu

    add poli_2[poli_2_index]

    imagebutton:
        idle "gui/finales.webp"
        xpos 10 ypos 10
        action If(
            poli_2_index < len(poli_2) - 1,
            [SetVariable("poli_2_index", poli_2_index + 1), With(dissolve)],
            [SetVariable("poli_2_index", 0), Show("menu_finales"), With(dissolve)]
        )




default poli_3 = [
    "images/poli/solas_f.webp",  
    "images/poli/solas_e.webp",      
    "images/poli/solas_a.webp",
    "images/poli/solas_d.webp",  
    "images/poli/solas_b.webp",
    "images/poli/solas_c.webp",
    "images/poli/solas_g.webp",
    "images/poli/solas_h.webp"


]
default poli_3_index = 0

screen poli_3():
    tag menu

    add poli_3[poli_3_index]

    imagebutton:
        idle "gui/finales.webp"
        xpos 10 ypos 10
        action If(
            poli_3_index < len(poli_3) - 1,
            [SetVariable("poli_3_index", poli_3_index + 1), With(dissolve)],
            [SetVariable("poli_3_index", 0), Show("menu_finales"), With(dissolve)]
        )




default poli_4 = [
    "images/poli/vr_sm_b.webp",
    "images/poli/vr_sm_a.webp",
    "images/poli/vr_sm_c.webp",
    "images/poli/vr_pv_a.webp",
    "images/poli/vr_pv_b.webp",
    "images/poli/vr_pv_c.webp",
    "images/poli/vr_pv_d.webp",
    "images/poli/sm_pv.webp",
    "images/poli/final_f_a.webp",
    "images/poli/final_m_a.webp",
    "images/poli/final_f_b.webp",
    "images/poli/final_m_b.webp"



]
default poli_4_index = 0

screen poli_4():
    tag menu

    add poli_4[poli_4_index]

    imagebutton:
        idle "gui/finales.webp"
        xpos 10 ypos 10
        action If(
            poli_4_index < len(poli_4) - 1,
            [SetVariable("poli_4_index", poli_4_index + 1), With(dissolve)],
            [SetVariable("poli_4_index", 0), Show("menu_finales"), With(dissolve)]
        )

