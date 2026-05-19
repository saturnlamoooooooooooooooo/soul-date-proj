

init python:

    import random

    class ShakeChar(renpy.Displayable):

        def __init__(self, char, intensity=1.0):
            super().__init__()
            self.char = Text(char, color="#580000")  
            self.intensity = intensity

        def render(self, width, height, st, at):

            render = renpy.render(self.char, width, height, st, at)

            dx = random.uniform(-self.intensity, self.intensity)
            dy = random.uniform(-self.intensity, self.intensity)

            rv = renpy.Render(render.width, render.height)
            rv.blit(render, (dx, dy))

            renpy.redraw(self, 0)

            return rv


    def sc_tag(tag, argument, contents):

        intensity = float(argument) if argument else 1.0
        result = []

        for kind, text in contents:

            if kind == renpy.TEXT_TEXT:

                for char in text:
                    result.append((
                        renpy.TEXT_DISPLAYABLE,
                        ShakeChar(char, intensity)
                    ))

            else:
                result.append((kind, text))

        return result


    config.custom_text_tags["sc"] = sc_tag










init python:

    import math

    class WaveChar(renpy.Displayable):

        def __init__(self, char, amplitude=5.0, speed=2.0, index=0, size=30, color="#ffffff"):
            super().__init__()
            self.char = Text(char, size=size, color=color)
            self.amplitude = amplitude
            self.speed = speed
            self.index = index

        def render(self, width, height, st, at):

            render = renpy.render(self.char, width, height, st, at)

            # 🌊 efecto onda tipo montañita
            y = math.sin(st * self.speed + self.index * 0.5) * self.amplitude

            rv = renpy.Render(render.width, render.height)
            rv.blit(render, (0, y))

            renpy.redraw(self, 0)

            return rv


    def wave_tag(tag, argument, contents):

        amplitude = 5.0
        size = 30
        color = "#ffffff"
        speed = 2.0

        # 👇 leer argumentos: amplitud,tamaño,color
        if argument:
            args = argument.split(",")

            if len(args) > 0:
                try:
                    amplitude = float(args[0])
                except:
                    pass

            if len(args) > 1:
                try:
                    size = int(args[1])
                except:
                    pass

            if len(args) > 2:
                color = args[2]

        result = []
        index = 0

        for kind, text in contents:

            if kind == renpy.TEXT_TEXT:

                for char in text:
                    result.append((
                        renpy.TEXT_DISPLAYABLE,
                        WaveChar(char, amplitude, speed, index, size, color)
                    ))
                    index += 1

            else:
                result.append((kind, text))

        return result


    config.custom_text_tags["wave"] = wave_tag