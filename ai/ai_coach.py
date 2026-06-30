def generate_feedback(study, scroll, sleep):
    if study < scroll:
        return("You should spend more time studying and less time scrolling."
               "reduce your scrolling time by 30 min this will help you alot")
    elif sleep < 6:
        return("Do you know that sleep is crucial for brain health? "
               "Try to get at least 7-8 hours of sleep and then see the magic happenning.")
    elif study >= 4:
        return("OMG! You are doing great buddy keep it up! "
               "study is the key to success and you are on the track.")
    else: 
        return("you are making some progress but you can do better!")