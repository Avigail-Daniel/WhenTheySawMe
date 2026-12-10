label scenario_5b:

    scene bg Outside3 at center
    with fade

    "You and Robert are hanging out towards the end of the orientation."
    "He seems uneasy and worried."

    show robert Talk4 at characterCentered
    with dissolve

    Rob "Hey, Logan?"

    Logan "Yeah?"

    show robert Negotiation
    Rob "Are you sure you’re…okay around Gavyn?"

    Logan "What do you mean?"
    
    Rob "He’s kinda – weird around you. And you don’t always seem comfortable."

    Logan "Really?"

    show robert Talk3
    Rob "Yeah, like with the nicknames."

    Rob "He still calls you \"Butterfly\" sometimes, even though you seem uncomfortable."

    menu:
        "Agree":

            Logan "Yeah, I know. I keep having to remind him to stop calling me that."

            show robert Negotiation
            Rob "Right? You asked me to stop and after the first two mistakes I never did it again."
            Rob "He’s still doing it, and you told me you asked him to stop the same day I did."
            
            Logan "yeah…"

        "Disagree":
            
            Logan "He’s just trying to get used to it. He gave me that nickname early on, so it’s probably hard to stop."

            show robert Negotiation
            Rob "It makes you uncomfortable though."

            Logan "Maybe…"
    
    Rob "And then with his dating question."
    Rob "I sometimes hear him bring that up when you two are at the back of the group."
    Rob "He keeps going on about it..."
    
    show robert HoldOff
    Rob "Do you {i}really{/i} want to listen to that?"

    menu:
        "Agree":
            Logan "Not really…"

            show robert Ehhh
            Rob "Exactly. You almost pull into yourself whenever I see you during one of those conversations."

            Logan "He keeps trying to bring it up…"

        "Disagree":
            Logan "He’s just trying to have a conversation."
            
            show robert Ehhh
            Rob "About something that clearly makes you uncomfortable? Everyone in the group can see it."
            
            Logan "Isn’t this something normal to talk about with a friend? Your love lives?"
    
    show robert OverIt
    Rob "Then what about how he keeps bringing you to secluded spots?"

    Logan "What?!"

    show robert Negotiation
    Rob "Remember when we explored the campus?"
    
    Rob "There were a few spots that seemed like no one goes there and aren’t easy to see from the main walkway."

    Rob "I didn’t think anything of it, just fun group hangout places for the future once we get a bigger friend group, but I’ve seen him bring you to those spots a few times alone…"

    menu:
        "Agree":
            Logan "It is kinda weird, isn’t it?"

            show robert Negotiation
            Rob "Exactly! He’s purposefully singling you out and bringing you to secluded areas."

            Logan "Yeah…"
            #(if player chooses to not follow Gavyn during scenario #4A) Logan "There was that one time. I refused to follow him though."

        "Disagree":
            Logan "There’s nothing wrong with wanting to hang out with a friend alone. And you could still see us apparently."
            
            show robert Negotiation
            Rob "Yeah, but those spots? And how many times has he done that this week?"
            
            Logan "Does that really matter?"

    show robert OverIt
    Rob "Just, think about it, okay? And if you need any help, I’m here for you. So is the rest of the group."

    Logan "Thanks Robert."

    show robert ThumbsUp
    Rob "Anytime."

    hide robert 
    with dissolve

    "Robert changes the topic to something more lighthearted, and the two of you chat for a bit."
    "Eventually, you split for the day, and you walk back to your dorms alone."
    "Robert’s words still echo in your mind."

    Logan "{i}I guess I should go talk to Gavyn.{\i}"
    
    jump scenario_6a
