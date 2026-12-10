# ==========================================
# Robert Nickname Boundary Scenario
# Scenario #1B
# ==========================================

label scenario_1_5b:
    scene bg Outside2
    with fade

    "After the club fair, you realize that you’re not as on board with the nickname as [RobName] is."

    "You decide to pull him aside the next morning to discuss your feelings on it."

    "The next morning you spot him walking to the dedicated meeting point for your orientation group and decide to talk to him."

    show robert WeirdLaugh
    with dissolve
    Rob "Hey, good morning Logan! Seems like we’re both heading there early. Do you want to get a little exploration done first, Drink Darling?"

    Logan "{i}That nickname is starting to make me uncomfortable. Almost feels condescending. But he made it for me. Would it be too rude to ask him to stop?{/i}"


    menu:
        "What do you do?"

        "Drop the matter.":
            jump drop_matter

        "You don't need to apologize, but never call me that again.":
            jump harsh_response

        "Just don't call me that anymore....":
            jump gentle_response


label drop_matter:

    "You try to take back what you said, saying it's alright that he calls you that."

    "He interrupts you, saying that you said you didn't want to be called that, and he should respect your choices."

    Rob "It wouldn't be the same anymore anyway..."

    "He sounds disappointed, but overall accepting of this outcome."

    jump scenario_1_5a
    


label harsh_response:

    "You somewhat harshly tell him to never call you that again."

    "He starts blubbering, making you feel a little bad for being so harsh, but it's for the best."

    "He promises not to call you 'Drink Darling' again, and follows through."

    jump scenario_1_5a
    


label gentle_response:

    "You try to reassure him that it was an honest mistake, and that it'll be alright as long as he doesn't call you that anymore."

    "He thanks you for letting him know."

    "He promises not to call you 'Drink Darling' again, and follows through."

    jump scenario_1_5a
    