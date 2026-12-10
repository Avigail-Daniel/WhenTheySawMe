label scenario_2b:

    stop music fadeout 2.0

    $ renpy.music.set_volume(1.0, delay=0.0, channel="stem1")
    $ renpy.music.set_volume(0.0, delay=0.0, channel="stem2")
    $ renpy.music.set_volume(0.0, delay=0.0, channel="stem3")

    $ renpy.music.play("audio/stem/stem_LoveLife.ogg", channel="stem1", loop=True, fadein=2.0, synchro_start=True)
    $ renpy.music.play("audio/stem/stem_InTheAir.ogg", channel="stem2", loop=True, synchro_start=True)
    $ renpy.music.play("audio/stem/stem_AllSmiles.ogg", channel="stem3", loop=True, synchro_start=True)
    
    scene bg Lounge at center
    with fade

    "After your meal, you and Robert decide now’s the best time to explore the college proper more."
    "While doing so, he kind of looks a little downtrodden."

    Logan "Hey, are you feeling alright?"

    show robert Disapointed at characterCentered
    with dissolve
    Rob "Yeah... my older sister got engaged last night and it seems like I’m the last single person in my family."

    Logan "Ah. That’s-"

    Rob "I’m the only one left in my family who has no love in their life."

    Logan "{i}What did I accidentally walk into?{\i}"

    show robert Embarassed
    Rob "I can’t seem to find a girl who’d be remotely interested in me."

    "Robert swiftly swivels his head towards you."

    show robert Disbelief
    Rob "I mean, would you date me, Logan?"


    menu:
        Logan "{i}...What?{\i}"
        
        "Never...":
            $ renpy.music.set_volume(1.0, delay=2.0, channel="stem2")
            jump never_date

        "Say nothing.":
            jump say_nothing

        "Maybe at another point...":
            $ renpy.music.set_volume(1.0, delay=2.0, channel="stem3")
            jump another_point


label never_date:

    Logan "Nope, not at all."

    show robert Disapointed
    Rob "Oh…"

    Logan "I MEAN– you’re more friend material to me than anything."

    Rob "Alright…"
    
    "It becomes slightly awkward after that, but you continue discussing Robert’s sister’s engagement."
    "Robert seems slightly distant, but he’s not bad."

    jump end_2b



label say_nothing:

    "Robert looks at you, as you refuse to answer. Then, he seems to realize what he’s said."

    show robert Embarassed
    Rob "Oh shoot, not, like, would you date me, y’know?"
    
    Logan "Sure?"
    
    Rob "I mean, like, do you think I could date someone, like – would someone find me dateable, not necessarily you. Just – I mean…"
    
    Logan "Ah, I get it."
    
    show robert WoaWoaWoa
    Rob "YEAh you know like– if I asked someone in the future, would I – I mean could – I – you –"
    
    Rob "...I’m just gonna stop."
    
    "He blushes, before abruptly changing the subject. You go along with it, seeing how embarrassed he seems to be."

    jump end_2b


label another_point:

    Logan "We don’t know each other very well, so not right now…"

    show robert Negotiation
    Rob "But you think you could date me?"

    Logan "Maybe if we’d known each other longer."
    
    show robert ThumbsUp
    "Robert looks excited, nodding along with what you say. The mood seems lifted, but he continues to glance at you."

    jump end_2b

label end_2b:

    hide robert 
    with dissolve

    "You and Robert continue exploring the college. Robert glances at you occasionally and opens his 
    mouth as if to ask something, but seems to think better of it and nothing comes of it."

    "He seems to understand that the conversation made you slightly uncomfortable."

    jump scenario_3a