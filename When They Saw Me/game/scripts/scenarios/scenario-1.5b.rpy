# ==========================================
# Robert Nickname Boundary Scenario
# Scenario #1B
# ==========================================

label scenario_1_5b:
    scene bg Outside2 at center
    with fade

    "After the club fair, you realize that you’re not as on board with the nickname as [RobName] is."

    "You decide to pull him aside the next morning to discuss your feelings on it."

    "The next morning you spot him walking to the dedicated meeting point for your orientation group and decide to talk to him."

    show robert WeirdLaugh at characterCentered
    with dissolve
    Rob "Hey, good morning Logan! Seems like we’re both heading there early. Do you want to get a little exploration done first, Drink Darling?"

    Logan "{i}That nickname is starting to make me uncomfortable. Almost feels condescending. But he made it for me. Would it be too rude to ask him to stop?{/i}"

    show robert HoldOff
    Rob "Everything alright?"

    Logan "{i}Still...{\i}"

    Logan "Could you…not call me that?"

    show robert Talk3
    Rob "You mean ‘Drink Darling’?"

    Logan "Yeah, it makes me kinda uncomfortable…"

    show robert Embarassed
    Rob "Oh my gosh, I’m so sorry! I didn’t realize it was making you feel that way. I’m so so sorry!"

    Logan "No, it’s–"

    show robert Ehhh
    Rob "I’ll find a way to make it up to you! I’m just so sorry!"

    Logan "{i}This is getting out of hand...{\i}"

    menu:
        "What do you do?"

        "Drop the matter.":
            jump drop_matter

        "You don't need to apologize, but never call me that again.":
            jump harsh_response

        "Just don't call me that anymore....":
            jump gentle_response


label drop_matter:

    Logan "You know what, never mind. You can keep calling me that if it gets you to stop apologizing."

    show robert Nah
    Rob "No way."

    Logan "Huh?"

    show robert HoldOff
    Rob "You said it makes you uncomfortable. Besides, it wouldn’t be an endearing nickname if you didn’t like it."
    
    Logan "...Thanks."

    Logan "{i}He sounds a little disappointed, but I’m glad he’s stopping.{\i}"

    "Robert follows you seemingly slightly dejected, but overall in a good mood."

    jump explore_campus


label harsh_response:

    "You somewhat harshly tell him to never call you that again."
    "He starts blubbering, making you feel a little bad for being so harsh, but it’s for the best."

    Logan "Just don’t call me that again."

    show robert HoldOff
    Rob "Sorry…"

    Logan "Look, you don’t need to apologize anymore, it’s fine. Just never call me that again, and we’ll be good."

    show robert Apprehensive
    Rob "Alright…"

    "He seems a bit put off, but follows you anyway."

    jump explore_campus
    

label gentle_response:

    "You try to reassure him that it was an honest mistake, and that it’ll be alright as long as he doesn’t call you that anymore."
    "He thanks you for letting him know."

    Logan "It’s alright, an honest mistake. I mean, how could you have known?"
    
    show robert HoldOff
    Rob "But…"
    
    Logan "As long as you don’t call me that again, we’re good."

    show robert ThumbsUp
    Rob "Alright!"

    "Robert enthusiastically follows you."

    jump explore_campus


label explore_campus:

    hide robert 
    with dissolve

    "The two of you explore the campus, trying to find every nook and cranny, every secret space."
    "Robert does his best to not call you by the nickname again. He slips up twice, but apologizes each time and then repeats the sentence with your name."
    "After that, he doesn’t call you Drink Darling again. It’s nice."

    jump scenario_1_5a

    