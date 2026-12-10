label scenario_2a:

    scene bg Ref_Background_Cantina at center

    "After the planned activity, OL Jackie takes you all to the main dining hall on campus. Everything there looks like it was crafted with about as much care as an underpaid student worker can have."

    "You look around and you spot it."

    "Ambrosia but made by Italians."

    "Pizza."

    "You eagerly make your way to the station."

    "The student worker looks on in disinterest as you plate up a few slices and giddily make your way to the register."

    "You place your ID on the card reader and start to leave when-"

    centered "{b}BZZ-ZZT{/b}"

    Student_Worker "Hey, sorry. Do you mind tapping again?"

    Logan "Yeah, one sec."

    "And it happens again."

    centered "{b}BZZ-ZZT{/b}"

    "You could have sworn you and your parents had loaded it up with enough cash that you should've been able to eat fine for at least the first three months if rationed properly."

    "You reach for your wallet, open it up, and reach for a few bills, but the student worker shakes their head."

    Logan "You're serious?"

    Student_Worker "Sorry, miss. We can't accept cash."

    Gavyn "Here, I can cover for you."

    "You look behind you and see Gavyn offering his ID to you."

    # Gavyn's dialogue changes depending on previous choices.

    if gavyn_relationship_route == "say_nothing" or gavyn_relationship_route == "please_stop":

        Gavyn "I can spare a few dollars for [gavyn_nickname]."

        show gavyn FeelsForYou at characterCentered

    elif gavyn_relationship_route == "leave_me_alone":

        Gavyn "I can spare a few bucks for you, Logan."

        show gavyn Disapproving at characterCentered

    # If the player previously asked a student worker for help,
    # the student worker notices the interaction.

    if asked_student_worker_for_help:

        "The student worker gives the both of you a look like, \"You guys are already dating?\" but says nothing."

    menu:

        "No thanks, I'll eat later.":
            jump cantina_refuse_food

        "Oh, thanks! I'll pay you back later.":
            jump cantina_payback

        "That'd be great, thank you!":
            jump cantina_accept_treat

        "I'm okay, you don't need to help me.":
            jump cantina_refuse_help


label cantina_refuse_food:

    Logan "It's fine, I'll just eat later, no big deal. Or I can find someplace that takes cash, that works too."

    Gavyn "If that's what you want. I'll wait to eat with you then."

    show gavyn Confused at characterCentered

    Logan "You can still eat, y'know."

    Gavyn "Nah, I'll wait. Not too hungry anyways."

    show gavyn Shrug at characterCentered

    "You nod."

    "As you continue through the week, he constantly asks whether you've eaten anything in the last three hours, and insists that you do if you haven't."

    "You have to tell him no quite a few times."

    "Every time you get food together, he also checks to see if you have enough money."

    jump cantina_scene_end


label cantina_payback:

    "Gavyn gets Logan their food."

    Logan "Thanks! I'll pay you back later!"

    Gavyn "Alright."

    show gavyn IKnewIt at characterCentered

    "He pays, and you bite into your pizza."

    Logan "So good."

    "He chuckles, and you sit with the group."

    "You do eventually pay him back later that day."

    "For the rest of the week, he offers to pay for you every time you get food, joking that you can just \"pay him back later like the first time.\""

    "He also sometimes asks you to cover for him."

    "Almost like sharing money is now a... \"thing\" between you two."

    jump cantina_scene_end


label cantina_accept_treat:

    "Gavyn gets Logan their food."

    Logan "Thank you so much! That'll be great!"

    Gavyn "Sure, anytime. Take it as a treat for a new friend."

    show gavyn AnOfferYouCantRefuse at characterCentered

    Logan "Sure!"

    "He pays for you, and you enjoy your pizza."

    "You rejoin the group and sit to eat."

    "He continues to offer to pay for you throughout the week, even when you have the funds to pay for yourself."

    "Later on, on days when you want to spend time with Robert or your roommate, he gets upset and asks why you wouldn't want to hang out with him when he pays for your food."

    jump cantina_scene_end


label cantina_refuse_help:

    "Logan refuses, saying this is just a one-off and they don't need the help."

    Logan "I'm good, you don't need to waste your money on me. I'll eat later."

    "Gavyn almost looks offended."

    Gavyn "Well alright then."

    show gavyn PensiveAnger at characterCentered

    "You go sit at the group table, and then get food later on."

    "Later on, Gavyn comes to apologize."

    Gavyn "For being a bit short with you. I just get frustrated when a friend won't let me help them when I can. Like they don't feel comfortable letting me help."

    show gavyn SlightlUpset at characterCentered

    Logan "It's all good! I just didn't want to bother you."

    Gavyn "It's not a bother. Next time, just let me help."

    Logan "Alright..."

    jump cantina_scene_end


label cantina_scene_end:

    jump scenario_2b
