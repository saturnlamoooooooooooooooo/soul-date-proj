

# =========================
# AJUSTE GLOBAL DEL WINDOW
# =========================

style window:
    xalign 0
    yalign 0
    xmargin 0
    ymargin 0
    padding (0, 0)

style say_dialogue:
    xpos 0.10
    ypos 880
    xsize 0.80

style say_label:
    xpos 135
    ypos 690
    font "fonts/date.ttf"
    size 120
    color "#3d6a3d"
    outlines [(4, "#293a1f", 0, 0)]

# =========================
# ESTILOS DE CUADROS PERSONALIZADOS
# =========================

style window_pov is window:
    background Transform("gui/texbox/pov.webp",
        xsize=config.screen_width,
        ysize=config.screen_height)

style window_SM is window:
    background Transform("gui/texbox/SM.webp",
        xsize=config.screen_width,
        ysize=config.screen_height)

style window_SMsinnombre is window:
    background Transform("gui/texbox/SMsinnombre.webp",
        xsize=config.screen_width,
        ysize=config.screen_height)

style window_PV is window:
    background Transform("gui/texbox/PV.webp",
        xsize=config.screen_width,
        ysize=config.screen_height)

style window_PVsinnombre is window:
    background Transform("gui/texbox/PVsinnombre.webp",
        xsize=config.screen_width,
        ysize=config.screen_height)

style window_GV is window:
    background Transform("gui/texbox/GV.webp",
        xsize=config.screen_width,
        ysize=config.screen_height)

style window_GVsinnombre is window:
    background Transform("gui/texbox/GVsinnombre.webp",
        xsize=config.screen_width,
        ysize=config.screen_height)

style window_bruja is window:
    background Transform("gui/texbox/bruja.webp",
        xsize=config.screen_width,
        ysize=config.screen_height)

style window_msg is window:
    background Transform("gui/texbox/msg.webp",
        xsize=config.screen_width,
        ysize=config.screen_height)

style window_povv is window:
    background Transform("gui/texbox/povv.webp",
        xsize=config.screen_width,
        ysize=config.screen_height)

style window_corew is window:
    background Transform("gui/texbox/corew.webp",
        xsize=config.screen_width,
        ysize=config.screen_height)
