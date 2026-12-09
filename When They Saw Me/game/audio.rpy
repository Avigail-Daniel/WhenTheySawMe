## This script sets up audio functionality

init python:
    ## Register music channels for crossfades
    renpy.music.register_channel("music2", mixer="music", loop=True, stop_on_mute=True)
    renpy.music.register_channel("stem1", mixer="music", loop=True, stop_on_mute=True)
    renpy.music.register_channel("stem2", mixer="music", loop=True, stop_on_mute=True)
    renpy.music.register_channel("stem3", mixer="music", loop=True, stop_on_mute=True)

    typing_active = False

    def blip_interval():
        cps = preferences.text_cps
        if cps <= 0:
            return None
        return max(0.03, min(0.12, 2.0 / cps))

    ## Define a typewriter sound callback for text display events
    def typewriter_callback(event, interact=True, **kwargs):
        global typing_active
        if not interact:
            return

        if event == "show":
            typing_active = preferences.text_cps > 0
        elif event in ("slow_done", "end"):
            typing_active = False

    config.all_character_callbacks.append(typewriter_callback)
    config.overlay_screens.append("typing_ticker")

screen typing_ticker():
    $ interval = blip_interval()
    if typing_active and interval:
        timer interval repeat True action Play("audio", "audio/sfx/sfx_Typewriter.ogg")
