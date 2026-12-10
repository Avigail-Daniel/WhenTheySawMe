# ==========================================
# GAVYN FOOD CHOICE SCENARIO
# Scenario #1A
# ==========================================

label scenario_1a:

    $ renpy.music.play("audio/ost/ost_GreekFood.ogg", channel="music", loop=True, fadein=4.0)
    $ renpy.music.stop(channel="music2", fadeout=4.0)

    scene bg FoodPlace1 at center
    with fade

    "You arrive with your orientation group to a Greek restaurant on campus."
    "As you look at the food eagerly, you notice another student looking warily at the menu."

    show gavyn Disapproving at characterCentered
    with dissolve

    Logan "Hey, Gavyn right?"

    show gavyn IKnewIt at characterCentered
    Gavyn "Oh, yeah. And you're Logan? The applied math major of the group?"

    Logan "Yup. You good over there? You look kinda stressed."

    show gavyn Frustrated at characterCentered
    Gavyn "Yeah, just haven't had Greek before."

    Logan "Really? Greek food is great!"

    Gavyn "Seems kinda weird. But there's nothing else..."

    menu:
        Logan "{i}Being a picky eater is rough... how can I assist?{/i}"
        "Help him pick something out...":
            jump greek_guru

        "Offer to go somewhere else...":
            jump runaways

        "Ask a student worker for help...":
            jump butterfly

        "There's not much I can do...":
            jump miss_independence
    
    return

# ==========================================
# CHOICE 1: HELP HIM PICK SOMETHING
# ==========================================


label greek_guru:

    Logan "Here, I can help you pick something out."

    show gavyn Confused at characterCentered
    Gavyn "Really?"

    Logan "Sure! I personally love a good Lamb Gyro."

    show gavyn IKnewIt at characterCentered
    Gavyn "Then I'll try that!"

    "He orders the same as you, and the orientation group sits down together to eat."
    "There's jokes and laughing galore, and through it all Gavyn sits quietly by you, eating his gyro."

    show gavyn SlightHappy at characterCentered
    Gavyn "You are officially my Greek Guru now."

    Logan "What?"

    Gavyn "You have the best taste in Greek food, so you're now the 'Greek Guru.'"

    Logan "...Alright."

    Logan "Not quite sure how I feel about that name."

    $ gavyn_nickname = "Greek Guru"

    jump gavyn_food_choice_end

# ==========================================
# CHOICE 2: OFFER TO GO SOMEWHERE ELSE
# ==========================================

label runaways:

    Logan "Hold on one sec."

    "You walk over to the orientation leader."

    Logan "Hey Jackie, are you alright if we head to the place across from here?"

    Jackie "Yeah that's fine. Just pay attention to the group chat for when it's time for us to move out to the club fair."

    scene bg Cantina at center
    with fade

    "You motion to Gavyn to follow you and you end up at Homestyles."

    show gavyn Yes at characterCentered
    "He looks at the menu and eagerly picks chicken tenders and fries."
    "You decide to grab a burger and get the food soon after."

    "Gavyn gleefully devours his food, while you take your time to enjoy your choice."

    show gavyn Gotchu  at characterCentered
    Gavyn "You know what this means?"

    Logan "Hmm?"

    show gavyn HandOnShoulder at characterCentered
    Gavyn "We're the Runaways now! And Runaways stick together!"

    "He grabs your shoulder and pulls you close."

    Logan "...Alright."

    Logan "Not quite sure how I feel about that name."

    $ gavyn_nickname = "Runaway"

    jump gavyn_food_choice_end
    
# ==========================================
# CHOICE 3: ASK A STUDENT WORKER FOR HELP
# ==========================================

label butterfly:

    "You wave down one of the student workers."

    Logan "Hey! You got any recommendations?"

    student_worker "Sure! How about Smyrna meatballs? It's one of our most popular."

    "Eventually, the three of you pick something out for Gavyn and you join the orientation group."

    show gavyn Confused at characterCentered
    Gavyn "You're quite the social butterfly, aren't you?"

    Logan "What do you mean?"

    show gavyn AnOfferYouCantRefuse at characterCentered
    Gavyn "I don't think most people would ask for recommendations, at least on a college campus. So you're a social butterfly!"

    Logan "I guess by some logic..."

    $ gavyn_nickname = "Butterfly"
    $asked_student_worker_for_help = True

    jump gavyn_food_choice_end


# ==========================================
# CHOICE 4: THERE'S NOT MUCH I CAN DO
# ==========================================
label miss_independence:

    Logan "Sorry man, but there's not much I can do. You know what you like best, and I'm unfortunately not majoring in mind reading."

    Logan "Worst comes to worst, you'll know what not to get in the future."

    show gavyn Frustrated at characterCentered
    "Gavyn grumbles to himself."

    Gavyn "I get it, I'll do it myself."

    "He randomly decides on beef kabobs and stands with you, waiting for food."

    show gavyn Neutral at characterCentered
    Gavyn "Props to you for knowing how to do stuff on your own."

    "Gavyn pauses for a second."

    show gavyn SlightHappy at characterCentered
    Gavyn "You're Miss Independent!"

    Logan "Excuse me?"

    show gavyn AnOfferYouCantRefuse at characterCentered

    Gavyn "Yeah, 'cause you're like 'I can do this on my own, and so should you.'"

    "After getting his food, he barely touches it, only taking small nibbles here and there."

    $ gavyn_nickname = "Miss Independence"

    jump gavyn_food_choice_end

# ==========================================
# SCENARIO END
# ==========================================

label gavyn_food_choice_end:
    
    jump scenario_1b

