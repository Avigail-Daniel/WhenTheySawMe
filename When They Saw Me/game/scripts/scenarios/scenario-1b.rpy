# ==========================================
# Robert FOOD CHOICE SCENARIO
# Scenario #1B
# ==========================================

label scenario_1b:

    scene bg FoodPlace1 at center
    with fade

    "After lunch, it doesn’t seem like you have anything for like a half hour. Perfect for a quick pick-me-up!"
    
    "Scanning the map of campus, you realize that there’s a cafe not even five minutes away."

    "As you start to move, one of the guys in the group also follows after you. "

    Rob "Hey, up for an extra?"

    Logan "Yeah… um… remind me of your name?"

    show robert Negotiation at characterCentered
    with dissolve

    $ RobName = "Robert"

    Rob "I’m Robert, but you can just call me Robbie if you want."

    menu:
        "What do you want to call him?"

        "Robert":
            Logan "Sounds good, but I prefer Robert. I’m Logan by the way."

            show robert Nice
            Rob "That’s alright. Nice to meet you Logan."

        "Robbie":
            $ RobName = "Robbie"

            Logan "Alright, Robbie! I’m Logan by the way."

            Rob "Awesome. Nice to meet you Logan."

    hide robert
    with dissolve

    scene bg CoffeeShop at center
    with fade
    "Soon after, you arrive at the cafe, Mocha Monica’s, and you quickly decide on your usual order."

    "You look back and Robert seems to be unsure of what he wants."

    Logan "See anything you like?"

    show robert OverIt at characterCentered
    Rob "Not especially. Who knew that a cafe would primarily only have coffee-related drinks?"

    "You look at your phone and realize that there might not be enough time if he can’t decide on something."

    menu:
        "What do you do?"

        "Help him pick something out.":
            jump help_pick_drink
        
        "Offer to go elsewhere.":
            jump go_elsewhere
        
        "Ask the barista for recommendations":
            jump ask_barista
        
        "We don't have time...":
            jump no_time
    return

label help_pick_drink:

    Logan "What are your preferred drinks?"

    show robert Disbelief
    Rob "Huh?"

    Logan "Do you prefer sweet? Bitter? It’ll help us figure something out for you."

    show robert Nah
    Rob "I guess I prefer sweeter drinks, without too much caffeine in them."

    Logan "Do you like coffee, or prefer other drinks?"

    Rob "I’d rather something else…"
    
    Logan "How about a refresher then? No coffee and not too much caffeine, but they can be sweet." 
    Logan "You can also ask them to add syrups into the drink, if it needs to be sweeter."
    
    show robert ThumbsUp
    Rob "That sounds great! Thank you!"

    "The two of you order your drinks, and Robert seems extremely pleased with the choice you picked for him."
    "You both reach the next orientation event early."

    jump drink_darling


label go_elsewhere:

    Logan "We can go find someplace else."

    show robert Apprehensive
    Rob "Really?"

    Logan "Sure! We’ll just have to be quick, we don’t have too long before the next event."

    show robert ThumbsUp
    Rob "Alright, thanks Logan!"

    "The two of you find another coffee shop ten minutes away and get drinks there." 
    "You’re both satisfied with the drinks, but you get to the next orientation event late."

    show robert Embarassed
    Rob "I’m so sorry!"
    
    Logan "It’s alright. It’s still only orientation week, they probably expect us to get a little lost."

    Rob "Still…"

    Logan "It’s fine."

    "Eventually, he stops apologizing, and the two of you finish your drinks while participating in the event."

    "Based on the fact he seemed to like the other coffee shop, you give him tips 
    on other popular drink places around the country that he would probably like."

    jump drink_darling


label ask_barista:

    Logan "Hold on."

    show robert Furrowed
    Rob "Huh?"

    Logan "Excuse me."

    hide robert
    with dissolve

    "You call over a barista, who looks like they’d rather be anywhere else than here."

    Barista "What can I help you with?"

    Logan "Do you have any suggestions for drinks? We can’t decide on anything."

    Barista "Sure!"

    "They give you recommendations, and you go over them with Robert until he finds one he likes."
    "You both order after, and arrive at the next event just on time."

    show robert ThumbsUp at characterCentered
    with dissolve
    Rob "Thanks for that."

    Logan "No problem."

    "You both head to the event, making it on time. All the while, the two of you enjoy your drinks."

    jump drink_darling


label no_time:

    Logan "Look, we don’t have enough time to go to another cafe, have you scan the menu, and potentially find something you like. Can you settle for something here?"
    
    show robert Disapointed
    Rob "Fiiiiinnne."
    
    "He covers his eyes, and draws a circle at the menu on the wall before stopping suddenly on a drink."
    
    show robert Embarassed
    "He opens his eyes and reads it off."
    
    show robert GonnaGetcha
    Rob "Can I get a… Large Iced Brown Sugar Oatmilk Shaken Espresso with Vanilla Sweet Cream Cold Foam?"

    show robert Nah
    Rob "Why is that so long?"

    "The staff make both of your drinks quickly. Once Robert gets it, 
    he takes a long, drawn-out swig of it as you two walk out of the building."
    
    show robert RedFace
    Rob "Man… this drink sucks."

    "He still continues to drink it, to your utter bewilderment."
    
    "He then looks at you enjoying your drink."

    show robert Negotiation
    Rob "Hey, does your drink taste good?"

    Logan "I think it’s pretty good."

    show robert ThumbsUp
    Rob "That’s good. Glad you’re enjoying your drink. You must have great taste!"

    Logan "Thanks. I think it’s pretty good."

    "You head over to the next event, making it on time."
    "You enjoy your drink, even if Robert longingly looks at it the entire time while moodily sipping his own."
    "As you walk, the two of you discuss different drinks and your takes on them."
    
    jump drink_darling


label drink_darling:
    show robert Thinking
    Rob "You have the best drink ideas! You’re like a…"

    show robert WeirdLaugh
    Rob "I know! A Drink Darling!"

    Logan "I’m sorry, what?"

    Rob "A Drink Darling! Obviously you’re the best when it comes to drinks, it just fits!"

    Logan "...Alright"

    Logan "{i}That’s a pretty weird nickname...{/i}"

    Logan "Anyway, we need to get moving! We’re going to be late for the club fair."
    
    hide robert
    with dissolve

    "You both scurry off to meet up with your group, taking quick sips from your respective drinks 
    and trying not to spill it onto each other."
    
    jump scenario_1_5b