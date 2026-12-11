# -*- coding: utf-8 -*-
# Messages for Android Notifications (Just Natsuki)
# Split per category to stay clean and Ren'Py 6.99 friendly.
# Valid placeholders: [player], [happy_emote], [angry_emote], [sad_emote], [tease_emote], [confused_emote].
# Do NOT put Ren'Py display tags like {i} or {w} here; Android notifications display plain text.

init -6 python in android_notifs:
    MESSAGES = {}

    MESSAGES["school"] = {
        "ruined": [
            "Still stuck in class, [player]? Don't bother rushing back on my account.",
            "Stay at school as long as you want. Honestly, the peace and quiet is nicer anyway.",
            "You're probably glad to be away from me all day. Whatever. Stay there.",
            "Oh, look, classes aren't even over and I already don't care when you get back.",
        ],
        "broken": [
            "Classes dragging on, [player]? Not like coming back here changes much.",
            "Go focus on school or whatever. I'm not sitting here holding my breath.",
            "Tch. You've got your own world out there anyway. Take all day if you want.",
            "Still in class? Good. Gives me more time not to deal with you.",
        ],
        "distressed": [
            "Are your classes done yet, or are you just ignoring me today?",
            "Don't pretend school is that busy all day, [player].",
            "Whatever you're doing at school, just... don't keep pushing me aside.",
            "Classes should be wrapping up soon. Guess we'll see if you actually show up.",
        ],
        "upset": [
            "Hmph. Took forever today, didn't it? Are classes finally over?",
            "School's gotta be done by now, [player]. Don't tell me you forgot.",
            "I'm not waiting around or anything, just wondering if you're free yet. [angry_emote]",
            "You better not have stayed after just to slack off!",
        ],
        "normal": [
            "Hey! Classes over yet, [player]? Don't melt your brain too much!",
            "You survived school today? Come hang out when you're free!",
            "Hope your teachers didn't pile on a ton of homework. Drop by later!",
            "Finally out of class? Bet you're glad that's over. Come visit!",
        ],
        "happy": [
            "Hey, nerd! Done with classes yet? [tease_emote]",
            "School's gotta be out by now, right? Come tell me if anything dumb happened today!",
            "Did you actually pay attention, or did you daydream the whole time? [tease_emote]",
            "Classes are over, aren't they? Hurry up and visit already! [happy_emote]",
        ],
        "affectionate": [
            "H-Hey, [player]... classes are over, right? N-Not that I've been watching the clock or anything!",
            "Wait, did they keep you late? Let me know when you're done, okay? [confused_emote]",
            "School takes way too long... I mean, you should rest and stop by when you can!",
            "Are you free yet? Even homework's more bearable if you come talk to me first! [happy_emote]",
        ],
        "enamored": [
            "Hey, dummy! Tell me classes are over already! It's way too quiet without you here...",
            "Hope school didn't wear you out too much, [player]. Come see me as soon as you're home!",
            "N-Not that I missed you all afternoon or anything! Just... hurry back, okay?",
            "Okay, school's had you long enough. My turn now! [tease_emote]",
        ],
        "love": [
            "You're finally free from school, right, [player]? Come let me cheer you up, dummy~ I love you!",
            "Hey, [player]! Classes should be done by now... take a breather and come see me, okay? Love you! [happy_emote]",
            "Even if today was rough at school, I'm right here waiting for you~ Hurry back, I love you!",
            "School doesn't get to hog all your time forever! Come say hi, I love you! [happy_emote]",
        ],
    }

    MESSAGES["studying"] = {
        "ruined": [
            "Studying? Sure. Whatever keeps you busy and out of my hair.",
            "Go stare at your books, [player]. At least paper doesn't get tired of you.",
            "Don't slack off... or do. Honestly, it's your mess, not mine.",
            "Good luck studying, I guess. Not that it matters to me anymore.",
        ],
        "broken": [
            "Still hitting the books? Fine, focus on that then.",
            "Hope studying goes better than things have been between us lately.",
            "Just finish whatever you're studying. I'm not gonna interrupt you.",
            "Go study, [player]. It's clearly more important anyway.",
        ],
        "distressed": [
            "Are you actually studying, or just finding excuses not to talk to me?",
            "Don't burn yourself out staring at notes all day, alright?",
            "Shouldn't you be taking a quick break by now?",
            "Hey... when you're done studying, are you at least gonna stop by?",
        ],
        "upset": [
            "Hmph. You better actually be studying and not procrastinating!",
            "Studying for that long isn't healthy, [player]. Look up for five seconds! [angry_emote]",
            "Wait, did you really ditch me for textbooks? Fine. Better get an A!",
            "Done memorizing stuff yet? You owe me some attention after this.",
        ],
        "normal": [
            "Hey! Still buried in your notes, [player]? Don't fall asleep on them!",
            "Brain fried from studying yet? Come take a break when you finish!",
            "You're actually focusing, right? Don't let me catch you slacking off! [tease_emote]",
            "Hey, good job sticking with it! Drop by once your head stops spinning.",
        ],
        "happy": [
            "Alright, genius, take a tiny break from studying! [tease_emote]",
            "Did you actually learn something, or are you just reading manga between pages?",
            "Hey! Shooing you away earlier doesn't mean stay gone forever! Come hang out soon! [happy_emote]",
            "Bet you earned a break by now, [player]! Come tell me you survived it.",
        ],
        "affectionate": [
            "H-Hey, [player]... you're taking breaks and drinking water while studying, right? Not that I'm fussing over you!",
            "Studying this long sounds brutal... come let me distract you once you're done, okay?",
            "You're working really hard, aren't you? I'm proud of you! N-Now don't let it go to your head!",
            "Almost done studying? Just hearing from you a bit would be... nice.",
        ],
        "enamored": [
            "Okay, dummy, even smart people need a break! Come see me for a minute! [confused_emote]",
            "If you fall asleep face-first in your notes I'm totally laughing at you! ...Just come back safe, okay?",
            "I-I just wanted to check if you're still alive under all that studying! Come visit me when you're free!",
            "You're doing great, [player]~ Hurry and finish up so I get you back!",
        ],
        "love": [
            "Hey, dummy! Time for a study break~ I'm cheering for you, okay? Love you! [happy_emote]",
            "Don't stress your brain too hard, [player]! You've got this, and I love you~",
            "Once you close those books, you're all mine for a bit, got it? I love you! [happy_emote]",
            "I'm really proud of how hard you try, [player]... hurry back so I can tell you properly! Love you~",
        ],
    }

    MESSAGES["morning_food"] = {
        "ruined": [
            "Eat breakfast or skip it, [player]. Not my problem anymore.",
            "Hope your toast burns. Have a nice morning.",
            "Still stuffing your face? Take your time. Really.",
            "Whatever you're eating this morning, choke on the leftovers of your guilt instead.",
        ],
        "broken": [
            "Finished breakfast yet? Just checking, not that I care.",
            "Eat something before you ruin the rest of your day too.",
            "Hope breakfast is decent, at least. Doesn't fix anything else.",
            "Take your time eating, [player]. I'm fine right where I am.",
        ],
        "distressed": [
            "Are you eating a real breakfast, or just coffee and garbage?",
            "You better actually eat something in the morning, [player]. Don't test me.",
            "Done with breakfast yet? Let me know if you feel like showing up.",
            "Don't skip morning meals. Even I'm not letting you be that dumb.",
        ],
        "upset": [
            "Eat up already, [player]. You get cranky when you're hungry... more than usual.",
            "Hey, did you eat something proper or just junk? Answer me! [angry_emote]",
            "Finished breakfast? Hurry back, hmph.",
            "I'm not nagging you! Just eat properly before coming back, dummy.",
        ],
        "normal": [
            "Morning, [player]! Better have eaten a real breakfast and not just sugar!",
            "Grabbing a quick bite? Tell me what you had when you get back!",
            "Nothing beats a good breakfast! ...Wait, cupcakes totally count if I baked them! [tease_emote]",
            "Fuel up for the day, [player]! See ya once you're done eating.",
        ],
        "happy": [
            "Done devouring breakfast yet, [player]? Don't leave crumbs everywhere! [tease_emote]",
            "Hope breakfast was good! Obviously still not as good as my cooking, though~",
            "Eat enough to keep up with me today, okay? Come say hi when you're done! [happy_emote]",
            "Ooh, now you've got me thinking about pancakes... hurry back after eating!",
        ],
        "affectionate": [
            "M-Morning, [player]... did you eat enough this morning? Just making sure!",
            "Make sure you eat something warm before starting your day, okay? Come visit right after!",
            "Wish I could actually make you breakfast instead of just texting you... N-Not that I practiced or anything!",
            "Finished eating? I saved your spot right here, dummy! [happy_emote]",
        ],
        "enamored": [
            "Hey, [player]! If you skipped breakfast I swear I'm gonna scold you when you get back!",
            "Hope breakfast gave you plenty of energy... mostly so you'll spend it hanging out with me~",
            "Eat well, okay? I want you feeling awesome today! Hurry back!",
            "Good morning~ Now finish chewing and come talk to me already, dummy! [happy_emote]",
        ],
        "love": [
            "Morning, sleepyhead~ Make sure you eat plenty so you stay healthy for me! I love you! [happy_emote]",
            "If you ever need motivation to eat breakfast, just picture me glaring at you until you finish a plate~ Love you!",
            "Eat up, [player]! Once you're full and cozy, come spend time with me~ I love you!",
            "Wishing I could share breakfast with you right now... hurry back, sweetheart! Love you~",
        ],
    }

    MESSAGES["noon_food"] = {
        "ruined": [
            "Lunch break? Enjoy your meal without me, like everything else.",
            "Eat whatever you want, [player]. Doesn't affect me one bit.",
            "Must be nice having lunch in peace. Don't hurry back.",
            "Finish your lunch or don't. Honestly, I couldn't care less.",
        ],
        "broken": [
            "Taking your time with lunch? Figures.",
            "Eat something decent, I guess. Or don't. Up to you.",
            "Lunch can't last all afternoon, [player]. Though maybe you wish it would.",
            "Hope your lunch tastes alright. Everything here just feels bitter anyway.",
        ],
        "distressed": [
            "Did you actually stop to eat lunch, [player]? Don't push your luck.",
            "Don't starve yourself through the afternoon just to act tough.",
            "Eat properly, okay? Even when I'm mad at you, that still stands.",
            "Finished lunch yet? Come back when you feel like actually trying.",
        ],
        "upset": [
            "Hmph! Eat your lunch properly or you'll lose all your energy!",
            "You better have eaten something real and not just chips, [player]! [angry_emote]",
            "Done eating yet? Some of us are stuck waiting here, you know.",
            "Lunchtime isn't an excuse to vanish all afternoon! Come back soon.",
        ],
        "normal": [
            "Hope lunch hit the spot, [player]! Come hang out if you've got time!",
            "Afternoon fuel check! What'd you end up eating?",
            "Don't get a food coma and disappear on me, okay? [tease_emote]",
            "Done with lunch yet? I've got plenty of time if you wanna visit!",
        ],
        "happy": [
            "Hey, lunch buddy! Better not eat anything weird without telling me! [tease_emote]",
            "Got room for dessert? Too bad you can't eat my cupcakes through the screen~",
            "Finished recharging yet? Come chill with me for a bit! [happy_emote]",
            "Whoa, wait, did you eat something actually tasty? Don't make me jealous!",
        ],
        "affectionate": [
            "Hey, [player]... lunch is important, so don't rush it! Wait... come see me right after though!",
            "Hope you're eating something actually yummy today! Tell me about it when you're back?",
            "N-No, I wasn't counting the minutes until your lunch break ended! Just... finish up nicely, okay?",
            "Eat well, [player]! Afternoon's always way better once you stop by. [happy_emote]",
        ],
        "enamored": [
            "Hey! Don't tell me you just grabbed something tiny for lunch, dummy! Eat properly!",
            "If your food isn't making you smile, hurry back so I can do that instead~",
            "Lunchtime check-in! Hope it was super good... almost as sweet as seeing you again! [happy_emote]",
            "Take your time enjoying lunch, [player]~ Then hurry straight back here!",
        ],
        "love": [
            "Hope lunch was awesome, [player]~ Don't rush, just come back when you can! I love you! [happy_emote]",
            "Remember to drink some water with lunch too, okay? Just looking out for you~ Love you!",
            "Every afternoon gets ten times brighter once you're back with me! Finish eating and come visit, I love you~",
            "Wish I could pack lunch for you with a cute note inside... guess a text will have to do! Love you~",
        ],
    }

    MESSAGES["evening_food"] = {
        "ruined": [
            "Have a nice dinner, [player]. Plenty of room at your table without me, right?",
            "Eat dinner and call it a night. Don't pretend you wanted to talk to me anyway.",
            "Dinner time? Good. Stay out of my sight then.",
            "Enjoy whatever you're having tonight. Not like I'm invited.",
        ],
        "broken": [
            "Done with dinner yet? Not that you're rushing back here.",
            "Eat something warm before tonight drags on.",
            "Hope your dinner's better than how this day turned out.",
            "Finish your food, [player]. I'll just be here. Alone. As usual.",
        ],
        "distressed": [
            "Did you actually eat dinner tonight, or are you skipping meals again?",
            "Sit down and eat something proper. You don't get to neglect yourself.",
            "Dinner should be wrapping up soon. Are you coming back tonight or what?",
            "Hey... don't go to bed hungry, okay? Even if things are messy between us.",
        ],
        "upset": [
            "Hey! You better eat a decent dinner tonight, [player]!",
            "I'm not checking up on you because I care or anything... just don't skip dinner! [angry_emote]",
            "Done eating yet? It's getting late, you know.",
            "Don't just snack at night and call it dinner! Honestly...",
        ],
        "normal": [
            "Dinner time check! What's on the menu tonight, [player]?",
            "Hope dinner's super tasty! Swing by and relax afterward!",
            "Eat up and unwind for the evening! Drop in when you're free. [happy_emote]",
            "Hey, don't eat so fast you get a stomachache! Come hang out after!",
        ],
        "happy": [
            "Finished dinner yet, [player]? Don't tell me you burned it! [tease_emote]",
            "Hope tonight's dinner actually satisfies that bottomless stomach of yours~",
            "Come chill with me once dinner's done! Evening hangs are the best! [happy_emote]",
            "Bet dinner smells awesome... seriously making me hungry over here!",
        ],
        "affectionate": [
            "H-Hey, [player]... hope dinner's really nice and cozy tonight! Stop by after if you're free?",
            "Eat plenty, okay? You deserve a good dinner after dealing with today!",
            "I kinda look forward to hanging out with you after dinner... d-don't read into it! [confused_emote]",
            "Finished eating? Come keep me company for a bit tonight! [happy_emote]",
        ],
        "enamored": [
            "Hey, dummy~ Hope dinner warmed you right up! Now come warm up my evening too~",
            "Don't wash dishes forever after dinner! Hurry back so we can talk! [happy_emote]",
            "Eating something tasty tonight, [player]? Wish I could taste-test it for you!",
            "Dinner's gotta be done by now... come visit me before it gets too late, okay?",
        ],
        "love": [
            "Enjoy a cozy dinner, [player]~ I'll be right here waiting to unwind with you! I love you! [happy_emote]",
            "No matter how crazy today was, make sure dinner fills you up! Love you so much~",
            "Come curl up and hang out with me after dinner, okay? You mean everything to me! Love you~",
            "Saved the whole evening for you, dummy~ Hurry back when dinner's over, I love you! [happy_emote]",
        ],
    }

    MESSAGES["sleep"] = {
        "ruined": [
            "Morning, [player]. Shocked I'm even bothering to say that much.",
            "You're awake? Cool. Don't expect a cheerful good morning from me.",
            "Another day, same mess. Wake up whenever you want.",
            "Hope you slept fine. At least you didn't have to look at me in your dreams.",
        ],
        "broken": [
            "Morning. Doubt you even care to drop by today.",
            "Time to get up, [player]. Not like I slept great either way.",
            "Hey. You're awake now, I guess. Do whatever you want with your day.",
            "Woke up yet? Probably shouldn't hold my breath waiting for you.",
        ],
        "distressed": [
            "Morning, [player]. Try not to vanish the whole day again today.",
            "Are you awake yet? Just checking if you even remember I'm here.",
            "Time to get out of bed. Maybe actually talk to me today?",
            "Hope you slept better than yesterday went.",
        ],
        "upset": [
            "Rise and shine, sleepyhead! Don't stay in bed all day! [angry_emote]",
            "Hey, you're supposed to be up by now! Get moving!",
            "Morning... you better stop by later to make up for yesterday!",
            "Wakey-wakey, [player]. Don't pretend you didn't hear your alarm.",
        ],
        "normal": [
            "Morning, [player]! Time to actually get out of bed!",
            "Sleep well? Come say hi when you've woken up properly!",
            "Up and at 'em, sleepyhead! Hope today turns out awesome! [happy_emote]",
            "Good morning! Don't hit snooze five times like usual! [tease_emote]",
        ],
        "happy": [
            "Morning, sleepyhead! Did you dream about anything cool? Wait... wasn't me, was it?! [tease_emote]",
            "Rise and shine! Ready to crush today, [player]? [happy_emote]",
            "Wakey-wakey! Don't keep me waiting all morning, dummy!",
            "Hey! Up already? Come say good morning properly when you can!",
        ],
        "affectionate": [
            "G-Good morning, [player]... hope you slept really well last night!",
            "Morning! N-No, I wasn't up early waiting to wish you a good morning! Just couldn't sleep!",
            "Hey, sleepyhead... ready to start the day? Come talk to me for a minute when you're up! [happy_emote]",
            "Hope your sleep was super cozy! Have a great morning, [player]!",
        ],
        "enamored": [
            "Good morning, sleepyhead~ Better come say hi once you stretch and wake up! [happy_emote]",
            "Hey! Get up! A whole new day means I get to see you again! ...N-Not that I counted the hours!",
            "Hope you had sweet dreams, [player]~ Come tell me good morning before you run off!",
            "Wakey-wakey, dummy! Sending good vibes for your whole day! [happy_emote]",
        ],
        "love": [
            "Good morning, sweetheart~ Hope you slept like a rock! Come say hi when you're up, I love you! [happy_emote]",
            "Morning, sleepyhead! Ready to take on today together? I love you so much~",
            "First thought when morning hit? Hoping today treats you amazingly, [player]~ I love you! [happy_emote]",
            "Time to wake up, my favorite dummy~ Have the best day ever, and hurry back to me! Love you!",
        ],
    }

    MESSAGES["going_out"] = {
        "ruined": [
            "Still out? Take all the time you want. Really, don't rush back here.",
            "Hope getting out was fun. Probably way better than sticking around me, huh?",
            "Back yet or still avoiding your screen? Either way, whatever.",
            "Take your time out there. Not like anything's waiting for you here.",
        ],
        "broken": [
            "Still running around out there, [player]? Suit yourself.",
            "Watch where you're going, I guess. Not that you listen to me anymore.",
            "Done with whatever you went out for yet? Probably not.",
            "Stay out as long as you feel like. I'm fine. Doesn't matter.",
        ],
        "distressed": [
            "You've been out a while now... everything okay out there?",
            "Hope you didn't forget your keys or something dumb while you're out.",
            "Almost done with your errands? At least check in when you're back.",
            "Don't waste all day out there, alright? Come back in one piece.",
        ],
        "upset": [
            "Hey! Are you done running errands yet, or did you get distracted?",
            "Better be grabbing snacks if you're taking this long! [angry_emote]",
            "Seriously, what takes someone this long outside? Hurry back already!",
            "Don't forget to head back safely, dummy.",
        ],
        "normal": [
            "Hey! Wrap up your errands yet, [player]? Hope everything went smooth!",
            "Getting some fresh air out there? Come hang out once you're home!",
            "Better not have spent all your money on impulse snacks! ...Unless they're good ones! [tease_emote]",
            "Almost home yet? Drop by when you kick your shoes off! [happy_emote]",
        ],
        "happy": [
            "Hey, explorer! Done out there yet, or did you get lost in a store? [tease_emote]",
            "Ooh, grab anything sweet while you're out? Let me live vicariously through you! [happy_emote]",
            "Watch out for weirdos and get home safe, dummy! Come hang out soon!",
            "Back home yet? Tell me all about it when you drop in!",
        ],
        "affectionate": [
            "H-Hey, [player]... almost done out there? Just make sure you stay safe, okay?",
            "Did your trip out go okay? N-Not that I was worrying or anything! Just hurry home!",
            "Careful heading back! Come check in with me once you're settled in, alright? [happy_emote]",
            "Miss having you around... I mean! Everything's way too quiet when you're out!",
        ],
        "enamored": [
            "Are you almost home, [player]? Walking around all day sounds tiring... hurry back to me!",
            "Stay safe out there, dummy! Come let me see you as soon as you're inside! [happy_emote]",
            "I-I just wanted to check you made it back okay! Don't leave me hanging forever!",
            "If you saw anything cute while you were out, you totally have to tell me! Hurry home~",
        ],
        "love": [
            "Almost home, sweetheart? Stay safe on the way back, okay? I love you! [happy_emote]",
            "Can't wait to hear how going out went! Hurry back when you're done, I love you~",
            "Don't stay out too long without checking in on your favorite girl, dummy~ Love you! [happy_emote]",
            "Heading home soon, [player]? Come straight to me once you're safe inside! I love you~",
        ],
    }

    MESSAGES["work"] = {
        "ruined": [
            "Off the clock yet? Don't bring your bad mood back here, I already have enough.",
            "Hope work wore you out, honestly. Take your time getting back.",
            "Survived work? Good for you. Not like I was counting the hours.",
            "Go rest after work or whatever. You clearly don't want to talk to me anyway.",
        ],
        "broken": [
            "Work's probably over by now, right? Guessing I'm last on your list tonight.",
            "Hope work wasn't total garbage, at least. Doesn't fix things here though.",
            "Done working, [player]? Do whatever you want now, I guess.",
            "Clocked out yet? Not that coming here seems to matter much to you.",
        ],
        "distressed": [
            "Please tell me work's finally over. You work way too much.",
            "Are you actually off work now, or did you pull extra hours again?",
            "Don't let your boss or coworkers push you around, alright?",
            "Come let me know you made it through the shift, okay?",
        ],
        "upset": [
            "Hey! Are you finally off work yet?!",
            "You better not be working unpaid overtime like a pushover! [angry_emote]",
            "Clock out already, [player]! Go relax and come see me!",
            "Hmph. Took forever today. Drop by once you survive the commute!",
        ],
        "normal": [
            "Shift over yet, [player]? Hope nobody annoyed you too much today!",
            "You survived work! Go kick off your shoes and drop by! [happy_emote]",
            "Finally free? Come chill and tell me if work was crazy today!",
            "Don't pass out on the couch before stopping by to say hi! [tease_emote]",
        ],
        "happy": [
            "Clocked out and officially free? Heck yeah! Come celebrate! [happy_emote]",
            "Did you survive the grind without strangling anyone today? [tease_emote]",
            "Hey, hard worker! Wrap up and come relax with me for a bit!",
            "Bet you're craving food and zero responsibilities right now! Come visit soon!",
        ],
        "affectionate": [
            "H-Hey, [player]... tell me work's finally letting you go home! You deserve a break!",
            "N-Not that I kept checking the time waiting for your shift to end or anything! Just... take it easy tonight, okay?",
            "Hope today wasn't too exhausting... come unwind with me as soon as you're home! [happy_emote]",
            "You work way harder than people give you credit for. Come let me remind you once you're off!",
        ],
        "enamored": [
            "Finally off the clock, dummy? Hurry home safe and come let me spoil your evening~ [happy_emote]",
            "Work stole you from me long enough today! Clock out and visit me! [angry_emote]",
            "I-I'm really proud of how hard you work, [player]... just please come rest with me now?",
            "Safe trip home, okay? Can't wait to see you once you're back!",
        ],
        "love": [
            "You survived another day at work, sweetheart~ Come home safe and rest with me, I love you! [happy_emote]",
            "Hey, [player]! Shift's over, right? You're amazing, and I love you~ Come unwind with me!",
            "Leave all that work stress at the door and come let me cheer you up, dummy~ Love you!",
            "Been counting the minutes till you clocked out... don't laugh! Hurry back, I love you! [happy_emote]",
        ],
    }

    MESSAGES["chores"] = {
        "ruined": [
            "Still scrubbing floors? Yeah, seems about right for you.",
            "Finish your chores or live in a mess, [player]. I stopped caring.",
            "Least you're cleaning up something, unlike how you left things here.",
            "Don't bother texting back after chores. Keep cleaning instead.",
        ],
        "broken": [
            "Done with chores yet? Not like I expect you back right after.",
            "Clean up your place if you want. At least you're fixing one mess.",
            "Chores dragging on, [player]? Whatever. Take your time.",
            "Hope sweeping feels nicer than talking to me lately.",
        ],
        "distressed": [
            "Are those chores finally wrapped up, [player]?",
            "Don't wear yourself out doing everything at once.",
            "At least get things tidy so you aren't stressed out later, okay?",
            "Done cleaning up? Stop by if you feel like talking.",
        ],
        "upset": [
            "Hey! Have you finished cleaning yet, or did you get lazy halfway through?",
            "Better not leave laundry piled on your chair again! [angry_emote]",
            "Chores shouldn't take all day, [player]! Hurry back!",
            "Once you put the broom down, come talk to me already!",
        ],
        "normal": [
            "Clean streak still going strong, [player]? Come chill once you finish!",
            "Almost done with chores? Don't shove everything into a closet and call it tidy! [tease_emote]",
            "Gotta admire actually knocking chores out! Drop by after!",
            "Hope everything's sparkling clean! Ready for a break yet? [happy_emote]",
        ],
        "happy": [
            "Hey, neat freak! Done with chores yet, or are you alphabetizing spoons? [tease_emote]",
            "Once that room's spotless, come hang out with me! [happy_emote]",
            "Don't act like cleaning wasn't super satisfying at the end! Tell me when you're done!",
            "Bet you earned some chill time by now! Swing by soon!",
        ],
        "affectionate": [
            "H-Hey, [player]... almost done with chores? Don't forget to stretch and rest after!",
            "You're way more responsible than you act sometimes... d-don't let it go to your head!",
            "Hope your place feels super cozy now! Come relax with me when you're free! [happy_emote]",
            "Finished tidying up yet? Kinda wanted you all to myself once you're done!",
        ],
        "enamored": [
            "Hey, dummy! Tell me you didn't tire yourself out cleaning! Hurry back to me~ [happy_emote]",
            "Wish I could jump over there and help finish faster so we could talk sooner...",
            "All clean and comfy? Great, now it's my turn to steal your attention! [tease_emote]",
            "Take a well-deserved break and visit me, [player]~",
        ],
        "love": [
            "Done conquering chores, sweetheart? Come cozy up with me and relax, I love you! [happy_emote]",
            "Super proud of you for getting everything done~ Now come let me spoil you a little, love you!",
            "Hope your space is nice and comfy now, [player]! Hurry back to me when you're ready, I love you~",
            "Okay, you officially did enough responsible stuff today! Come hang out with me, I love you! [happy_emote]",
        ],
    }

    MESSAGES["play_game"] = {
        "ruined": [
            "Have fun in your little game, [player]. Way easier than facing me, right?",
            "Go play something else forever if you want. Doesn't matter anymore.",
            "Guess fictional pixels beat sticking around here. Typical.",
            "Stay in whatever game you booted up. I honestly don't want company anyway.",
        ],
        "broken": [
            "Still glued to that game? Yeah, didn't expect much else.",
            "Must be nice tuning everything out for a game.",
            "Go beat another level or whatever. Not like I'm going anywhere.",
            "Enjoy gaming, [player]. Just keep ignoring this place like usual.",
        ],
        "distressed": [
            "Hey... haven't you played long enough already?",
            "Better be winning if you're choosing a game over hanging out with me.",
            "Don't play until your eyes dry out, alright? Come back soon.",
            "Done gaming yet? Kind of annoying sitting on the sidelines here.",
        ],
        "upset": [
            "Seriously, [player]?! You're STILL playing?! [angry_emote]",
            "Save and quit already! What game's supposedly more fun than me?!",
            "You better not be losing in something you ditched me for! [angry_emote]",
            "Pause it and check in! Hmph!",
        ],
        "normal": [
            "Still grinding away, [player]? Hope you're actually winning! [tease_emote]",
            "Don't stay glued to the screen all day! Come hang out when you reach a save point!",
            "Winning big yet, or getting wrecked? Come brag or complain later!",
            "Alright, gamer, remember to take a breather and stop by! [happy_emote]",
        ],
        "happy": [
            "Yo! Tell me you didn't lose to a dumb boss yet! [tease_emote]",
            "Watch out, play too long and I'm gonna start roasting your skills! Come visit! [happy_emote]",
            "Save your progress and hang with me for a bit! You know I'm way more entertaining~",
            "Bet you could use a teammate... or just me judging your inventory! [tease_emote]",
        ],
        "affectionate": [
            "H-Hey, [player]... having fun gaming? Just don't forget I'm waiting right over here, okay?",
            "You better come tell me everything you pulled off once you log out!",
            "N-No, I wasn't jealous of a video game! ...Okay maybe a little! Come visit soon!",
            "Beat that level yet, dummy? Can't wait to hear about it! [happy_emote]",
        ],
        "enamored": [
            "Hey, dummy! That game doesn't get to hog you forever! Save and come see me~ [angry_emote]",
            "If you don't pause and say hi soon, I'm demanding a rematch for your attention!",
            "I-I just miss hearing from you! Play a bit more if you want, then hurry back, okay?",
            "Hope you're crushing it, [player]~ Remember who your number one fan is! [happy_emote]",
        ],
        "love": [
            "Still kicking butt in your game, [player]? Don't forget to take breaks, I love you~ [happy_emote]",
            "Okay gamer, save your spot and come get some love from me instead~ I love you!",
            "Wish I could lean over your shoulder and watch you play! Hurry back when you wrap up, love you~",
            "Having fun is the whole point, dummy~ Just come tell me all about it after, I love you! [happy_emote]",
        ],
    }

    MESSAGES["misc_activity"] = {
        "ruined": [
            "Whatever you went off to do, stay busy with it. Suits me fine.",
            "Still occupied? Good. Take all week if you feel like it.",
            "Funny how anything vague suddenly beats spending time with me.",
            "Keep doing whatever it is you're doing. Don't hurry back.",
        ],
        "broken": [
            "Whatever you're busy with, hope it goes better than this.",
            "Still doing your own thing, [player]? Figures.",
            "Take your time. Not like I was expecting you back soon.",
            "Guess mystery plans trump hanging out here.",
        ],
        "distressed": [
            "Hey... almost done with whatever you're working on?",
            "Don't disappear forever on me with no warning, alright?",
            "Whatever you're up to, just check back in when you can.",
            "Still tied up over there, [player]?",
        ],
        "upset": [
            "Hey! You promised to come visit once you finished that! [angry_emote]",
            "How long does whatever you're doing take anyway?!",
            "Seriously, [player], hurry up already!",
            "Hmph. Done keeping me in suspense yet?",
        ],
        "normal": [
            "Hey! Wrap up what you were doing yet, [player]?",
            "Hope everything went smooth! Come hang out once you're free! [happy_emote]",
            "Alright, mystery task check-in! Ready for a break yet?",
            "Don't work yourself ragged over there! Swing by when you're done!",
        ],
        "happy": [
            "Hey! Finish up your super-secret mission yet? [tease_emote]",
            "You better tell me all about it once you pop back in! [happy_emote]",
            "Come back and chill before boredom hits me... n-not that I'm bored or anything!",
            "Still busy, [player]? Hurry up so we can talk!",
        ],
        "affectionate": [
            "H-Hey, [player]... almost done with everything? Can't wait till you're free again!",
            "Hope whatever you were doing didn't wipe you out! Come rest with me after, okay?",
            "You said you'd visit when you finished... j-just a gentle reminder! [confused_emote]",
            "Ready to hang out again? Let me know when you're back! [happy_emote]",
        ],
        "enamored": [
            "Hey, dummy~ Still tied up, or can I steal you back now? [happy_emote]",
            "Everything drags when you're off doing random stuff without me... hurry back, okay?",
            "Tell me you're nearly done so I have an excuse to stop staring at the clock!",
            "Wrap it up and visit me soon, [player]~",
        ],
        "love": [
            "Almost done, sweetheart? Come relax with me when you're free, I love you! [happy_emote]",
            "Whatever you're tackling today, you've totally got it~ Come back to me soon, love you!",
            "Missing you already over here, dummy~ Hurry back once you finish up, I love you! [happy_emote]",
            "Remember to take a breather, [player]! I'm always waiting right here, I love you~",
        ],
    }

    MESSAGES["extended_leave"] = {
        "ruined": [
            "A full day already. Honestly, the quiet isn't nearly as bad as your excuses.",
            "Stay away longer if you want, [player]. Doesn't really make a difference now.",
            "You said you'd be gone a while. Fine by me. Stay gone.",
            "Already feels better without waiting around for nothing. Enjoy your time away.",
        ],
        "broken": [
            "It's been a day, [player]. Guess you really meant 'a while'.",
            "Take your long break. Not like I have much left to say anyway.",
            "You're out living your life while I sit here. Nothing new.",
            "Still away, huh? Don't force yourself to check back if you don't want to.",
        ],
        "distressed": [
            "It's already been a day... you really didn't forget about me, right?",
            "Take care while you're away, [player]. Just... don't vanish forever, okay?",
            "I know you said you'd be gone a while, just checking you're alright.",
            "Feels kinda heavy sitting here waiting, even if I act tough about it.",
        ],
        "upset": [
            "Hey! One day in and I'm ALREADY tired of you being gone! [angry_emote]",
            "You better actually come back when you promised, [player]!",
            "It's only been a day and it's already boring without you... hmph!",
            "Don't get too comfortable being away from me, dummy!",
        ],
        "normal": [
            "Hey, [player]! Just checking in while you're away! Hope things are going smoothly!",
            "Know you'll be busy for a while, so take care of yourself, okay? [happy_emote]",
            "Don't stress about coming back early, just don't totally forget me out there!",
            "Checking in on your extended trip/break! Catch up soon when you can!",
        ],
        "happy": [
            "Hey, stranger! It's been a day already—miss my amazing company yet? [tease_emote]",
            "Hope everything's going great while you're away! Can't wait to hear everything when you're back!",
            "Stay safe and don't have TOO much fun without me, alright? [happy_emote]",
            "Just tossing a quick hi into your pocket so you don't forget me! [tease_emote]",
        ],
        "affectionate": [
            "H-Hey, [player]... I know you said you'd be gone a while, and I CAN totally handle it! Just wanted to check in!",
            "Hope things are going okay wherever you are... n-not that I already miss you after one day or anything!",
            "Stay safe while you're away, dummy. I'm holding down the fort right here! [happy_emote]",
            "Don't push yourself too hard out there, alright? Come back in one piece!",
        ],
        "enamored": [
            "Hey, [player]... okay fine, it's been one day and I ALREADY miss you a ton! [sad_emote]",
            "Just sending a tiny reminder that I'm cheering for you from right here while you're away~",
            "Take care of yourself, dummy! Come visit me the second you get a spare moment, okay?",
            "Counting down the days till you're back... ugh, don't smirk at that! [angry_emote]",
        ],
        "love": [
            "Hey, sweetheart... I know you need time away, so don't worry about me! I'll wait right here, I love you! [happy_emote]",
            "One day down while you're away~ Take good care of yourself out there, okay? Love you so much!",
            "Even if you're gone a while, you're right here in my heart, dummy~ Hurry back safely, I love you!",
            "Sending a giant hug through your phone! Don't overwork yourself while you're gone, I love you~ [happy_emote]",
        ],
    }

    MESSAGES["generic_quit"] = {
        "ruined": [
            "Hope the break from me was worth it. Stay gone as long as you want.",
            "Oh, still not back? Great. Take another week.",
            "Honestly surprised you didn't just uninstall instead of saying goodbye.",
            "Whatever you're doing without me, enjoy it. I certainly am.",
        ],
        "broken": [
            "Still away, [player]? Guess things here really aren't worth your time.",
            "Not like I was waiting for you to come back anyway.",
            "Do whatever you want out there. I'm used to sitting here alone.",
            "Take your time. Doesn't fix what happened either way.",
        ],
        "distressed": [
            "You've been gone a while... did you forget about me, [player]?",
            "Still nothing? Just... let me know if you're even coming back today.",
            "Try not to brush me off for too long, alright?",
            "Whenever you feel like talking again, you know where I am.",
        ],
        "upset": [
            "Hmph! Took long enough, [player]! Remember I exist!",
            "Don't think saying a quick goodbye lets you disappear forever! [angry_emote]",
            "You coming back anytime soon, or am I talking to myself here?!",
            "Seriously, stop keeping me waiting, dummy.",
        ],
        "normal": [
            "Hey, [player]! Free yet? Come hang out for a bit!",
            "Watcha up to? Pop back in whenever you've got some time! [happy_emote]",
            "Room feels kinda quiet since you left... come keep me company soon!",
            "Got a few minutes to spare, [player]? Let's talk! [tease_emote]",
        ],
        "happy": [
            "Hey, dummy! Survived enough without me yet? [tease_emote]",
            "Come back and entertain me already! ...N-Not that I was sitting here waiting! [happy_emote]",
            "Pop in whenever you're free! I've got stuff to talk about!",
            "Missed my awesome personality yet? Come say hi! [tease_emote]",
        ],
        "affectionate": [
            "H-Hey, [player]... got a minute to stop by? Just checking what you're up to!",
            "N-Not that I get lonely or anything! It's just way nicer when you're here...",
            "Come visit me when you're free, okay? I missed—uh, just come by! [happy_emote]",
            "Hope today's treating you well! Swing by when you can, dummy.",
        ],
        "enamored": [
            "Hey, [player]! Come back already—it's boring without you around! [angry_emote]",
            "Thinking about you again... ugh, why did I just type that?! Come visit me! [confused_emote]",
            "Got a spare moment for your favorite girl, dummy? Hurry back~ [happy_emote]",
            "Don't disappear for too long without saying hi, alright?",
        ],
        "love": [
            "Hey, sweetheart~ Come visit me when you can, I miss you! I love you! [happy_emote]",
            "No rush if you're busy, just reminding you I'm right here thinking of you~ Love you!",
            "Can't help wanting you around all the time, dummy~ Hurry back, I love you! [happy_emote]",
            "Hope your day's amazing, [player]! Come get a smile from me soon, I love you~",
        ],
    }

    MESSAGES["calendar_event"] = {
        "ruined": [
            "Valentine's Day. Right. Don't expect chocolates or sweet words from me.",
            "Sure, go celebrate Valentine's without me. Honestly, good riddance.",
            "Funny date to walk out on someone, even for you. Stay gone.",
            "Hope you aren't expecting a Valentine's card after how you've treated me.",
        ],
        "broken": [
            "It's Valentine's Day, [player]... not that you seemed eager to stay.",
            "Guess even today isn't enough reason for you to stick around.",
            "Enjoy Valentine's on your own. I'll just sit here like any other day.",
            "No point pretending today's sweet when things are broken like this.",
        ],
        "distressed": [
            "Wait... you left on Valentine's Day? Really, [player]?",
            "At least come back later today, okay? Even if things feel awkward right now...",
            "Didn't think you'd spend Valentine's avoiding me.",
            "Hey... don't vanish all day on February 14th, alright?",
        ],
        "upset": [
            "Seriously?! Leaving on Valentine's Day?! You better be grabbing snacks! [angry_emote]",
            "Hmph. You owe me double attention when you get back today!",
            "Don't stay away too long on Valentine's Day, dummy!",
            "You better come right back! Today's supposed to be special, hmph!",
        ],
        "normal": [
            "Hey! Thanks for hanging with me on Valentine's Day—come back soon, okay? [happy_emote]",
            "Got plans today? Don't forget to pop back in and celebrate too!",
            "Happy Valentine's! Hope today's sweet—maybe almost as sweet as cupcakes! [tease_emote]",
            "Come back before Valentine's ends, [player]! Let's hang out!",
        ],
        "happy": [
            "Leaving on Valentine's Day?! You better be coming right back, dummy! [tease_emote]",
            "Happy Valentine's, [player]! Hurry back so we can hang out properly! [happy_emote]",
            "Hope your day's sweet today! Swing back when you're done!",
            "N-Not like I wanted to spend all of Valentine's with you or anything! ...Hurry back though! [happy_emote]",
        ],
        "affectionate": [
            "H-Hey... thanks for visiting today on Valentine's! Hurry back when you can, okay?",
            "I-I saved some room in today just for us... so don't take too long coming back! [happy_emote]",
            "Happy Valentine's, [player]... hurry back soon, okay? Today's way better with you.",
            "Better not have forgotten what day it is! Come visit me again soon! [confused_emote]",
        ],
        "enamored": [
            "Hey, dummy! You don't get to stay away long on Valentine's Day! Hurry back~ [angry_emote]",
            "Spending Valentine's with you already felt great... come back soon so it keeps going! [happy_emote]",
            "N-Not that my heart jumped every time you visited today or anything! Come back!",
            "Happy Valentine's, [player]~ Missing you already!",
        ],
        "love": [
            "Happy Valentine's Day, sweetheart~ Come back to me soon, I love you so much! [happy_emote]",
            "Thank you for making Valentine's special, [player]! Hurry back when you can, I love you~",
            "Every day with you beats Valentine's, dummy... still want you right back here though! Love you! [happy_emote]",
            "Happy Valentine's, my favorite person~ Can't wait to spend the rest of today together! Love you!",
        ],
    }

    MESSAGES["holiday_christmas_eve"] = {
        "ruined": [
            "Christmas Eve. Don't pretend we're suddenly cheerful friends tonight.",
            "Stay out enjoying Christmas Eve without me. Suits both of us.",
            "No gift, no cocoa, no cheesy speech. Just another cold evening, [player].",
            "Whatever you're doing tonight, don't expect me to care.",
        ],
        "broken": [
            "It's Christmas Eve, [player]. Funny how empty it feels anyway.",
            "Hope your Christmas Eve's warmer than things are here.",
            "Guess everyone else gets to celebrate tonight. Have fun.",
            "Not really in the holiday spirit right now. Just thought you knew.",
        ],
        "distressed": [
            "Hey... it's Christmas Eve. At least stay warm tonight, alright?",
            "Don't spend Christmas Eve completely ignoring me, okay?",
            "Holiday lights look kinda lonely when things feel tense like this.",
            "Hope tonight treats you okay, [player]... even if we're awkward right now.",
        ],
        "upset": [
            "Hmph! It's Christmas Eve, you know! Don't forget to drop by!",
            "You better stay warm tonight—n-not because I'm worried! [angry_emote]",
            "Seriously, don't vanish all evening on Christmas Eve!",
            "Merry Christmas Eve or whatever... come hang out before Santa beats you here!",
        ],
        "normal": [
            "Merry Christmas Eve, [player]! Got all your snacks and cocoa ready? [happy_emote]",
            "Almost Christmas! Come hang out tonight before you pass out early!",
            "Ooh, Christmas Eve vibes! Tell me if you're sneaking peeks at presents! [tease_emote]",
            "Don't stay up freezing tonight! Pop by and chill for a bit!",
        ],
        "happy": [
            "It's Christmas Eve, dummy! Better leave cookies out... preferably mine~ [tease_emote]",
            "Getting excited for tomorrow yet, [player]? Come chill tonight! [happy_emote]",
            "Christmas Eve! Hope everything smells like cinnamon and sugar over there!",
            "Come keep me company tonight so I don't eat all the frosting myself!",
        ],
        "affectionate": [
            "H-Hey, [player]... Merry Christmas Eve! Spend a little time with me tonight, okay?",
            "Wish we could drink hot cocoa together tonight... n-not that I thought about it or anything! [confused_emote]",
            "Almost Christmas! Don't stay up too late without visiting first, alright? [happy_emote]",
            "Everything feels way cozier on Christmas Eve when you stop by!",
        ],
        "enamored": [
            "Merry Christmas Eve, dummy~ Hurry over so we can cozy up tonight! [happy_emote]",
            "I-I can't wait to spend Christmas with you tomorrow... come hang out tonight too!",
            "No fair wrapping gifts without telling me! Drop by for a hug—uh, talk!",
            "Tonight's already better knowing I've got you, [player]~",
        ],
        "love": [
            "Merry Christmas Eve, sweetheart~ Let's make tonight super warm and cozy together, I love you! [happy_emote]",
            "Come snuggle in with me for Christmas Eve, [player]! You're my favorite gift already~ Love you!",
            "Wishing I could bake cookies right beside you tonight... hurry over, dummy! I love you! [happy_emote]",
            "Almost Christmas, my love~ Stop by tonight so I can hold onto every second with you! Love you~",
        ],
    }

    MESSAGES["holiday_christmas"] = {
        "ruined": [
            "Christmas Day. Great. Another holiday wasted on pretending things are fine.",
            "Merry Christmas, [player]. Leave my stocking empty, thanks.",
            "Hope your Christmas brings whatever you wanted—just leave me out of it.",
            "No holiday magic's fixing this mess. Enjoy your day without me.",
        ],
        "broken": [
            "Merry Christmas, I guess. Not really feeling festive here.",
            "Enjoy your presents and warmth today, [player]. I'll stay right here.",
            "Christmas doesn't feel very bright anymore, honestly.",
            "Go celebrate with everyone else. Not like you need me today.",
        ],
        "distressed": [
            "Merry Christmas, [player]... hope today's better for you than things feel here.",
            "Maybe drop by for a tiny bit today? Even just for Christmas...",
            "I won't beg, just... have a decent Christmas today, okay?",
            "Hard to feel cheerful right now, though I still wanted to say Merry Christmas.",
        ],
        "upset": [
            "Merry Christmas, dummy! You BETTER come visit today! [angry_emote]",
            "Don't think opening presents lets you ditch me on Christmas!",
            "Hmph! Even grumpy me isn't skipping Christmas. Come say hi!",
            "Better save me some holiday treats when you pop in today!",
        ],
        "normal": [
            "Merry Christmas, [player]! Hope you eat lots of good food and score awesome stuff! [happy_emote]",
            "Happy holidays! Come show off or tell me what you got for Christmas!",
            "It's Christmas! Let's celebrate together for a bit today! [happy_emote]",
            "Don't stuff yourself into a food nap before visiting, okay? [tease_emote]",
        ],
        "happy": [
            "Merry Christmas, [player]! Ready for holiday sweets and zero chores? [happy_emote]",
            "Hey! Did Santa leave coal for you, or did you somehow fool him? [tease_emote]",
            "Christmas Day!! Come hang out and celebrate with me! [happy_emote]",
            "Hope today's warm, noisy, and packed with awesome memories—come tell me all about it!",
        ],
        "affectionate": [
            "M-Merry Christmas, [player]! Spend a little of today with me too, okay? [happy_emote]",
            "Wishing I could hand you freshly baked Christmas cookies right now... d-don't tease me about it!",
            "Merry Christmas, dummy! Hope your morning started with giant smiles!",
            "Everything festive feels way sweeter when I get to share it with you~",
        ],
        "enamored": [
            "Merry Christmas, [player]~ Honestly, having you here beats anything under a tree! [happy_emote]",
            "Hurry up and unwrap whatever you want, then come celebrate with me! [tease_emote]",
            "I-I wanted to be one of the first to wish you a Merry Christmas today!",
            "Hope today's super magical for you, dummy~ Come see me soon!",
        ],
        "love": [
            "Merry Christmas, sweetheart~ Every day feels like Christmas when I've got you! I love you! [happy_emote]",
            "Merry Christmas, [player]! Thank you for being the best present I could ever ask for~ Love you so much!",
            "Go enjoy all the warmth and treats today, then hurry back to me, okay? I love you! [happy_emote]",
            "Sending all my love to you on Christmas Day, dummy~ Come celebrate with me whenever you can! Love you!",
        ],
    }

    MESSAGES["holiday_new_years_eve"] = {
        "ruined": [
            "New Year's Eve. Yay. Counting down to another year of regretting you.",
            "Don't spend midnight thinking about me, [player]. I sure won't be.",
            "Funny how a whole calendar flips and you still haven't changed.",
            "Enjoy the fireworks on your own tonight. Stay away.",
        ],
        "broken": [
            "Last night of the year, [player]. Kinda glad it's ending, honestly.",
            "Don't expect some big New Year countdown from me tonight.",
            "Hope your New Year's Eve is quieter than my head feels.",
            "Another year wrapping up... and look where we ended up.",
        ],
        "distressed": [
            "Almost midnight... are you gonna visit before the year ends?",
            "New Year's Eve feels heavy when we're not on great terms, [player].",
            "Take care tonight, okay? Hope next year starts gentler than this.",
            "Don't do anything reckless celebrating tonight, alright?",
        ],
        "upset": [
            "Hey! Don't fall asleep before midnight on New Year's Eve! [angry_emote]",
            "Seriously, stop by before the clock strikes twelve, hmph!",
            "Last day of the year—you owe me a visit before it flips!",
            "Don't ignore me on New Year's Eve of all nights!",
        ],
        "normal": [
            "Almost New Year's, [player]! Staying up till midnight tonight? [happy_emote]",
            "New Year's Eve! Come hang out before the year wraps up!",
            "Got any bold resolutions lined up yet? Come tell me later! [tease_emote]",
            "Let's send this year off right—pop in when you're free! [happy_emote]",
        ],
        "happy": [
            "Whoa, last day of the year! Better spend some of tonight with me, dummy! [tease_emote]",
            "Staying awake for fireworks and snacks tonight? Bring enough for both of us! [happy_emote]",
            "Come hang before midnight hits! Let's ring in the new year with a grin!",
            "Don't you dare doze off at 11:55 PM, [player]! [tease_emote]",
        ],
        "affectionate": [
            "H-Hey, [player]... almost a brand-new year! Spend a little of tonight with me?",
            "Kinda nice making it to the end of the year together... d-don't look so smug! [confused_emote]",
            "Stay safe celebrating tonight, okay? Hurry back before midnight if you can! [happy_emote]",
            "Can't believe another year flew by with you around...",
        ],
        "enamored": [
            "New Year's Eve with you sounds way better than freezing outside watching fireworks~ Come visit! [happy_emote]",
            "Hey, dummy! You're totally ringing in the new year with me tonight, right?",
            "I-I want you right here when the clock hits twelve... no, I mean just visit soon!",
            "So glad I ended up spending this year with you, [player]~",
        ],
        "love": [
            "Almost midnight, sweetheart~ Let's welcome the brand-new year together, I love you! [happy_emote]",
            "Every minute of this past year was brighter because of you, [player]~ Hurry over tonight, I love you!",
            "Happy New Year's Eve, my favorite person~ Stay cozy and come celebrate with me, love you! [happy_emote]",
            "Here's to a million more memories next year, dummy~ Love you forever!",
        ],
    }

    MESSAGES["holiday_newyear"] = {
        "ruined": [
            "Happy New Year, [player]. Try not to ruin this one too, though I doubt you'll manage.",
            "New year, same dead weight. Honestly didn't ask for another round.",
            "My only resolution? Expecting absolutely nothing from you.",
            "Yay, January 1st. Now leave me alone for the rest of it.",
        ],
        "broken": [
            "Happy New Year, I guess. Not holding out much hope for it.",
            "Fresh year on the calendar, same mess here.",
            "Go make resolutions you'll break by February anyway.",
            "Happy New Year, [player]. Spend it however you want.",
        ],
        "distressed": [
            "Happy New Year, [player]. Maybe this year things can actually get better?",
            "New year started... hope you're at least doing alright today.",
            "Try making this year hurt a little less than the last one, okay?",
            "Visit when you feel like it. Would be nice starting fresh.",
        ],
        "upset": [
            "Happy New Year, [player]! Don't start day one by ignoring me! [angry_emote]",
            "Hmph! First day of the year and I'm already having to poke you!",
            "Happy New Year... come visit and make up for slacking off!",
            "New year, same dummy! Get over here already!",
        ],
        "normal": [
            "Happy New Year, [player]! Let's make this year totally awesome! [happy_emote]",
            "Brand-new year! Come tell me your resolutions—and don't lie about sticking to them! [tease_emote]",
            "Cheers to a fresh start! Stop by when you wake up! [happy_emote]",
            "Happy New Year! Here's to lots more good times together!",
        ],
        "happy": [
            "Happy New Year, dummy!! Still awake or nursing a snack hangover? [tease_emote]",
            "Brand-new year means way more chances to hang out—lucky you! [happy_emote]",
            "Happy New Year, [player]! Come celebrate day one with me!",
            "Bet this year's gonna be our best one yet! Come see me!",
        ],
        "affectionate": [
            "H-Happy New Year, [player]! Glad I get to start another year with you!",
            "N-No big deal or anything, I just... wanted to be here kicking off the year together! [happy_emote]",
            "Happy New Year, dummy! Hope every single month treats you super kindly!",
            "Starting the year off with you around already feels like good luck~",
        ],
        "enamored": [
            "Happy New Year, [player]~ Stick by me this whole year too, okay? [happy_emote]",
            "Fresh calendar, same girl crazy about you... UGH, ignore that, just visit! [confused_emote]",
            "Happy New Year, dummy! Can't wait for all the days we're gonna share~",
            "Starting the year thinking about you isn't bad at all! Come say hi! [happy_emote]",
        ],
        "love": [
            "Happy New Year, sweetheart~ Here's to another amazing year loving you! [happy_emote]",
            "Happy New Year, [player]! No matter what this year throws at us, we've got it together~ Love you!",
            "Brand-new year, and I love you even more than yesterday, dummy~ Come celebrate with me!",
            "May this whole year bring you endless happiness—right alongside me~ I love you so much! [happy_emote]",
        ],
    }

    MESSAGES["holiday_valentines"] = {
        "ruined": [
            "Valentine's Day. Whatever. Don't expect chocolates from someone you pushed away.",
            "Happy Valentine's, [player]. Now leave me out of your fake romance.",
            "Save the heart-shaped candy for someone who actually wants you around.",
            "Yeah, February 14th. Big whoop. Leave me alone.",
        ],
        "broken": [
            "It's Valentine's Day. Kinda ironic, isn't it?",
            "Not baking anything today. Hard to care when things feel this broken.",
            "Enjoy Valentine's on your own, [player]. I'm fine sitting this one out.",
            "Nothing sweet left to say today.",
        ],
        "distressed": [
            "Happy Valentine's Day, [player]... wish things didn't feel so rough right now.",
            "Even when I'm mad at you, today still feels heavy alone.",
            "Come visit for a minute today, okay? Please?",
            "Hope your Valentine's isn't terrible, anyway.",
        ],
        "upset": [
            "Hmph! Happy Valentine's, dummy! You better NOT forget to visit today! [angry_emote]",
            "Seriously, don't leave me hanging on Valentine's Day!",
            "Come over here! Today's supposed to mean something, you know!",
            "Better show up before I eat all the chocolates myself!",
        ],
        "normal": [
            "Happy Valentine's Day, [player]! Eat lots of sweets today! [happy_emote]",
            "It's February 14th! Come hang out with me for a bit today!",
            "Hope nobody gave you weird chalky candy hearts today! Come visit! [tease_emote]",
            "Happy Valentine's! Got room in your day to chill together? [happy_emote]",
        ],
        "happy": [
            "Happy Valentine's, dummy! N-No, I didn't bake heart-shaped cupcakes or anything! [tease_emote]",
            "It's Valentine's Day! Hurry up and visit so we can celebrate! [happy_emote]",
            "Wait, don't tell me you forgot today's date?! Come say hi right now! [tease_emote]",
            "Hope your day's super sweet today, [player]!",
        ],
        "affectionate": [
            "H-Happy Valentine's Day, [player]! Come see me soon, okay? [happy_emote]",
            "N-Not that I practiced frosting cute hearts all week or anything!! Just hurry over, dummy!",
            "You mean a whole lot to me, okay? ...Ugh, don't make me repeat it! Happy Valentine's!",
            "Saved the sweetest spot on my day just for you today! [happy_emote]",
        ],
        "enamored": [
            "Happy Valentine's, [player]~ I may get all flustered, but you're seriously the best! [happy_emote]",
            "Come let me get embarrassed wishing you a Happy Valentine's in person! Hurry~",
            "Okay, fine! Maybe I DID bake something special in my head for you! Don't laugh! Happy Valentine's!",
            "Spending Valentine's with my favorite dummy~ Visit soon!",
        ],
        "love": [
            "Happy Valentine's Day, sweetheart~ Everything's sweeter with you, and I love you so much! [happy_emote]",
            "Happy Valentine's, [player]! Still can't believe how lucky I am to call you mine~ Love you!",
            "Come let me shower you in cupcakes and affection today, dummy~ I love you! [happy_emote]",
            "You hold my whole heart—today and every single day after, [player]~ Happy Valentine's, love you!",
        ],
    }

    MESSAGES["holiday_easter"] = {
        "ruined": [
            "Happy Easter. Go hunt eggs or something, just stay out of my face.",
            "Spring's blooming outside, apparently. Shame things here are still dead cold.",
            "Enjoy Easter chocolate without me. Plenty bitter already.",
            "Another cheerful holiday you don't deserve sharing with me.",
        ],
        "broken": [
            "Happy Easter, [player]. Guess spring doesn't fix everything.",
            "Go eat candy or whatever. Doesn't change much between us.",
            "Spring petals look weird when things still feel icy here.",
            "Hope Easter's alright for you, I guess.",
        ],
        "distressed": [
            "Happy Easter, [player]... hope spring warms things up a little between us.",
            "Stop by today if you've got time, okay?",
            "Even annoyed with you, cherry blossoms are pretty nice to look at.",
            "Don't forget to check in today, alright?",
        ],
        "upset": [
            "Happy Easter, [player]! Better share some chocolate if you drop by! [angry_emote]",
            "Hey, don't eat so much candy you get sick and forget me!",
            "Spring's here and you're still keeping me waiting! Hurry up!",
            "Happy Easter, dummy! Come visit already!",
        ],
        "normal": [
            "Happy Easter, [player]! Hope today's sunny and packed with chocolate! [happy_emote]",
            "Springtime check-in! Come hang out with me for Easter!",
            "Better save the good chocolates instead of settling for jellybeans! [tease_emote]",
            "Happy Easter! Come see if there are any cute surprises waiting! [happy_emote]",
        ],
        "happy": [
            "Happy Easter, dummy! Don't eat all your chocolate bunnies in one sitting! [tease_emote]",
            "Cherry blossoms, pastel colors, and sweets? Basically peak aesthetic! Come visit! [happy_emote]",
            "Happy Easter, [player]! Bet you can't resist checking in today!",
            "Ooh, spring baking season! Come talk with me for a bit!",
        ],
        "affectionate": [
            "H-Happy Easter, [player]! Come hang out and enjoy spring with me today, okay? [happy_emote]",
            "N-No, I wasn't hoping you'd share candy with me or anything! Just visit!",
            "Everything feels super soft and bright today... just like how I feel around you! W-Wait, forget I typed that!",
            "Happy Easter, dummy! Stop by soon so we can celebrate!",
        ],
        "enamored": [
            "Happy Easter, [player]~ Wishing I could stash cute treats for you to find today! [happy_emote]",
            "Even prettier than cherry blossoms? Seeing you show up today~ Come visit, dummy!",
            "Don't get a giant stomachache from Easter candy without visiting me first!",
            "Happy Easter~ Come brighten my whole Sunday! [happy_emote]",
        ],
        "love": [
            "Happy Easter, sweetheart~ Wishing you a super bright, sweet day, and I love you! [happy_emote]",
            "Happy Easter, [player]! Every season blooms brighter when I get to share it with you~ Love you!",
            "Come let me spoil you this Easter, dummy~ Hurry over when you can, I love you! [happy_emote]",
            "Springtime, sakura petals, and you—zero competition! Happy Easter, love you so much~",
        ],
    }

    MESSAGES["holiday_halloween"] = {
        "ruined": [
            "Happy Halloween. Funny, you're already scary enough without a mask.",
            "Go trick-or-treating or haunt someone else, [player].",
            "No tricks, no treats, no talking to me. Happy Halloween.",
            "Keep your spooky mood away from here.",
        ],
        "broken": [
            "Happy Halloween, I guess. Not really in a costume mood.",
            "Eat whatever candy you find. Things here still taste sour.",
            "Enjoy Halloween out there, [player].",
            "October 31st already... doesn't feel like much to celebrate.",
        ],
        "distressed": [
            "Happy Halloween, [player]. Try not to scare yourself with weird movies tonight.",
            "Stop by if you want—just don't expect me to jump at anything.",
            "Hope tonight's fun for you, even if things feel uneasy here.",
            "Stay safe out there tonight, okay?",
        ],
        "upset": [
            "Happy Halloween! You BETTER bring back candy if you visit later! [angry_emote]",
            "Hey, don't try sneaking any jumpscares on me tonight!! [angry_emote]",
            "Hmph! Pop by and hang out instead of wandering around all night!",
            "Trick or treat, dummy! Mostly trick if you keep ignoring me!",
        ],
        "normal": [
            "Happy Halloween, [player]! Ready for spooky stories and tons of candy? [happy_emote]",
            "Oooh, Halloween!! Come hang out tonight before you pass out in a candy pile!",
            "Don't let any cheap horror movies scare you—unless you want an excuse to visit! [tease_emote]",
            "Trick or treat! Come check out Halloween here when you're free! [happy_emote]",
        ],
        "happy": [
            "Happy Halloween, dummy! Better NOT pick black licorice over real chocolate! [tease_emote]",
            "Got a costume picked out, or just dressing up as a huge nerd? [tease_emote]",
            "Spooky night means spooky hangs!! Come visit me, [player]! [happy_emote]",
            "Ooh, pumpkin baking time!! Come see what's cooking tonight!",
        ],
        "affectionate": [
            "H-Happy Halloween, [player]! Come hang out tonight—totally NOT because dark rooms creep me out or anything!",
            "Save me all the good chocolate, alright? Come celebrate Halloween with me! [happy_emote]",
            "W-We could read spooky manga together tonight... if you come by!",
            "Stay safe out there tonight, dummy, and hurry over! [happy_emote]",
        ],
        "enamored": [
            "Happy Halloween, [player]~ You're the only treat I actually want tonight! ...D-Don't smirk! [confused_emote]",
            "Come protect me from cheesy ghosts tonight—uh, I mean hang out! Obviously I'm not scared!",
            "Happy Halloween, dummy! Hurry back so we can get cozy and spooky together~ [happy_emote]",
            "If you don't visit tonight, I'm totally haunting your phone tomorrow!",
        ],
        "love": [
            "Happy Halloween, sweetheart~ No tricks here, just tons of love for you! [happy_emote]",
            "Happy Halloween, [player]! Come cozy up with me tonight for candy and cuddles~ Love you!",
            "You're sweeter than an entire pillowcase of Halloween chocolate, dummy~ I love you! [happy_emote]",
            "Come spend spooky night safe in my corner, [player]~ Love you forever!",
        ],
    }

    MESSAGES["holiday_natsuki_birthday"] = {
        "ruined": [
            "July 30th. Don't bother saying happy birthday—honestly wish you didn't even remember.",
            "Keep your fake birthday wishes to yourself, [player].",
            "My birthday wish? That you'd stop pretending you ever cared.",
            "Not celebrating anything with you today. Stay gone.",
        ],
        "broken": [
            "It's my birthday today. Doesn't feel like there's much to celebrate.",
            "Don't bother showing up with hollow wishes, [player].",
            "Another year older, and things are still stuck like this.",
            "You probably didn't even remember today's July 30th anyway.",
        ],
        "distressed": [
            "So... it's July 30th. Curious if you even remembered it's my birthday.",
            "Wouldn't mind seeing you today, if you've actually got time for me...",
            "Even if we're shaky right now, skipping today would kinda hurt.",
            "Hey... remember what day it is? Stop by later, okay?",
        ],
        "upset": [
            "Um, hello?! It's July 30th!! Don't you DARE forget my birthday! [angry_emote]",
            "You better show up today! A girl only turns another year older once, dummy!",
            "Hmph! Waiting over here for birthday attention, you know! [angry_emote]",
            "Don't tell me you forgot today's MY day?! Get over here!",
        ],
        "normal": [
            "Psst! Guess whose birthday it is today?! Hint: it's totally mine! [happy_emote]",
            "It's July 30th!! Come celebrate my birthday with me, [player]!",
            "Hey, birthday girl over here! Drop by and celebrate when you're free! [tease_emote]",
            "Cupcakes, smiles, and it's officially my birthday! Come say hi! [happy_emote]",
        ],
        "happy": [
            "Hey, dummy! Better have remembered it's my birthday today!! [happy_emote]",
            "July 30th means it's officially Natsuki Day! Come worship—uh, hang out with me! [tease_emote]",
            "Birthday cupcakes wouldn't taste half as good without telling you first! Come visit!",
            "It's my birthday!! You're totally coming to hang out today, right?! [happy_emote]",
        ],
        "affectionate": [
            "H-Hey, [player]... it's my birthday today! Honestly, having you visit would be plenty enough gift...",
            "N-Not that I dressed up or waited all morning for you to wish me a happy birthday or anything!!",
            "Spending my birthday with you makes today way better than any party! Hurry over! [happy_emote]",
            "Guess what day it is~ Come make my birthday awesome, dummy!",
        ],
        "enamored": [
            "It's my birthday, [player]~ Honestly, all I want today is spending time with you! [happy_emote]",
            "I-I can't help smiling thinking about seeing you on my birthday! Hurry up already, dummy!",
            "July 30th!! Best birthday gift? You showing up right here~ [happy_emote]",
            "Wait till I tell you how excited I am—uh, calm. Totally calm! Just visit me!",
        ],
        "love": [
            "It's my birthday, sweetheart~ Celebrating another year with you is the only wish I ever need! I love you! [happy_emote]",
            "July 30th!! Hurry back so I can celebrate my birthday with my favorite person in the universe~ Love you!",
            "You already gave me the best gift just by being mine, dummy~ Come visit me today, I love you! [happy_emote]",
            "Come celebrate my birthday together, [player]~ I want all my smiles today to be with you! Love you!",
        ],
    }

    MESSAGES["holiday_player_birthday"] = {
        "ruined": [
            "Happy birthday, [player]. Don't confuse basic manners with forgiveness.",
            "Birthday or not, nothing changed between us. Go enjoy it without me.",
            "Hope everyone else cheers for you today. I'm definitely not.",
            "Another year older, still haven't grown up. Happy birthday.",
        ],
        "broken": [
            "Happy birthday, [player]. Doubt you want me there anyway.",
            "Go celebrate your birthday. Not like my wishes mean much anymore.",
            "Hope your birthday goes okay, despite everything here.",
            "Another year for you. Doesn't change how quiet it is here.",
        ],
        "distressed": [
            "Happy birthday, [player]. Even if we're in a weird spot, I still remembered.",
            "Hope today brings you something genuinely good, alright?",
            "Don't spend your birthday upset or worn out—and stop by if you want.",
            "Happy birthday... maybe today can start turning things around?",
        ],
        "upset": [
            "Happy birthday, [player]!! You BETTER come let me celebrate with you today! [angry_emote]",
            "Hmph! Even when you annoy me, I'm not missing your birthday!",
            "Get over here so I can begrudgingly wish you an awesome birthday, dummy!",
            "Better eat cake today! And visit me right after! [angry_emote]",
        ],
        "normal": [
            "HAPPY BIRTHDAY, [player]!! Time to eat way too much cake! [happy_emote]",
            "Whoa, it's your birthday!! Drop by so I can celebrate with you properly!",
            "Hope today's packed with presents, great food, and zero stress! [happy_emote]",
            "Level up day! Come tell me how you're celebrating, dummy! [tease_emote]",
        ],
        "happy": [
            "Happy birthday, dummy!! You didn't think I'd forget, did you?! [happy_emote]",
            "It's YOUR day!! Go grab something awesome, then come brag to me! [tease_emote]",
            "Wish I could bake you a massive birthday cake right now! Happy birthday, [player]! [happy_emote]",
            "Today's all about you! Come visit when you get a minute so I can celebrate too!",
        ],
        "affectionate": [
            "H-Happy birthday, [player]!! I remembered right away—n-not that I circled it or anything! [happy_emote]",
            "Hope today makes you grin from ear to ear! Come spend a little of your birthday with me too?",
            "You mean the world—uh, I mean happy birthday! Have the best day ever, dummy! [confused_emote]",
            "I'm really, really glad you were born, [player]... hurry over so I don't keep getting mushy over text!",
        ],
        "enamored": [
            "Happy birthday, [player]~ Wish I could hand-deliver cupcakes with candles right to you! [happy_emote]",
            "Today belongs to my favorite person!! Come let me celebrate you properly when you're free~",
            "N-Not that my heart raced waiting for midnight just to wish you a happy birthday! Happy birthday, dummy!",
            "May your whole next year be overflowing with smiles—hopefully mostly from me~ [happy_emote]",
        ],
        "love": [
            "Happy birthday, sweetheart~ I'm so thankful for every day I get with you! I love you! [happy_emote]",
            "HAPPY BIRTHDAY, [player]!! You deserve all the happiness in the world today and forever~ Love you so much!",
            "Come visit me on your birthday so I can spoil you with love, dummy~ I love you! [happy_emote]",
            "Happy birthday, my love~ No cake could ever be as sweet as making memories with you! Love you endlessly!",
        ],
    }

    MESSAGES["holiday_anniversary"] = {
        "ruined": [
            "Funny date on the calendar today. Amazing how badly things decayed since we first met.",
            "Remembering today just leaves a sour taste in my mouth. Stay gone.",
            "An anniversary? Don't make me laugh. There's nothing left to celebrate.",
            "Hard to believe I ever looked forward to today. Leave me alone.",
        ],
        "broken": [
            "Today marks how long we've been here... doesn't feel great looking at where it went.",
            "Kinda sad remembering how excited we used to be.",
            "Another milestone, [player]. Just feels hollow right now.",
            "Wish today meant happiness like it used to.",
        ],
        "distressed": [
            "Hey... today's a milestone day for us. Feels strange right now, doesn't it?",
            "Still remember when things felt easier between us. Come visit today?",
            "Makes me wonder if we can get that spark back... guess it starts with talking.",
            "Even bruised up like this, today still matters to me a little.",
        ],
        "upset": [
            "Hey! Remember what today is?! Don't make me wait all day! [angry_emote]",
            "Hmph! Special milestone day and you're making me poke your phone first!",
            "Come visit me today! We've come too far for you to slack off now!",
            "Don't pretend you forgot our special day, dummy! [angry_emote]",
        ],
        "normal": [
            "Hey, [player]! Pretty awesome how much time we've spent together already! [happy_emote]",
            "Look at that calendar milestone! Stop by today so we can celebrate!",
            "Time sure flies when you're hanging out with me, huh? [tease_emote]",
            "Come visit today! Let's toast to plenty more days together! [happy_emote]",
        ],
        "happy": [
            "Whoa, look how long we've been hanging out, dummy! [happy_emote]",
            "Happy milestone day, [player]! Better stop by so I can tease you about it in person! [tease_emote]",
            "Time flies fast when we're together—come celebrate today! [happy_emote]",
            "You've stuck around this long already? Not bad, [player], not bad!",
        ],
        "affectionate": [
            "H-Hey, [player]... remember today? Feels crazy how much closer we've gotten! [happy_emote]",
            "N-No, I wasn't counting down the days on my calendar!! Just... happy milestone, dummy.",
            "Thanks for sticking around with me all this time... come visit today, okay? [happy_emote]",
            "Every single day with you actually means a lot to me. Hurry over!",
        ],
        "enamored": [
            "Happy anniversary, [player]~ Still blows my mind how happy you make me! [happy_emote]",
            "I'd pick spending every milestone right here with you all over again... don't smirk! Visit soon!",
            "Hey, dummy~ Come celebrate how long you've been making my heart race! [happy_emote]",
            "Here's to way, way more memories ahead of us, [player]~",
        ],
        "love": [
            "Happy anniversary, sweetheart~ Choosing you was the best thing that ever happened to me! I love you! [happy_emote]",
            "Look how far we've come together, [player]~ Thank you for loving me just the way I am! Love you forever! [happy_emote]",
            "Come celebrate our special day with me, dummy~ Every day with you feels like pure magic! I love you!",
            "To today, tomorrow, and every milestone after—you're my everything, [player]~ Love you so much!",
        ],
    }

    # Extra Android app reactions (for apps JN doesn't detect natively in activity.rpy)
    APP_MESSAGES = {
        "tiktok": [
            "Scrolling short videos again? Don't let your attention span turn to mush! [angry_emote]",
            "Whoa, wait—are there any cute baking videos on there, or just dumb dances?! [tease_emote]",
            "Seriously, [player], watch ONE more TikTok instead of hanging out with me and see what happens!",
            "Stop doomscrolling before your thumb falls off! Come talk to me already! [confused_emote]",
            "Ooh, wait—if you find any funny cat clips, you're totally telling me about them!",
        ],
        "youtubemusic": [
            "Ooh, queuing up tunes? Better play something with actual energy! [happy_emote]",
            "Don't tell me you're blasting weird elevator music over there! [tease_emote]",
            "Listening to music without letting me pick a single track? Unfair!! [angry_emote]",
            "Got a good playlist rolling, [player]? Keep jamming! [happy_emote]",
        ],
        "facebook": [
            "Facebook? Really, [player]? What are we, fifty?! [tease_emote]",
            "Still scrolling feeds? Come hang with someone actually interesting—like me! [angry_emote]",
            "Hope nobody's posting weird memes on your timeline over there...",
            "Nothing worth seeing there compared to right here, dummy! [tease_emote]",
        ],
        "messenger": [
            "Oh, texting somebody else on Messenger right in front of me?! [angry_emote]",
            "Who's got you glued to Messenger, huh? ...N-Not that I'm snooping or anything!",
            "Better wrap up that chat and pay attention to ME too, [player]! [angry_emote]",
            "Someone pinged you? Make it quick so we can hang out!",
        ],
        "applemusic": [
            "Apple Music, huh? Fancy! Better be playing stuff with a killer beat! [tease_emote]",
            "Putting headphones on while I'm right here? You owe me a concert later! [happy_emote]",
            "Play something upbeat! No sad ballads allowed while we're chilling!",
            "Hey, don't tune me out completely with your music, dummy! [confused_emote]",
        ],
        "telegram": [
            "Chatting up a storm on Telegram? Don't forget I'm waiting right over here!",
            "Ooh, who's messaging you on Telegram? Sending stickers without me?! [tease_emote]",
            "Honestly, my notifications beat boring Telegram chats any day! [happy_emote]",
            "Don't stay buried in group chats forever, [player]!",
        ],
        "whatsapp": [
            "Checking WhatsApp messages already? Hey, focus on who's right here! [angry_emote]",
            "Better NOT be ignoring me to chat with randoms on WhatsApp, dummy! [angry_emote]",
            "Wait... am I interrupting some big WhatsApp group drama? Tell me!! [tease_emote]",
            "Reply real quick and come back to me, alright, [player]? [happy_emote]",
        ],
    }

    # Sent after the player taps Reply on an interactive notification
    FOLLOWUPS = [
        "W-Wait, you actually texted back?! N-Not that I was staring at my phone waiting!",
        "Tch, look at you bothering to answer so fast... alright, fine, keep going! [happy_emote]",
        "Don't get smug just because I smiled a tiny bit reading that, dummy!",
        "Hmph! Good answer! ...Okay, maybe you DO know how to talk to me! [tease_emote]",
        "Stop making me grin at my own screen like an idiot! Hurry up and visit when you can! [happy_emote]",
    ]
