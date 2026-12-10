label scenario_1_5a:
    scene bg Quad2 at center
    with fade

    "After the experience with Robert, you also realize that you’re not ok with Gavyn calling you \"[gavyn_nickname]\"."

    "Once you and Robert return to the group, you motion for Gavyn to step away from the group and he eagerly follows you."

    show gavyn SlightHappy at characterCentered
    with dissolve
    Gavyn "Hi [gavyn_nickname]! I just heard about a snack shop on campus, you wanna go check it out?"

    # If the player chose the ‘There’s not much I can do…’ option
    # Gavyn #I’m kinda hungry and after I wasted my money the other day, I’m eager to check it out."
    # He looks at your face, as it’s filled with mixed emotions.
    # Gavyn "I know it wasn’t your fault, but I wished you had helped a little." (20_Ref_Gavyn_NotQuiteMyTempo)

    Logan "{i}That nickname doesn’t feel good either. I was able to change it with Robert. I should be able to do so with Gavyn, right?{\i}"

    menu:
        "(Say nothing).":
            jump say_nothing_1_5a
        "Please just stop.":
            jump just_stop
        "Leave me alone.":
            jump leave_me_alone
        

label say_nothing_1_5a:
    Logan "...Never mind, it’s fine. Maybe I can just ignore it? And then he can realize on his own that I don’t like it. That way I don’t hurt his feelings."
    
    show gavyn HandOnShoulder
    Gavyn "You good, [gavyn_nickname]?"

    Logan "{i}...Still don’t like it though.{\i}"
    
    Logan "...Yeah."
    
    hide gavyn
    with dissolve
    "You attempt to ignore him when he calls you \"[gavyn_nickname]\" going on, trying to get him to realize that you don’t like the name."
    
    "He doesn’t realize it, and he starts getting louder and louder when calling you the nickname to try to get your attention, drawing attention to you two."
    
    "Eventually, he gives up, only occasionally calling you by the nickname but mainly using your real name."

    $gavyn_relationship_route = "say_nothing"
    jump scenario_2a

label just_stop:
    Logan "Could you please stop calling me that?"

    show gavyn Confused
    Gavyn "What?"

    Logan "That nickname, it makes me uncomfortable. Could you stop using it?"
    
    "He stares at you for a moment. The silence begins to become awkward."
    
    show gavyn Shrug
    Gavyn "Sure, but it’s gonna take me a while to get used to it. I started referring to you as \"[gavyn_nickname]\" in my head."

    Logan "That’s fine, as long as you do your best."

    Logan "{i}It worked out, good.{/i}"

    "The two of you return to the group, with Robert giving you a questioning glance which you return with a smile."
    "Gavyn occasionally calls you \"[gavyn_nickname]\" going on. After the fifth time, you gently try to remind him not to call you that."
    
    show gavyn PlainAndSimple
    Gavyn "Sorry, still trying to get used to it."

    "You continue to remind him all day, and into the rest of the week."
    
    hide gavyn
    with dissolve
    
    $gavyn_relationship_route = "please_stop"

    jump scenario_2a


label leave_me_alone:

    Logan "Stop calling me that."
    
    show gavyn Confused
    Gavyn "Stop calling you what?"

    Logan "[gavyn_nickname]. I don’t like it."

    show gavyn FeelsForYou
    Gavyn "It’s just a nickname, what’s so wrong with that?"
    
    Logan "I don’t like it. It makes me uncomfortable."
    
    "He stares at you blankly, like he doesn’t see anything wrong with it."
    "You sigh grudgingly and turn to leave."
    
    show gavyn Gotchu
    Gavyn "Hey, Logan!"

    "You don’t turn to him, and continue walking away."

    show gavyn NotQuiteMyTempo
    Gavyn "Alright fine, I’ll drop it Logan. Will that make you happy."

    "You finally turn around."

    Logan "Yes, that will."
    
    show gavyn Frustrated
    "He grumbles under his breath, and follows you out."
    
    hide gavyn
    with dissolve
    "Throughout the day, he always sounds annoyed when calling your name, like it’s covered in venom and he wants nothing to do with it."
    
    "You ignore it, thinking he’s just upset about the argument and that he’ll get over it."
    
    "Sometimes, he’ll use the nickname though, with a lighter tone."

    jump scenario_2a