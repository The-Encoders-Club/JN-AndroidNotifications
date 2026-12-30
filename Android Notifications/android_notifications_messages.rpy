# -*- coding: utf-8 -*-
# Messages for Android Notifications (Just Natsuki)
# Each scheduled message and app reaction pairs its portrait with the original text.
# Split per category to stay clean and Ren'Py 6.99 friendly.
# Valid placeholders: [player], [happy_emote], [angry_emote], [sad_emote], [tease_emote], [confused_emote].
# Do NOT put Ren'Py display tags like {i} or {w} here; Android notifications display plain text.

init -6 python in android_notifs:
    MESSAGES = {}

    MESSAGES["school"] = {
        "ruined": [
            ("natsuki_bored", "Still stuck in class, [player]? Don't bother rushing back on my account."),
            ("natsuki_bored", "Stay at school as long as you want. Honestly, the peace and quiet is nicer anyway."),
            ("natsuki_bored", "You're probably glad to be away from me all day. Whatever. Stay there."),
            ("natsuki_bored", "Oh, look, classes aren't even over and I already don't care when you get back."),
        ],
        "broken": [
            ("natsuki_bored", "Classes dragging on, [player]? Not like coming back here changes much."),
            ("natsuki_bored", "Go focus on school or whatever. I'm not sitting here holding my breath."),
            ("natsuki_bored", "Tch. You've got your own world out there anyway. Take all day if you want."),
            ("natsuki_bored", "Still in class? Good. Gives me more time not to deal with you."),
        ],
        "distressed": [
            ("natsuki_sad", "Are your classes done yet, or are you just ignoring me today?"),
            ("natsuki_sad", "Don't pretend school is that busy all day, [player]."),
            ("natsuki_sad", "Whatever you're doing at school, just... don't keep pushing me aside."),
            ("natsuki_sad", "Classes should be wrapping up soon. Guess we'll see if you actually show up."),
        ],
        "upset": [
            ("natsuki_bored", "Hmph. Took forever today, didn't it? Are classes finally over?"),
            ("natsuki_bored", "School's gotta be done by now, [player]. Don't tell me you forgot."),
            ("natsuki_angry", "I'm not waiting around or anything, just wondering if you're free yet. [angry_emote]"),
            ("natsuki_angry", "You better not have stayed after just to slack off!"),
        ],
        "normal": [
            ("natsuki_normal", "Hey! Classes over yet, [player]? Don't melt your brain too much!"),
            ("natsuki_normal", "You survived school today? Come hang out when you're free!"),
            ("natsuki_normal", "Hope your teachers didn't pile on a ton of homework. Drop by later!"),
            ("natsuki_wink", "Finally out of class? Bet you're glad that's over. Come visit!"),
        ],
        "happy": [
            ("natsuki_wink", "Hey, nerd! Done with classes yet? [tease_emote]"),
            ("natsuki_normal", "School's gotta be out by now, right? Come tell me if anything dumb happened today!"),
            ("natsuki_wink", "Did you actually pay attention, or did you daydream the whole time? [tease_emote]"),
            ("natsuki_normal", "Classes are over, aren't they? Hurry up and visit already! [happy_emote]"),
        ],
        "affectionate": [
            ("natsuki_blushing", "H-Hey, [player]... classes are over, right? N-Not that I've been watching the clock or anything!"),
            ("natsuki_bored", "Wait, did they keep you late? Let me know when you're done, okay? [confused_emote]"),
            ("natsuki_normal", "School takes way too long... I mean, you should rest and stop by when you can!"),
            ("natsuki_normal", "Are you free yet? Even homework's more bearable if you come talk to me first! [happy_emote]"),
        ],
        "enamored": [
            ("natsuki_wink", "Hey, dummy! Tell me classes are over already! It's way too quiet without you here..."),
            ("natsuki_normal", "Hope school didn't wear you out too much, [player]. Come see me as soon as you're home!"),
            ("natsuki_blushing", "N-Not that I missed you all afternoon or anything! Just... hurry back, okay?"),
            ("natsuki_wink", "Okay, school's had you long enough. My turn now! [tease_emote]"),
        ],
        "love": [
            ("natsuki_wink", "You're finally free from school, right, [player]? Come let me cheer you up, dummy~ I love you!"),
            ("natsuki_normal", "Hey, [player]! Classes should be done by now... take a breather and come see me, okay? Love you! [happy_emote]"),
            ("natsuki_embarrassed", "Even if today was rough at school, I'm right here waiting for you~ Hurry back, I love you!"),
            ("natsuki_normal", "School doesn't get to hog all your time forever! Come say hi, I love you! [happy_emote]"),
        ],
    }

    MESSAGES["studying"] = {
        "ruined": [
            ("natsuki_bored", "Studying? Sure. Whatever keeps you busy and out of my hair."),
            ("natsuki_bored", "Go stare at your books, [player]. At least paper doesn't get tired of you."),
            ("natsuki_bored", "Don't slack off... or do. Honestly, it's your mess, not mine."),
            ("natsuki_sad", "Good luck studying, I guess. Not that it matters to me anymore."),
        ],
        "broken": [
            ("natsuki_bored", "Still hitting the books? Fine, focus on that then."),
            ("natsuki_bored", "Hope studying goes better than things have been between us lately."),
            ("natsuki_bored", "Just finish whatever you're studying. I'm not gonna interrupt you."),
            ("natsuki_bored", "Go study, [player]. It's clearly more important anyway."),
        ],
        "distressed": [
            ("natsuki_sad", "Are you actually studying, or just finding excuses not to talk to me?"),
            ("natsuki_sad", "Don't burn yourself out staring at notes all day, alright?"),
            ("natsuki_sad", "Shouldn't you be taking a quick break by now?"),
            ("natsuki_sad", "Hey... when you're done studying, are you at least gonna stop by?"),
        ],
        "upset": [
            ("natsuki_angry", "Hmph. You better actually be studying and not procrastinating!"),
            ("natsuki_angry", "Studying for that long isn't healthy, [player]. Look up for five seconds! [angry_emote]"),
            ("natsuki_angry", "Wait, did you really ditch me for textbooks? Fine. Better get an A!"),
            ("natsuki_bored", "Done memorizing stuff yet? You owe me some attention after this."),
        ],
        "normal": [
            ("natsuki_normal", "Hey! Still buried in your notes, [player]? Don't fall asleep on them!"),
            ("natsuki_normal", "Brain fried from studying yet? Come take a break when you finish!"),
            ("natsuki_wink", "You're actually focusing, right? Don't let me catch you slacking off! [tease_emote]"),
            ("natsuki_normal", "Hey, good job sticking with it! Drop by once your head stops spinning."),
        ],
        "happy": [
            ("natsuki_wink", "Alright, genius, take a tiny break from studying! [tease_emote]"),
            ("natsuki_normal", "Did you actually learn something, or are you just reading manga between pages?"),
            ("natsuki_normal", "Hey! Shooing you away earlier doesn't mean stay gone forever! Come hang out soon! [happy_emote]"),
            ("natsuki_wink", "Bet you earned a break by now, [player]! Come tell me you survived it."),
        ],
        "affectionate": [
            ("natsuki_blushing", "H-Hey, [player]... you're taking breaks and drinking water while studying, right? Not that I'm fussing over you!"),
            ("natsuki_normal", "Studying this long sounds brutal... come let me distract you once you're done, okay?"),
            ("natsuki_embarrassed", "You're working really hard, aren't you? I'm proud of you! N-Now don't let it go to your head!"),
            ("natsuki_normal", "Almost done studying? Just hearing from you a bit would be... nice."),
        ],
        "enamored": [
            ("natsuki_bored", "Okay, dummy, even smart people need a break! Come see me for a minute! [confused_emote]"),
            ("natsuki_normal", "If you fall asleep face-first in your notes I'm totally laughing at you! ...Just come back safe, okay?"),
            ("natsuki_blushing", "I-I just wanted to check if you're still alive under all that studying! Come visit me when you're free!"),
            ("natsuki_normal", "You're doing great, [player]~ Hurry and finish up so I get you back!"),
        ],
        "love": [
            ("natsuki_normal", "Hey, dummy! Time for a study break~ I'm cheering for you, okay? Love you! [happy_emote]"),
            ("natsuki_embarrassed", "Don't stress your brain too hard, [player]! You've got this, and I love you~"),
            ("natsuki_normal", "Once you close those books, you're all mine for a bit, got it? I love you! [happy_emote]"),
            ("natsuki_embarrassed", "I'm really proud of how hard you try, [player]... hurry back so I can tell you properly! Love you~"),
        ],
    }

    MESSAGES["morning_food"] = {
        "ruined": [
            ("natsuki_bored", "Eat breakfast or skip it, [player]. Not my problem anymore."),
            ("natsuki_bored", "Hope your toast burns. Have a nice morning."),
            ("natsuki_bored", "Still stuffing your face? Take your time. Really."),
            ("natsuki_bored", "Whatever you're eating this morning, choke on the leftovers of your guilt instead."),
        ],
        "broken": [
            ("natsuki_bored", "Finished breakfast yet? Just checking, not that I care."),
            ("natsuki_bored", "Eat something before you ruin the rest of your day too."),
            ("natsuki_bored", "Hope breakfast is decent, at least. Doesn't fix anything else."),
            ("natsuki_bored", "Take your time eating, [player]. I'm fine right where I am."),
        ],
        "distressed": [
            ("natsuki_sad", "Are you eating a real breakfast, or just coffee and garbage?"),
            ("natsuki_sad", "You better actually eat something in the morning, [player]. Don't test me."),
            ("natsuki_sad", "Done with breakfast yet? Let me know if you feel like showing up."),
            ("natsuki_sad", "Don't skip morning meals. Even I'm not letting you be that dumb."),
        ],
        "upset": [
            ("natsuki_bored", "Eat up already, [player]. You get cranky when you're hungry... more than usual."),
            ("natsuki_angry", "Hey, did you eat something proper or just junk? Answer me! [angry_emote]"),
            ("natsuki_bored", "Finished breakfast? Hurry back, hmph."),
            ("natsuki_angry", "I'm not nagging you! Just eat properly before coming back, dummy."),
        ],
        "normal": [
            ("natsuki_normal", "Morning, [player]! Better have eaten a real breakfast and not just sugar!"),
            ("natsuki_normal", "Grabbing a quick bite? Tell me what you had when you get back!"),
            ("natsuki_wink", "Nothing beats a good breakfast! ...Wait, cupcakes totally count if I baked them! [tease_emote]"),
            ("natsuki_normal", "Fuel up for the day, [player]! See ya once you're done eating."),
        ],
        "happy": [
            ("natsuki_wink", "Done devouring breakfast yet, [player]? Don't leave crumbs everywhere! [tease_emote]"),
            ("natsuki_normal", "Hope breakfast was good! Obviously still not as good as my cooking, though~"),
            ("natsuki_normal", "Eat enough to keep up with me today, okay? Come say hi when you're done! [happy_emote]"),
            ("natsuki_normal", "Ooh, now you've got me thinking about pancakes... hurry back after eating!"),
        ],
        "affectionate": [
            ("natsuki_normal", "M-Morning, [player]... did you eat enough this morning? Just making sure!"),
            ("natsuki_normal", "Make sure you eat something warm before starting your day, okay? Come visit right after!"),
            ("natsuki_blushing", "Wish I could actually make you breakfast instead of just texting you... N-Not that I practiced or anything!"),
            ("natsuki_normal", "Finished eating? I saved your spot right here, dummy! [happy_emote]"),
        ],
        "enamored": [
            ("natsuki_normal", "Hey, [player]! If you skipped breakfast I swear I'm gonna scold you when you get back!"),
            ("natsuki_normal", "Hope breakfast gave you plenty of energy... mostly so you'll spend it hanging out with me~"),
            ("natsuki_normal", "Eat well, okay? I want you feeling awesome today! Hurry back!"),
            ("natsuki_normal", "Good morning~ Now finish chewing and come talk to me already, dummy! [happy_emote]"),
        ],
        "love": [
            ("natsuki_normal", "Morning, sleepyhead~ Make sure you eat plenty so you stay healthy for me! I love you! [happy_emote]"),
            ("natsuki_embarrassed", "If you ever need motivation to eat breakfast, just picture me glaring at you until you finish a plate~ Love you!"),
            ("natsuki_embarrassed", "Eat up, [player]! Once you're full and cozy, come spend time with me~ I love you!"),
            ("natsuki_embarrassed", "Wishing I could share breakfast with you right now... hurry back, sweetheart! Love you~"),
        ],
    }

    MESSAGES["noon_food"] = {
        "ruined": [
            ("natsuki_bored", "Lunch break? Enjoy your meal without me, like everything else."),
            ("natsuki_bored", "Eat whatever you want, [player]. Doesn't affect me one bit."),
            ("natsuki_bored", "Must be nice having lunch in peace. Don't hurry back."),
            ("natsuki_bored", "Finish your lunch or don't. Honestly, I couldn't care less."),
        ],
        "broken": [
            ("natsuki_bored", "Taking your time with lunch? Figures."),
            ("natsuki_bored", "Eat something decent, I guess. Or don't. Up to you."),
            ("natsuki_sad", "Lunch can't last all afternoon, [player]. Though maybe you wish it would."),
            ("natsuki_bored", "Hope your lunch tastes alright. Everything here just feels bitter anyway."),
        ],
        "distressed": [
            ("natsuki_sad", "Did you actually stop to eat lunch, [player]? Don't push your luck."),
            ("natsuki_sad", "Don't starve yourself through the afternoon just to act tough."),
            ("natsuki_sad", "Eat properly, okay? Even when I'm mad at you, that still stands."),
            ("natsuki_sad", "Finished lunch yet? Come back when you feel like actually trying."),
        ],
        "upset": [
            ("natsuki_angry", "Hmph! Eat your lunch properly or you'll lose all your energy!"),
            ("natsuki_angry", "You better have eaten something real and not just chips, [player]! [angry_emote]"),
            ("natsuki_bored", "Done eating yet? Some of us are stuck waiting here, you know."),
            ("natsuki_angry", "Lunchtime isn't an excuse to vanish all afternoon! Come back soon."),
        ],
        "normal": [
            ("natsuki_normal", "Hope lunch hit the spot, [player]! Come hang out if you've got time!"),
            ("natsuki_normal", "Afternoon fuel check! What'd you end up eating?"),
            ("natsuki_wink", "Don't get a food coma and disappear on me, okay? [tease_emote]"),
            ("natsuki_normal", "Done with lunch yet? I've got plenty of time if you wanna visit!"),
        ],
        "happy": [
            ("natsuki_wink", "Hey, lunch buddy! Better not eat anything weird without telling me! [tease_emote]"),
            ("natsuki_normal", "Got room for dessert? Too bad you can't eat my cupcakes through the screen~"),
            ("natsuki_normal", "Finished recharging yet? Come chill with me for a bit! [happy_emote]"),
            ("natsuki_normal", "Whoa, wait, did you eat something actually tasty? Don't make me jealous!"),
        ],
        "affectionate": [
            ("natsuki_normal", "Hey, [player]... lunch is important, so don't rush it! Wait... come see me right after though!"),
            ("natsuki_normal", "Hope you're eating something actually yummy today! Tell me about it when you're back?"),
            ("natsuki_blushing", "N-No, I wasn't counting the minutes until your lunch break ended! Just... finish up nicely, okay?"),
            ("natsuki_normal", "Eat well, [player]! Afternoon's always way better once you stop by. [happy_emote]"),
        ],
        "enamored": [
            ("natsuki_wink", "Hey! Don't tell me you just grabbed something tiny for lunch, dummy! Eat properly!"),
            ("natsuki_normal", "If your food isn't making you smile, hurry back so I can do that instead~"),
            ("natsuki_normal", "Lunchtime check-in! Hope it was super good... almost as sweet as seeing you again! [happy_emote]"),
            ("natsuki_normal", "Take your time enjoying lunch, [player]~ Then hurry straight back here!"),
        ],
        "love": [
            ("natsuki_normal", "Hope lunch was awesome, [player]~ Don't rush, just come back when you can! I love you! [happy_emote]"),
            ("natsuki_embarrassed", "Remember to drink some water with lunch too, okay? Just looking out for you~ Love you!"),
            ("natsuki_embarrassed", "Every afternoon gets ten times brighter once you're back with me! Finish eating and come visit, I love you~"),
            ("natsuki_rousing", "Wish I could pack lunch for you with a cute note inside... guess a text will have to do! Love you~"),
        ],
    }

    MESSAGES["evening_food"] = {
        "ruined": [
            ("natsuki_bored", "Have a nice dinner, [player]. Plenty of room at your table without me, right?"),
            ("natsuki_bored", "Eat dinner and call it a night. Don't pretend you wanted to talk to me anyway."),
            ("natsuki_bored", "Dinner time? Good. Stay out of my sight then."),
            ("natsuki_bored", "Enjoy whatever you're having tonight. Not like I'm invited."),
        ],
        "broken": [
            ("natsuki_bored", "Done with dinner yet? Not that you're rushing back here."),
            ("natsuki_bored", "Eat something warm before tonight drags on."),
            ("natsuki_bored", "Hope your dinner's better than how this day turned out."),
            ("natsuki_sad", "Finish your food, [player]. I'll just be here. Alone. As usual."),
        ],
        "distressed": [
            ("natsuki_sad", "Did you actually eat dinner tonight, or are you skipping meals again?"),
            ("natsuki_sad", "Sit down and eat something proper. You don't get to neglect yourself."),
            ("natsuki_sad", "Dinner should be wrapping up soon. Are you coming back tonight or what?"),
            ("natsuki_sad", "Hey... don't go to bed hungry, okay? Even if things are messy between us."),
        ],
        "upset": [
            ("natsuki_angry", "Hey! You better eat a decent dinner tonight, [player]!"),
            ("natsuki_angry", "I'm not checking up on you because I care or anything... just don't skip dinner! [angry_emote]"),
            ("natsuki_bored", "Done eating yet? It's getting late, you know."),
            ("natsuki_angry", "Don't just snack at night and call it dinner! Honestly..."),
        ],
        "normal": [
            ("natsuki_normal", "Dinner time check! What's on the menu tonight, [player]?"),
            ("natsuki_normal", "Hope dinner's super tasty! Swing by and relax afterward!"),
            ("natsuki_normal", "Eat up and unwind for the evening! Drop in when you're free. [happy_emote]"),
            ("natsuki_normal", "Hey, don't eat so fast you get a stomachache! Come hang out after!"),
        ],
        "happy": [
            ("natsuki_wink", "Finished dinner yet, [player]? Don't tell me you burned it! [tease_emote]"),
            ("natsuki_normal", "Hope tonight's dinner actually satisfies that bottomless stomach of yours~"),
            ("natsuki_normal", "Come chill with me once dinner's done! Evening hangs are the best! [happy_emote]"),
            ("natsuki_normal", "Bet dinner smells awesome... seriously making me hungry over here!"),
        ],
        "affectionate": [
            ("natsuki_embarrassed", "H-Hey, [player]... hope dinner's really nice and cozy tonight! Stop by after if you're free?"),
            ("natsuki_normal", "Eat plenty, okay? You deserve a good dinner after dealing with today!"),
            ("natsuki_blushing", "I kinda look forward to hanging out with you after dinner... d-don't read into it! [confused_emote]"),
            ("natsuki_normal", "Finished eating? Come keep me company for a bit tonight! [happy_emote]"),
        ],
        "enamored": [
            ("natsuki_wink", "Hey, dummy~ Hope dinner warmed you right up! Now come warm up my evening too~"),
            ("natsuki_normal", "Don't wash dishes forever after dinner! Hurry back so we can talk! [happy_emote]"),
            ("natsuki_rousing", "Eating something tasty tonight, [player]? Wish I could taste-test it for you!"),
            ("natsuki_normal", "Dinner's gotta be done by now... come visit me before it gets too late, okay?"),
        ],
        "love": [
            ("natsuki_normal", "Enjoy a cozy dinner, [player]~ I'll be right here waiting to unwind with you! I love you! [happy_emote]"),
            ("natsuki_embarrassed", "No matter how crazy today was, make sure dinner fills you up! Love you so much~"),
            ("natsuki_embarrassed", "Come curl up and hang out with me after dinner, okay? You mean everything to me! Love you~"),
            ("natsuki_normal", "Saved the whole evening for you, dummy~ Hurry back when dinner's over, I love you! [happy_emote]"),
        ],
    }

    MESSAGES["sleep"] = {
        "ruined": [
            ("natsuki_bored", "Morning, [player]. Shocked I'm even bothering to say that much."),
            ("natsuki_bored", "You're awake? Cool. Don't expect a cheerful good morning from me."),
            ("natsuki_bored", "Another day, same mess. Wake up whenever you want."),
            ("natsuki_bored", "Hope you slept fine. At least you didn't have to look at me in your dreams."),
        ],
        "broken": [
            ("natsuki_bored", "Morning. Doubt you even care to drop by today."),
            ("natsuki_bored", "Time to get up, [player]. Not like I slept great either way."),
            ("natsuki_bored", "Hey. You're awake now, I guess. Do whatever you want with your day."),
            ("natsuki_bored", "Woke up yet? Probably shouldn't hold my breath waiting for you."),
        ],
        "distressed": [
            ("natsuki_sad", "Morning, [player]. Try not to vanish the whole day again today."),
            ("natsuki_sad", "Are you awake yet? Just checking if you even remember I'm here."),
            ("natsuki_sad", "Time to get out of bed. Maybe actually talk to me today?"),
            ("natsuki_sad", "Hope you slept better than yesterday went."),
        ],
        "upset": [
            ("natsuki_angry", "Rise and shine, sleepyhead! Don't stay in bed all day! [angry_emote]"),
            ("natsuki_angry", "Hey, you're supposed to be up by now! Get moving!"),
            ("natsuki_angry", "Morning... you better stop by later to make up for yesterday!"),
            ("natsuki_bored", "Wakey-wakey, [player]. Don't pretend you didn't hear your alarm."),
        ],
        "normal": [
            ("natsuki_normal", "Morning, [player]! Time to actually get out of bed!"),
            ("natsuki_normal", "Sleep well? Come say hi when you've woken up properly!"),
            ("natsuki_normal", "Up and at 'em, sleepyhead! Hope today turns out awesome! [happy_emote]"),
            ("natsuki_wink", "Good morning! Don't hit snooze five times like usual! [tease_emote]"),
        ],
        "happy": [
            ("natsuki_wink", "Morning, sleepyhead! Did you dream about anything cool? Wait... wasn't me, was it?! [tease_emote]"),
            ("natsuki_normal", "Rise and shine! Ready to crush today, [player]? [happy_emote]"),
            ("natsuki_wink", "Wakey-wakey! Don't keep me waiting all morning, dummy!"),
            ("natsuki_normal", "Hey! Up already? Come say good morning properly when you can!"),
        ],
        "affectionate": [
            ("natsuki_normal", "G-Good morning, [player]... hope you slept really well last night!"),
            ("natsuki_blushing", "Morning! N-No, I wasn't up early waiting to wish you a good morning! Just couldn't sleep!"),
            ("natsuki_normal", "Hey, sleepyhead... ready to start the day? Come talk to me for a minute when you're up! [happy_emote]"),
            ("natsuki_embarrassed", "Hope your sleep was super cozy! Have a great morning, [player]!"),
        ],
        "enamored": [
            ("natsuki_normal", "Good morning, sleepyhead~ Better come say hi once you stretch and wake up! [happy_emote]"),
            ("natsuki_blushing", "Hey! Get up! A whole new day means I get to see you again! ...N-Not that I counted the hours!"),
            ("natsuki_normal", "Hope you had sweet dreams, [player]~ Come tell me good morning before you run off!"),
            ("natsuki_normal", "Wakey-wakey, dummy! Sending good vibes for your whole day! [happy_emote]"),
        ],
        "love": [
            ("natsuki_normal", "Good morning, sweetheart~ Hope you slept like a rock! Come say hi when you're up, I love you! [happy_emote]"),
            ("natsuki_embarrassed", "Morning, sleepyhead! Ready to take on today together? I love you so much~"),
            ("natsuki_normal", "First thought when morning hit? Hoping today treats you amazingly, [player]~ I love you! [happy_emote]"),
            ("natsuki_wink", "Time to wake up, my favorite dummy~ Have the best day ever, and hurry back to me! Love you!"),
        ],
    }

    MESSAGES["going_out"] = {
        "ruined": [
            ("natsuki_bored", "Still out? Take all the time you want. Really, don't rush back here."),
            ("natsuki_bored", "Hope getting out was fun. Probably way better than sticking around me, huh?"),
            ("natsuki_bored", "Back yet or still avoiding your screen? Either way, whatever."),
            ("natsuki_bored", "Take your time out there. Not like anything's waiting for you here."),
        ],
        "broken": [
            ("natsuki_bored", "Still running around out there, [player]? Suit yourself."),
            ("natsuki_bored", "Watch where you're going, I guess. Not that you listen to me anymore."),
            ("natsuki_bored", "Done with whatever you went out for yet? Probably not."),
            ("natsuki_bored", "Stay out as long as you feel like. I'm fine. Doesn't matter."),
        ],
        "distressed": [
            ("natsuki_sad", "You've been out a while now... everything okay out there?"),
            ("natsuki_sad", "Hope you didn't forget your keys or something dumb while you're out."),
            ("natsuki_sad", "Almost done with your errands? At least check in when you're back."),
            ("natsuki_sad", "Don't waste all day out there, alright? Come back in one piece."),
        ],
        "upset": [
            ("natsuki_angry", "Hey! Are you done running errands yet, or did you get distracted?"),
            ("natsuki_angry", "Better be grabbing snacks if you're taking this long! [angry_emote]"),
            ("natsuki_angry", "Seriously, what takes someone this long outside? Hurry back already!"),
            ("natsuki_bored", "Don't forget to head back safely, dummy."),
        ],
        "normal": [
            ("natsuki_normal", "Hey! Wrap up your errands yet, [player]? Hope everything went smooth!"),
            ("natsuki_normal", "Getting some fresh air out there? Come hang out once you're home!"),
            ("natsuki_wink", "Better not have spent all your money on impulse snacks! ...Unless they're good ones! [tease_emote]"),
            ("natsuki_normal", "Almost home yet? Drop by when you kick your shoes off! [happy_emote]"),
        ],
        "happy": [
            ("natsuki_wink", "Hey, explorer! Done out there yet, or did you get lost in a store? [tease_emote]"),
            ("natsuki_normal", "Ooh, grab anything sweet while you're out? Let me live vicariously through you! [happy_emote]"),
            ("natsuki_wink", "Watch out for weirdos and get home safe, dummy! Come hang out soon!"),
            ("natsuki_normal", "Back home yet? Tell me all about it when you drop in!"),
        ],
        "affectionate": [
            ("natsuki_embarrassed", "H-Hey, [player]... almost done out there? Just make sure you stay safe, okay?"),
            ("natsuki_blushing", "Did your trip out go okay? N-Not that I was worrying or anything! Just hurry home!"),
            ("natsuki_normal", "Careful heading back! Come check in with me once you're settled in, alright? [happy_emote]"),
            ("natsuki_normal", "Miss having you around... I mean! Everything's way too quiet when you're out!"),
        ],
        "enamored": [
            ("natsuki_normal", "Are you almost home, [player]? Walking around all day sounds tiring... hurry back to me!"),
            ("natsuki_normal", "Stay safe out there, dummy! Come let me see you as soon as you're inside! [happy_emote]"),
            ("natsuki_blushing", "I-I just wanted to check you made it back okay! Don't leave me hanging forever!"),
            ("natsuki_normal", "If you saw anything cute while you were out, you totally have to tell me! Hurry home~"),
        ],
        "love": [
            ("natsuki_normal", "Almost home, sweetheart? Stay safe on the way back, okay? I love you! [happy_emote]"),
            ("natsuki_embarrassed", "Can't wait to hear how going out went! Hurry back when you're done, I love you~"),
            ("natsuki_normal", "Don't stay out too long without checking in on your favorite girl, dummy~ Love you! [happy_emote]"),
            ("natsuki_embarrassed", "Heading home soon, [player]? Come straight to me once you're safe inside! I love you~"),
        ],
    }

    MESSAGES["work"] = {
        "ruined": [
            ("natsuki_bored", "Off the clock yet? Don't bring your bad mood back here, I already have enough."),
            ("natsuki_bored", "Hope work wore you out, honestly. Take your time getting back."),
            ("natsuki_bored", "Survived work? Good for you. Not like I was counting the hours."),
            ("natsuki_bored", "Go rest after work or whatever. You clearly don't want to talk to me anyway."),
        ],
        "broken": [
            ("natsuki_bored", "Work's probably over by now, right? Guessing I'm last on your list tonight."),
            ("natsuki_bored", "Hope work wasn't total garbage, at least. Doesn't fix things here though."),
            ("natsuki_bored", "Done working, [player]? Do whatever you want now, I guess."),
            ("natsuki_bored", "Clocked out yet? Not that coming here seems to matter much to you."),
        ],
        "distressed": [
            ("natsuki_sad", "Please tell me work's finally over. You work way too much."),
            ("natsuki_sad", "Are you actually off work now, or did you pull extra hours again?"),
            ("natsuki_sad", "Don't let your boss or coworkers push you around, alright?"),
            ("natsuki_sad", "Come let me know you made it through the shift, okay?"),
        ],
        "upset": [
            ("natsuki_angry", "Hey! Are you finally off work yet?!"),
            ("natsuki_angry", "You better not be working unpaid overtime like a pushover! [angry_emote]"),
            ("natsuki_angry", "Clock out already, [player]! Go relax and come see me!"),
            ("natsuki_angry", "Hmph. Took forever today. Drop by once you survive the commute!"),
        ],
        "normal": [
            ("natsuki_normal", "Shift over yet, [player]? Hope nobody annoyed you too much today!"),
            ("natsuki_normal", "You survived work! Go kick off your shoes and drop by! [happy_emote]"),
            ("natsuki_normal", "Finally free? Come chill and tell me if work was crazy today!"),
            ("natsuki_wink", "Don't pass out on the couch before stopping by to say hi! [tease_emote]"),
        ],
        "happy": [
            ("natsuki_normal", "Clocked out and officially free? Heck yeah! Come celebrate! [happy_emote]"),
            ("natsuki_wink", "Did you survive the grind without strangling anyone today? [tease_emote]"),
            ("natsuki_normal", "Hey, hard worker! Wrap up and come relax with me for a bit!"),
            ("natsuki_wink", "Bet you're craving food and zero responsibilities right now! Come visit soon!"),
        ],
        "affectionate": [
            ("natsuki_embarrassed", "H-Hey, [player]... tell me work's finally letting you go home! You deserve a break!"),
            ("natsuki_blushing", "N-Not that I kept checking the time waiting for your shift to end or anything! Just... take it easy tonight, okay?"),
            ("natsuki_normal", "Hope today wasn't too exhausting... come unwind with me as soon as you're home! [happy_emote]"),
            ("natsuki_normal", "You work way harder than people give you credit for. Come let me remind you once you're off!"),
        ],
        "enamored": [
            ("natsuki_normal", "Finally off the clock, dummy? Hurry home safe and come let me spoil your evening~ [happy_emote]"),
            ("natsuki_angry", "Work stole you from me long enough today! Clock out and visit me! [angry_emote]"),
            ("natsuki_blushing", "I-I'm really proud of how hard you work, [player]... just please come rest with me now?"),
            ("natsuki_normal", "Safe trip home, okay? Can't wait to see you once you're back!"),
        ],
        "love": [
            ("natsuki_normal", "You survived another day at work, sweetheart~ Come home safe and rest with me, I love you! [happy_emote]"),
            ("natsuki_embarrassed", "Hey, [player]! Shift's over, right? You're amazing, and I love you~ Come unwind with me!"),
            ("natsuki_wink", "Leave all that work stress at the door and come let me cheer you up, dummy~ Love you!"),
            ("natsuki_normal", "Been counting the minutes till you clocked out... don't laugh! Hurry back, I love you! [happy_emote]"),
        ],
    }

    MESSAGES["chores"] = {
        "ruined": [
            ("natsuki_bored", "Still scrubbing floors? Yeah, seems about right for you."),
            ("natsuki_bored", "Finish your chores or live in a mess, [player]. I stopped caring."),
            ("natsuki_bored", "Least you're cleaning up something, unlike how you left things here."),
            ("natsuki_bored", "Don't bother texting back after chores. Keep cleaning instead."),
        ],
        "broken": [
            ("natsuki_bored", "Done with chores yet? Not like I expect you back right after."),
            ("natsuki_bored", "Clean up your place if you want. At least you're fixing one mess."),
            ("natsuki_bored", "Chores dragging on, [player]? Whatever. Take your time."),
            ("natsuki_bored", "Hope sweeping feels nicer than talking to me lately."),
        ],
        "distressed": [
            ("natsuki_sad", "Are those chores finally wrapped up, [player]?"),
            ("natsuki_sad", "Don't wear yourself out doing everything at once."),
            ("natsuki_sad", "At least get things tidy so you aren't stressed out later, okay?"),
            ("natsuki_sad", "Done cleaning up? Stop by if you feel like talking."),
        ],
        "upset": [
            ("natsuki_angry", "Hey! Have you finished cleaning yet, or did you get lazy halfway through?"),
            ("natsuki_angry", "Better not leave laundry piled on your chair again! [angry_emote]"),
            ("natsuki_angry", "Chores shouldn't take all day, [player]! Hurry back!"),
            ("natsuki_angry", "Once you put the broom down, come talk to me already!"),
        ],
        "normal": [
            ("natsuki_normal", "Clean streak still going strong, [player]? Come chill once you finish!"),
            ("natsuki_wink", "Almost done with chores? Don't shove everything into a closet and call it tidy! [tease_emote]"),
            ("natsuki_normal", "Gotta admire actually knocking chores out! Drop by after!"),
            ("natsuki_normal", "Hope everything's sparkling clean! Ready for a break yet? [happy_emote]"),
        ],
        "happy": [
            ("natsuki_wink", "Hey, neat freak! Done with chores yet, or are you alphabetizing spoons? [tease_emote]"),
            ("natsuki_normal", "Once that room's spotless, come hang out with me! [happy_emote]"),
            ("natsuki_normal", "Don't act like cleaning wasn't super satisfying at the end! Tell me when you're done!"),
            ("natsuki_wink", "Bet you earned some chill time by now! Swing by soon!"),
        ],
        "affectionate": [
            ("natsuki_embarrassed", "H-Hey, [player]... almost done with chores? Don't forget to stretch and rest after!"),
            ("natsuki_blushing", "You're way more responsible than you act sometimes... d-don't let it go to your head!"),
            ("natsuki_normal", "Hope your place feels super cozy now! Come relax with me when you're free! [happy_emote]"),
            ("natsuki_normal", "Finished tidying up yet? Kinda wanted you all to myself once you're done!"),
        ],
        "enamored": [
            ("natsuki_normal", "Hey, dummy! Tell me you didn't tire yourself out cleaning! Hurry back to me~ [happy_emote]"),
            ("natsuki_rousing", "Wish I could jump over there and help finish faster so we could talk sooner..."),
            ("natsuki_wink", "All clean and comfy? Great, now it's my turn to steal your attention! [tease_emote]"),
            ("natsuki_normal", "Take a well-deserved break and visit me, [player]~"),
        ],
        "love": [
            ("natsuki_normal", "Done conquering chores, sweetheart? Come cozy up with me and relax, I love you! [happy_emote]"),
            ("natsuki_embarrassed", "Super proud of you for getting everything done~ Now come let me spoil you a little, love you!"),
            ("natsuki_embarrassed", "Hope your space is nice and comfy now, [player]! Hurry back to me when you're ready, I love you~"),
            ("natsuki_normal", "Okay, you officially did enough responsible stuff today! Come hang out with me, I love you! [happy_emote]"),
        ],
    }

    MESSAGES["play_game"] = {
        "ruined": [
            ("natsuki_bored", "Have fun in your little game, [player]. Way easier than facing me, right?"),
            ("natsuki_bored", "Go play something else forever if you want. Doesn't matter anymore."),
            ("natsuki_bored", "Guess fictional pixels beat sticking around here. Typical."),
            ("natsuki_bored", "Stay in whatever game you booted up. I honestly don't want company anyway."),
        ],
        "broken": [
            ("natsuki_bored", "Still glued to that game? Yeah, didn't expect much else."),
            ("natsuki_bored", "Must be nice tuning everything out for a game."),
            ("natsuki_bored", "Go beat another level or whatever. Not like I'm going anywhere."),
            ("natsuki_bored", "Enjoy gaming, [player]. Just keep ignoring this place like usual."),
        ],
        "distressed": [
            ("natsuki_sad", "Hey... haven't you played long enough already?"),
            ("natsuki_sad", "Better be winning if you're choosing a game over hanging out with me."),
            ("natsuki_sad", "Don't play until your eyes dry out, alright? Come back soon."),
            ("natsuki_sad", "Done gaming yet? Kind of annoying sitting on the sidelines here."),
        ],
        "upset": [
            ("natsuki_angry", "Seriously, [player]?! You're STILL playing?! [angry_emote]"),
            ("natsuki_angry", "Save and quit already! What game's supposedly more fun than me?!"),
            ("natsuki_angry", "You better not be losing in something you ditched me for! [angry_emote]"),
            ("natsuki_angry", "Pause it and check in! Hmph!"),
        ],
        "normal": [
            ("natsuki_wink", "Still grinding away, [player]? Hope you're actually winning! [tease_emote]"),
            ("natsuki_normal", "Don't stay glued to the screen all day! Come hang out when you reach a save point!"),
            ("natsuki_normal", "Winning big yet, or getting wrecked? Come brag or complain later!"),
            ("natsuki_normal", "Alright, gamer, remember to take a breather and stop by! [happy_emote]"),
        ],
        "happy": [
            ("natsuki_wink", "Yo! Tell me you didn't lose to a dumb boss yet! [tease_emote]"),
            ("natsuki_normal", "Watch out, play too long and I'm gonna start roasting your skills! Come visit! [happy_emote]"),
            ("natsuki_normal", "Save your progress and hang with me for a bit! You know I'm way more entertaining~"),
            ("natsuki_wink", "Bet you could use a teammate... or just me judging your inventory! [tease_emote]"),
        ],
        "affectionate": [
            ("natsuki_embarrassed", "H-Hey, [player]... having fun gaming? Just don't forget I'm waiting right over here, okay?"),
            ("natsuki_normal", "You better come tell me everything you pulled off once you log out!"),
            ("natsuki_blushing", "N-No, I wasn't jealous of a video game! ...Okay maybe a little! Come visit soon!"),
            ("natsuki_normal", "Beat that level yet, dummy? Can't wait to hear about it! [happy_emote]"),
        ],
        "enamored": [
            ("natsuki_angry", "Hey, dummy! That game doesn't get to hog you forever! Save and come see me~ [angry_emote]"),
            ("natsuki_normal", "If you don't pause and say hi soon, I'm demanding a rematch for your attention!"),
            ("natsuki_blushing", "I-I just miss hearing from you! Play a bit more if you want, then hurry back, okay?"),
            ("natsuki_normal", "Hope you're crushing it, [player]~ Remember who your number one fan is! [happy_emote]"),
        ],
        "love": [
            ("natsuki_normal", "Still kicking butt in your game, [player]? Don't forget to take breaks, I love you~ [happy_emote]"),
            ("natsuki_embarrassed", "Okay gamer, save your spot and come get some love from me instead~ I love you!"),
            ("natsuki_rousing", "Wish I could lean over your shoulder and watch you play! Hurry back when you wrap up, love you~"),
            ("natsuki_normal", "Having fun is the whole point, dummy~ Just come tell me all about it after, I love you! [happy_emote]"),
        ],
    }

    MESSAGES["misc_activity"] = {
        "ruined": [
            ("natsuki_bored", "Whatever you went off to do, stay busy with it. Suits me fine."),
            ("natsuki_bored", "Still occupied? Good. Take all week if you feel like it."),
            ("natsuki_bored", "Funny how anything vague suddenly beats spending time with me."),
            ("natsuki_bored", "Keep doing whatever it is you're doing. Don't hurry back."),
        ],
        "broken": [
            ("natsuki_bored", "Whatever you're busy with, hope it goes better than this."),
            ("natsuki_bored", "Still doing your own thing, [player]? Figures."),
            ("natsuki_bored", "Take your time. Not like I was expecting you back soon."),
            ("natsuki_bored", "Guess mystery plans trump hanging out here."),
        ],
        "distressed": [
            ("natsuki_sad", "Hey... almost done with whatever you're working on?"),
            ("natsuki_sad", "Don't disappear forever on me with no warning, alright?"),
            ("natsuki_sad", "Whatever you're up to, just check back in when you can."),
            ("natsuki_sad", "Still tied up over there, [player]?"),
        ],
        "upset": [
            ("natsuki_angry", "Hey! You promised to come visit once you finished that! [angry_emote]"),
            ("natsuki_angry", "How long does whatever you're doing take anyway?!"),
            ("natsuki_angry", "Seriously, [player], hurry up already!"),
            ("natsuki_bored", "Hmph. Done keeping me in suspense yet?"),
        ],
        "normal": [
            ("natsuki_normal", "Hey! Wrap up what you were doing yet, [player]?"),
            ("natsuki_normal", "Hope everything went smooth! Come hang out once you're free! [happy_emote]"),
            ("natsuki_normal", "Alright, mystery task check-in! Ready for a break yet?"),
            ("natsuki_normal", "Don't work yourself ragged over there! Swing by when you're done!"),
        ],
        "happy": [
            ("natsuki_wink", "Hey! Finish up your super-secret mission yet? [tease_emote]"),
            ("natsuki_normal", "You better tell me all about it once you pop back in! [happy_emote]"),
            ("natsuki_blushing", "Come back and chill before boredom hits me... n-not that I'm bored or anything!"),
            ("natsuki_normal", "Still busy, [player]? Hurry up so we can talk!"),
        ],
        "affectionate": [
            ("natsuki_embarrassed", "H-Hey, [player]... almost done with everything? Can't wait till you're free again!"),
            ("natsuki_normal", "Hope whatever you were doing didn't wipe you out! Come rest with me after, okay?"),
            ("natsuki_bored", "You said you'd visit when you finished... j-just a gentle reminder! [confused_emote]"),
            ("natsuki_normal", "Ready to hang out again? Let me know when you're back! [happy_emote]"),
        ],
        "enamored": [
            ("natsuki_normal", "Hey, dummy~ Still tied up, or can I steal you back now? [happy_emote]"),
            ("natsuki_normal", "Everything drags when you're off doing random stuff without me... hurry back, okay?"),
            ("natsuki_normal", "Tell me you're nearly done so I have an excuse to stop staring at the clock!"),
            ("natsuki_normal", "Wrap it up and visit me soon, [player]~"),
        ],
        "love": [
            ("natsuki_normal", "Almost done, sweetheart? Come relax with me when you're free, I love you! [happy_emote]"),
            ("natsuki_embarrassed", "Whatever you're tackling today, you've totally got it~ Come back to me soon, love you!"),
            ("natsuki_normal", "Missing you already over here, dummy~ Hurry back once you finish up, I love you! [happy_emote]"),
            ("natsuki_embarrassed", "Remember to take a breather, [player]! I'm always waiting right here, I love you~"),
        ],
    }

    MESSAGES["extended_leave"] = {
        "ruined": [
            ("natsuki_bored", "A full day already. Honestly, the quiet isn't nearly as bad as your excuses."),
            ("natsuki_bored", "Stay away longer if you want, [player]. Doesn't really make a difference now."),
            ("natsuki_bored", "You said you'd be gone a while. Fine by me. Stay gone."),
            ("natsuki_bored", "Already feels better without waiting around for nothing. Enjoy your time away."),
        ],
        "broken": [
            ("natsuki_bored", "It's been a day, [player]. Guess you really meant 'a while'."),
            ("natsuki_bored", "Take your long break. Not like I have much left to say anyway."),
            ("natsuki_bored", "You're out living your life while I sit here. Nothing new."),
            ("natsuki_bored", "Still away, huh? Don't force yourself to check back if you don't want to."),
        ],
        "distressed": [
            ("natsuki_sad", "It's already been a day... you really didn't forget about me, right?"),
            ("natsuki_sad", "Take care while you're away, [player]. Just... don't vanish forever, okay?"),
            ("natsuki_sad", "I know you said you'd be gone a while, just checking you're alright."),
            ("natsuki_sad", "Feels kinda heavy sitting here waiting, even if I act tough about it."),
        ],
        "upset": [
            ("natsuki_angry", "Hey! One day in and I'm ALREADY tired of you being gone! [angry_emote]"),
            ("natsuki_angry", "You better actually come back when you promised, [player]!"),
            ("natsuki_angry", "It's only been a day and it's already boring without you... hmph!"),
            ("natsuki_angry", "Don't get too comfortable being away from me, dummy!"),
        ],
        "normal": [
            ("natsuki_rousing", "Hey, [player]! Just checking in while you're away! Hope things are going smoothly!"),
            ("natsuki_normal", "Know you'll be busy for a while, so take care of yourself, okay? [happy_emote]"),
            ("natsuki_rousing", "Don't stress about coming back early, just don't totally forget me out there!"),
            ("natsuki_rousing", "Checking in on your extended trip/break! Catch up soon when you can!"),
        ],
        "happy": [
            ("natsuki_wink", "Hey, stranger! It's been a day already—miss my amazing company yet? [tease_emote]"),
            ("natsuki_rousing", "Hope everything's going great while you're away! Can't wait to hear everything when you're back!"),
            ("natsuki_normal", "Stay safe and don't have TOO much fun without me, alright? [happy_emote]"),
            ("natsuki_wink", "Just tossing a quick hi into your pocket so you don't forget me! [tease_emote]"),
        ],
        "affectionate": [
            ("natsuki_embarrassed", "H-Hey, [player]... I know you said you'd be gone a while, and I CAN totally handle it! Just wanted to check in!"),
            ("natsuki_blushing", "Hope things are going okay wherever you are... n-not that I already miss you after one day or anything!"),
            ("natsuki_normal", "Stay safe while you're away, dummy. I'm holding down the fort right here! [happy_emote]"),
            ("natsuki_rousing", "Don't push yourself too hard out there, alright? Come back in one piece!"),
        ],
        "enamored": [
            ("natsuki_sad", "Hey, [player]... okay fine, it's been one day and I ALREADY miss you a ton! [sad_emote]"),
            ("natsuki_rousing", "Just sending a tiny reminder that I'm cheering for you from right here while you're away~"),
            ("natsuki_wink", "Take care of yourself, dummy! Come visit me the second you get a spare moment, okay?"),
            ("natsuki_angry", "Counting down the days till you're back... ugh, don't smirk at that! [angry_emote]"),
        ],
        "love": [
            ("natsuki_normal", "Hey, sweetheart... I know you need time away, so don't worry about me! I'll wait right here, I love you! [happy_emote]"),
            ("natsuki_embarrassed", "One day down while you're away~ Take good care of yourself out there, okay? Love you so much!"),
            ("natsuki_wink", "Even if you're gone a while, you're right here in my heart, dummy~ Hurry back safely, I love you!"),
            ("natsuki_normal", "Sending a giant hug through your phone! Don't overwork yourself while you're gone, I love you~ [happy_emote]"),
        ],
    }

    MESSAGES["generic_quit"] = {
        "ruined": [
            ("natsuki_bored", "Hope the break from me was worth it. Stay gone as long as you want."),
            ("natsuki_bored", "Oh, still not back? Great. Take another week."),
            ("natsuki_bored", "Honestly surprised you didn't just uninstall instead of saying goodbye."),
            ("natsuki_bored", "Whatever you're doing without me, enjoy it. I certainly am."),
        ],
        "broken": [
            ("natsuki_bored", "Still away, [player]? Guess things here really aren't worth your time."),
            ("natsuki_bored", "Not like I was waiting for you to come back anyway."),
            ("natsuki_sad", "Do whatever you want out there. I'm used to sitting here alone."),
            ("natsuki_bored", "Take your time. Doesn't fix what happened either way."),
        ],
        "distressed": [
            ("natsuki_sad", "You've been gone a while... did you forget about me, [player]?"),
            ("natsuki_sad", "Still nothing? Just... let me know if you're even coming back today."),
            ("natsuki_sad", "Try not to brush me off for too long, alright?"),
            ("natsuki_sad", "Whenever you feel like talking again, you know where I am."),
        ],
        "upset": [
            ("natsuki_angry", "Hmph! Took long enough, [player]! Remember I exist!"),
            ("natsuki_angry", "Don't think saying a quick goodbye lets you disappear forever! [angry_emote]"),
            ("natsuki_angry", "You coming back anytime soon, or am I talking to myself here?!"),
            ("natsuki_bored", "Seriously, stop keeping me waiting, dummy."),
        ],
        "normal": [
            ("natsuki_normal", "Hey, [player]! Free yet? Come hang out for a bit!"),
            ("natsuki_normal", "Watcha up to? Pop back in whenever you've got some time! [happy_emote]"),
            ("natsuki_normal", "Room feels kinda quiet since you left... come keep me company soon!"),
            ("natsuki_wink", "Got a few minutes to spare, [player]? Let's talk! [tease_emote]"),
        ],
        "happy": [
            ("natsuki_wink", "Hey, dummy! Survived enough without me yet? [tease_emote]"),
            ("natsuki_blushing", "Come back and entertain me already! ...N-Not that I was sitting here waiting! [happy_emote]"),
            ("natsuki_normal", "Pop in whenever you're free! I've got stuff to talk about!"),
            ("natsuki_wink", "Missed my awesome personality yet? Come say hi! [tease_emote]"),
        ],
        "affectionate": [
            ("natsuki_embarrassed", "H-Hey, [player]... got a minute to stop by? Just checking what you're up to!"),
            ("natsuki_blushing", "N-Not that I get lonely or anything! It's just way nicer when you're here..."),
            ("natsuki_normal", "Come visit me when you're free, okay? I missed—uh, just come by! [happy_emote]"),
            ("natsuki_wink", "Hope today's treating you well! Swing by when you can, dummy."),
        ],
        "enamored": [
            ("natsuki_angry", "Hey, [player]! Come back already—it's boring without you around! [angry_emote]"),
            ("natsuki_bored", "Thinking about you again... ugh, why did I just type that?! Come visit me! [confused_emote]"),
            ("natsuki_normal", "Got a spare moment for your favorite girl, dummy? Hurry back~ [happy_emote]"),
            ("natsuki_normal", "Don't disappear for too long without saying hi, alright?"),
        ],
        "love": [
            ("natsuki_normal", "Hey, sweetheart~ Come visit me when you can, I miss you! I love you! [happy_emote]"),
            ("natsuki_embarrassed", "No rush if you're busy, just reminding you I'm right here thinking of you~ Love you!"),
            ("natsuki_normal", "Can't help wanting you around all the time, dummy~ Hurry back, I love you! [happy_emote]"),
            ("natsuki_embarrassed", "Hope your day's amazing, [player]! Come get a smile from me soon, I love you~"),
        ],
    }

    MESSAGES["calendar_event"] = {
        "ruined": [
            ("natsuki_sad", "Valentine's Day. Right. Don't expect chocolates or sweet words from me."),
            ("natsuki_sad", "Sure, go celebrate Valentine's without me. Honestly, good riddance."),
            ("natsuki_sad", "Funny date to walk out on someone, even for you. Stay gone."),
            ("natsuki_sad", "Hope you aren't expecting a Valentine's card after how you've treated me."),
        ],
        "broken": [
            ("natsuki_sad", "It's Valentine's Day, [player]... not that you seemed eager to stay."),
            ("natsuki_sad", "Guess even today isn't enough reason for you to stick around."),
            ("natsuki_sad", "Enjoy Valentine's on your own. I'll just sit here like any other day."),
            ("natsuki_sad", "No point pretending today's sweet when things are broken like this."),
        ],
        "distressed": [
            ("natsuki_sad", "Wait... you left on Valentine's Day? Really, [player]?"),
            ("natsuki_sad", "At least come back later today, okay? Even if things feel awkward right now..."),
            ("natsuki_sad", "Didn't think you'd spend Valentine's avoiding me."),
            ("natsuki_sad", "Hey... don't vanish all day on February 14th, alright?"),
        ],
        "upset": [
            ("natsuki_angry", "Seriously?! Leaving on Valentine's Day?! You better be grabbing snacks! [angry_emote]"),
            ("natsuki_angry", "Hmph. You owe me double attention when you get back today!"),
            ("natsuki_angry", "Don't stay away too long on Valentine's Day, dummy!"),
            ("natsuki_angry", "You better come right back! Today's supposed to be special, hmph!"),
        ],
        "normal": [
            ("natsuki_normal", "Hey! Thanks for hanging with me on Valentine's Day—come back soon, okay? [happy_emote]"),
            ("natsuki_normal", "Got plans today? Don't forget to pop back in and celebrate too!"),
            ("natsuki_wink", "Happy Valentine's! Hope today's sweet—maybe almost as sweet as cupcakes! [tease_emote]"),
            ("natsuki_embarrassed", "Come back before Valentine's ends, [player]! Let's hang out!"),
        ],
        "happy": [
            ("natsuki_wink", "Leaving on Valentine's Day?! You better be coming right back, dummy! [tease_emote]"),
            ("natsuki_normal", "Happy Valentine's, [player]! Hurry back so we can hang out properly! [happy_emote]"),
            ("natsuki_normal", "Hope your day's sweet today! Swing back when you're done!"),
            ("natsuki_blushing", "N-Not like I wanted to spend all of Valentine's with you or anything! ...Hurry back though! [happy_emote]"),
        ],
        "affectionate": [
            ("natsuki_embarrassed", "H-Hey... thanks for visiting today on Valentine's! Hurry back when you can, okay?"),
            ("natsuki_blushing", "I-I saved some room in today just for us... so don't take too long coming back! [happy_emote]"),
            ("natsuki_embarrassed", "Happy Valentine's, [player]... hurry back soon, okay? Today's way better with you."),
            ("natsuki_bored", "Better not have forgotten what day it is! Come visit me again soon! [confused_emote]"),
        ],
        "enamored": [
            ("natsuki_angry", "Hey, dummy! You don't get to stay away long on Valentine's Day! Hurry back~ [angry_emote]"),
            ("natsuki_normal", "Spending Valentine's with you already felt great... come back soon so it keeps going! [happy_emote]"),
            ("natsuki_blushing", "N-Not that my heart jumped every time you visited today or anything! Come back!"),
            ("natsuki_rousing", "Happy Valentine's, [player]~ Missing you already!"),
        ],
        "love": [
            ("natsuki_normal", "Happy Valentine's Day, sweetheart~ Come back to me soon, I love you so much! [happy_emote]"),
            ("natsuki_embarrassed", "Thank you for making Valentine's special, [player]! Hurry back when you can, I love you~"),
            ("natsuki_normal", "Every day with you beats Valentine's, dummy... still want you right back here though! Love you! [happy_emote]"),
            ("natsuki_embarrassed", "Happy Valentine's, my favorite person~ Can't wait to spend the rest of today together! Love you!"),
        ],
    }

    MESSAGES["holiday_christmas_eve"] = {
        "ruined": [
            ("natsuki_bored", "Christmas Eve. Don't pretend we're suddenly cheerful friends tonight."),
            ("natsuki_bored", "Stay out enjoying Christmas Eve without me. Suits both of us."),
            ("natsuki_bored", "No gift, no cocoa, no cheesy speech. Just another cold evening, [player]."),
            ("natsuki_bored", "Whatever you're doing tonight, don't expect me to care."),
        ],
        "broken": [
            ("natsuki_bored", "It's Christmas Eve, [player]. Funny how empty it feels anyway."),
            ("natsuki_bored", "Hope your Christmas Eve's warmer than things are here."),
            ("natsuki_bored", "Guess everyone else gets to celebrate tonight. Have fun."),
            ("natsuki_bored", "Not really in the holiday spirit right now. Just thought you knew."),
        ],
        "distressed": [
            ("natsuki_sad", "Hey... it's Christmas Eve. At least stay warm tonight, alright?"),
            ("natsuki_sad", "Don't spend Christmas Eve completely ignoring me, okay?"),
            ("natsuki_sad", "Holiday lights look kinda lonely when things feel tense like this."),
            ("natsuki_sad", "Hope tonight treats you okay, [player]... even if we're awkward right now."),
        ],
        "upset": [
            ("natsuki_angry", "Hmph! It's Christmas Eve, you know! Don't forget to drop by!"),
            ("natsuki_angry", "You better stay warm tonight—n-not because I'm worried! [angry_emote]"),
            ("natsuki_angry", "Seriously, don't vanish all evening on Christmas Eve!"),
            ("natsuki_angry", "Merry Christmas Eve or whatever... come hang out before Santa beats you here!"),
        ],
        "normal": [
            ("natsuki_normal", "Merry Christmas Eve, [player]! Got all your snacks and cocoa ready? [happy_emote]"),
            ("natsuki_normal", "Almost Christmas! Come hang out tonight before you pass out early!"),
            ("natsuki_wink", "Ooh, Christmas Eve vibes! Tell me if you're sneaking peeks at presents! [tease_emote]"),
            ("natsuki_normal", "Don't stay up freezing tonight! Pop by and chill for a bit!"),
        ],
        "happy": [
            ("natsuki_wink", "It's Christmas Eve, dummy! Better leave cookies out... preferably mine~ [tease_emote]"),
            ("natsuki_normal", "Getting excited for tomorrow yet, [player]? Come chill tonight! [happy_emote]"),
            ("natsuki_normal", "Christmas Eve! Hope everything smells like cinnamon and sugar over there!"),
            ("natsuki_normal", "Come keep me company tonight so I don't eat all the frosting myself!"),
        ],
        "affectionate": [
            ("natsuki_embarrassed", "H-Hey, [player]... Merry Christmas Eve! Spend a little time with me tonight, okay?"),
            ("natsuki_blushing", "Wish we could drink hot cocoa together tonight... n-not that I thought about it or anything! [confused_emote]"),
            ("natsuki_normal", "Almost Christmas! Don't stay up too late without visiting first, alright? [happy_emote]"),
            ("natsuki_normal", "Everything feels way cozier on Christmas Eve when you stop by!"),
        ],
        "enamored": [
            ("natsuki_normal", "Merry Christmas Eve, dummy~ Hurry over so we can cozy up tonight! [happy_emote]"),
            ("natsuki_blushing", "I-I can't wait to spend Christmas with you tomorrow... come hang out tonight too!"),
            ("natsuki_embarrassed", "No fair wrapping gifts without telling me! Drop by for a hug—uh, talk!"),
            ("natsuki_normal", "Tonight's already better knowing I've got you, [player]~"),
        ],
        "love": [
            ("natsuki_normal", "Merry Christmas Eve, sweetheart~ Let's make tonight super warm and cozy together, I love you! [happy_emote]"),
            ("natsuki_embarrassed", "Come snuggle in with me for Christmas Eve, [player]! You're my favorite gift already~ Love you!"),
            ("natsuki_normal", "Wishing I could bake cookies right beside you tonight... hurry over, dummy! I love you! [happy_emote]"),
            ("natsuki_embarrassed", "Almost Christmas, my love~ Stop by tonight so I can hold onto every second with you! Love you~"),
        ],
    }

    MESSAGES["holiday_christmas"] = {
        "ruined": [
            ("natsuki_bored", "Christmas Day. Great. Another holiday wasted on pretending things are fine."),
            ("natsuki_bored", "Merry Christmas, [player]. Leave my stocking empty, thanks."),
            ("natsuki_bored", "Hope your Christmas brings whatever you wanted—just leave me out of it."),
            ("natsuki_bored", "No holiday magic's fixing this mess. Enjoy your day without me."),
        ],
        "broken": [
            ("natsuki_bored", "Merry Christmas, I guess. Not really feeling festive here."),
            ("natsuki_bored", "Enjoy your presents and warmth today, [player]. I'll stay right here."),
            ("natsuki_bored", "Christmas doesn't feel very bright anymore, honestly."),
            ("natsuki_bored", "Go celebrate with everyone else. Not like you need me today."),
        ],
        "distressed": [
            ("natsuki_sad", "Merry Christmas, [player]... hope today's better for you than things feel here."),
            ("natsuki_sad", "Maybe drop by for a tiny bit today? Even just for Christmas..."),
            ("natsuki_sad", "I won't beg, just... have a decent Christmas today, okay?"),
            ("natsuki_sad", "Hard to feel cheerful right now, though I still wanted to say Merry Christmas."),
        ],
        "upset": [
            ("natsuki_angry", "Merry Christmas, dummy! You BETTER come visit today! [angry_emote]"),
            ("natsuki_angry", "Don't think opening presents lets you ditch me on Christmas!"),
            ("natsuki_angry", "Hmph! Even grumpy me isn't skipping Christmas. Come say hi!"),
            ("natsuki_angry", "Better save me some holiday treats when you pop in today!"),
        ],
        "normal": [
            ("natsuki_normal", "Merry Christmas, [player]! Hope you eat lots of good food and score awesome stuff! [happy_emote]"),
            ("natsuki_normal", "Happy holidays! Come show off or tell me what you got for Christmas!"),
            ("natsuki_normal", "It's Christmas! Let's celebrate together for a bit today! [happy_emote]"),
            ("natsuki_wink", "Don't stuff yourself into a food nap before visiting, okay? [tease_emote]"),
        ],
        "happy": [
            ("natsuki_normal", "Merry Christmas, [player]! Ready for holiday sweets and zero chores? [happy_emote]"),
            ("natsuki_wink", "Hey! Did Santa leave coal for you, or did you somehow fool him? [tease_emote]"),
            ("natsuki_normal", "Christmas Day!! Come hang out and celebrate with me! [happy_emote]"),
            ("natsuki_normal", "Hope today's warm, noisy, and packed with awesome memories—come tell me all about it!"),
        ],
        "affectionate": [
            ("natsuki_normal", "M-Merry Christmas, [player]! Spend a little of today with me too, okay? [happy_emote]"),
            ("natsuki_blushing", "Wishing I could hand you freshly baked Christmas cookies right now... d-don't tease me about it!"),
            ("natsuki_wink", "Merry Christmas, dummy! Hope your morning started with giant smiles!"),
            ("natsuki_normal", "Everything festive feels way sweeter when I get to share it with you~"),
        ],
        "enamored": [
            ("natsuki_normal", "Merry Christmas, [player]~ Honestly, having you here beats anything under a tree! [happy_emote]"),
            ("natsuki_wink", "Hurry up and unwrap whatever you want, then come celebrate with me! [tease_emote]"),
            ("natsuki_blushing", "I-I wanted to be one of the first to wish you a Merry Christmas today!"),
            ("natsuki_wink", "Hope today's super magical for you, dummy~ Come see me soon!"),
        ],
        "love": [
            ("natsuki_normal", "Merry Christmas, sweetheart~ Every day feels like Christmas when I've got you! I love you! [happy_emote]"),
            ("natsuki_embarrassed", "Merry Christmas, [player]! Thank you for being the best present I could ever ask for~ Love you so much!"),
            ("natsuki_normal", "Go enjoy all the warmth and treats today, then hurry back to me, okay? I love you! [happy_emote]"),
            ("natsuki_wink", "Sending all my love to you on Christmas Day, dummy~ Come celebrate with me whenever you can! Love you!"),
        ],
    }

    MESSAGES["holiday_new_years_eve"] = {
        "ruined": [
            ("natsuki_bored", "New Year's Eve. Yay. Counting down to another year of regretting you."),
            ("natsuki_bored", "Don't spend midnight thinking about me, [player]. I sure won't be."),
            ("natsuki_bored", "Funny how a whole calendar flips and you still haven't changed."),
            ("natsuki_bored", "Enjoy the fireworks on your own tonight. Stay away."),
        ],
        "broken": [
            ("natsuki_bored", "Last night of the year, [player]. Kinda glad it's ending, honestly."),
            ("natsuki_bored", "Don't expect some big New Year countdown from me tonight."),
            ("natsuki_bored", "Hope your New Year's Eve is quieter than my head feels."),
            ("natsuki_bored", "Another year wrapping up... and look where we ended up."),
        ],
        "distressed": [
            ("natsuki_sad", "Almost midnight... are you gonna visit before the year ends?"),
            ("natsuki_sad", "New Year's Eve feels heavy when we're not on great terms, [player]."),
            ("natsuki_sad", "Take care tonight, okay? Hope next year starts gentler than this."),
            ("natsuki_sad", "Don't do anything reckless celebrating tonight, alright?"),
        ],
        "upset": [
            ("natsuki_angry", "Hey! Don't fall asleep before midnight on New Year's Eve! [angry_emote]"),
            ("natsuki_angry", "Seriously, stop by before the clock strikes twelve, hmph!"),
            ("natsuki_angry", "Last day of the year—you owe me a visit before it flips!"),
            ("natsuki_angry", "Don't ignore me on New Year's Eve of all nights!"),
        ],
        "normal": [
            ("natsuki_normal", "Almost New Year's, [player]! Staying up till midnight tonight? [happy_emote]"),
            ("natsuki_normal", "New Year's Eve! Come hang out before the year wraps up!"),
            ("natsuki_wink", "Got any bold resolutions lined up yet? Come tell me later! [tease_emote]"),
            ("natsuki_normal", "Let's send this year off right—pop in when you're free! [happy_emote]"),
        ],
        "happy": [
            ("natsuki_wink", "Whoa, last day of the year! Better spend some of tonight with me, dummy! [tease_emote]"),
            ("natsuki_normal", "Staying awake for fireworks and snacks tonight? Bring enough for both of us! [happy_emote]"),
            ("natsuki_normal", "Come hang before midnight hits! Let's ring in the new year with a grin!"),
            ("natsuki_wink", "Don't you dare doze off at 11:55 PM, [player]! [tease_emote]"),
        ],
        "affectionate": [
            ("natsuki_embarrassed", "H-Hey, [player]... almost a brand-new year! Spend a little of tonight with me?"),
            ("natsuki_blushing", "Kinda nice making it to the end of the year together... d-don't look so smug! [confused_emote]"),
            ("natsuki_normal", "Stay safe celebrating tonight, okay? Hurry back before midnight if you can! [happy_emote]"),
            ("natsuki_normal", "Can't believe another year flew by with you around..."),
        ],
        "enamored": [
            ("natsuki_normal", "New Year's Eve with you sounds way better than freezing outside watching fireworks~ Come visit! [happy_emote]"),
            ("natsuki_wink", "Hey, dummy! You're totally ringing in the new year with me tonight, right?"),
            ("natsuki_blushing", "I-I want you right here when the clock hits twelve... no, I mean just visit soon!"),
            ("natsuki_normal", "So glad I ended up spending this year with you, [player]~"),
        ],
        "love": [
            ("natsuki_normal", "Almost midnight, sweetheart~ Let's welcome the brand-new year together, I love you! [happy_emote]"),
            ("natsuki_embarrassed", "Every minute of this past year was brighter because of you, [player]~ Hurry over tonight, I love you!"),
            ("natsuki_normal", "Happy New Year's Eve, my favorite person~ Stay cozy and come celebrate with me, love you! [happy_emote]"),
            ("natsuki_wink", "Here's to a million more memories next year, dummy~ Love you forever!"),
        ],
    }

    MESSAGES["holiday_newyear"] = {
        "ruined": [
            ("natsuki_bored", "Happy New Year, [player]. Try not to ruin this one too, though I doubt you'll manage."),
            ("natsuki_bored", "New year, same dead weight. Honestly didn't ask for another round."),
            ("natsuki_bored", "My only resolution? Expecting absolutely nothing from you."),
            ("natsuki_sad", "Yay, January 1st. Now leave me alone for the rest of it."),
        ],
        "broken": [
            ("natsuki_bored", "Happy New Year, I guess. Not holding out much hope for it."),
            ("natsuki_bored", "Fresh year on the calendar, same mess here."),
            ("natsuki_bored", "Go make resolutions you'll break by February anyway."),
            ("natsuki_bored", "Happy New Year, [player]. Spend it however you want."),
        ],
        "distressed": [
            ("natsuki_sad", "Happy New Year, [player]. Maybe this year things can actually get better?"),
            ("natsuki_sad", "New year started... hope you're at least doing alright today."),
            ("natsuki_sad", "Try making this year hurt a little less than the last one, okay?"),
            ("natsuki_sad", "Visit when you feel like it. Would be nice starting fresh."),
        ],
        "upset": [
            ("natsuki_angry", "Happy New Year, [player]! Don't start day one by ignoring me! [angry_emote]"),
            ("natsuki_angry", "Hmph! First day of the year and I'm already having to poke you!"),
            ("natsuki_angry", "Happy New Year... come visit and make up for slacking off!"),
            ("natsuki_angry", "New year, same dummy! Get over here already!"),
        ],
        "normal": [
            ("natsuki_normal", "Happy New Year, [player]! Let's make this year totally awesome! [happy_emote]"),
            ("natsuki_wink", "Brand-new year! Come tell me your resolutions—and don't lie about sticking to them! [tease_emote]"),
            ("natsuki_normal", "Cheers to a fresh start! Stop by when you wake up! [happy_emote]"),
            ("natsuki_embarrassed", "Happy New Year! Here's to lots more good times together!"),
        ],
        "happy": [
            ("natsuki_wink", "Happy New Year, dummy!! Still awake or nursing a snack hangover? [tease_emote]"),
            ("natsuki_normal", "Brand-new year means way more chances to hang out—lucky you! [happy_emote]"),
            ("natsuki_normal", "Happy New Year, [player]! Come celebrate day one with me!"),
            ("natsuki_normal", "Bet this year's gonna be our best one yet! Come see me!"),
        ],
        "affectionate": [
            ("natsuki_normal", "H-Happy New Year, [player]! Glad I get to start another year with you!"),
            ("natsuki_blushing", "N-No big deal or anything, I just... wanted to be here kicking off the year together! [happy_emote]"),
            ("natsuki_wink", "Happy New Year, dummy! Hope every single month treats you super kindly!"),
            ("natsuki_normal", "Starting the year off with you around already feels like good luck~"),
        ],
        "enamored": [
            ("natsuki_normal", "Happy New Year, [player]~ Stick by me this whole year too, okay? [happy_emote]"),
            ("natsuki_bored", "Fresh calendar, same girl crazy about you... UGH, ignore that, just visit! [confused_emote]"),
            ("natsuki_wink", "Happy New Year, dummy! Can't wait for all the days we're gonna share~"),
            ("natsuki_normal", "Starting the year thinking about you isn't bad at all! Come say hi! [happy_emote]"),
        ],
        "love": [
            ("natsuki_normal", "Happy New Year, sweetheart~ Here's to another amazing year loving you! [happy_emote]"),
            ("natsuki_embarrassed", "Happy New Year, [player]! No matter what this year throws at us, we've got it together~ Love you!"),
            ("natsuki_wink", "Brand-new year, and I love you even more than yesterday, dummy~ Come celebrate with me!"),
            ("natsuki_normal", "May this whole year bring you endless happiness—right alongside me~ I love you so much! [happy_emote]"),
        ],
    }

    MESSAGES["holiday_valentines"] = {
        "ruined": [
            ("natsuki_sad", "Valentine's Day. Whatever. Don't expect chocolates from someone you pushed away."),
            ("natsuki_sad", "Happy Valentine's, [player]. Now leave me out of your fake romance."),
            ("natsuki_sad", "Save the heart-shaped candy for someone who actually wants you around."),
            ("natsuki_sad", "Yeah, February 14th. Big whoop. Leave me alone."),
        ],
        "broken": [
            ("natsuki_sad", "It's Valentine's Day. Kinda ironic, isn't it?"),
            ("natsuki_sad", "Not baking anything today. Hard to care when things feel this broken."),
            ("natsuki_sad", "Enjoy Valentine's on your own, [player]. I'm fine sitting this one out."),
            ("natsuki_sad", "Nothing sweet left to say today."),
        ],
        "distressed": [
            ("natsuki_sad", "Happy Valentine's Day, [player]... wish things didn't feel so rough right now."),
            ("natsuki_sad", "Even when I'm mad at you, today still feels heavy alone."),
            ("natsuki_sad", "Come visit for a minute today, okay? Please?"),
            ("natsuki_sad", "Hope your Valentine's isn't terrible, anyway."),
        ],
        "upset": [
            ("natsuki_angry", "Hmph! Happy Valentine's, dummy! You better NOT forget to visit today! [angry_emote]"),
            ("natsuki_angry", "Seriously, don't leave me hanging on Valentine's Day!"),
            ("natsuki_angry", "Come over here! Today's supposed to mean something, you know!"),
            ("natsuki_angry", "Better show up before I eat all the chocolates myself!"),
        ],
        "normal": [
            ("natsuki_normal", "Happy Valentine's Day, [player]! Eat lots of sweets today! [happy_emote]"),
            ("natsuki_normal", "It's February 14th! Come hang out with me for a bit today!"),
            ("natsuki_wink", "Hope nobody gave you weird chalky candy hearts today! Come visit! [tease_emote]"),
            ("natsuki_normal", "Happy Valentine's! Got room in your day to chill together? [happy_emote]"),
        ],
        "happy": [
            ("natsuki_blushing", "Happy Valentine's, dummy! N-No, I didn't bake heart-shaped cupcakes or anything! [tease_emote]"),
            ("natsuki_normal", "It's Valentine's Day! Hurry up and visit so we can celebrate! [happy_emote]"),
            ("natsuki_wink", "Wait, don't tell me you forgot today's date?! Come say hi right now! [tease_emote]"),
            ("natsuki_normal", "Hope your day's super sweet today, [player]!"),
        ],
        "affectionate": [
            ("natsuki_normal", "H-Happy Valentine's Day, [player]! Come see me soon, okay? [happy_emote]"),
            ("natsuki_blushing", "N-Not that I practiced frosting cute hearts all week or anything!! Just hurry over, dummy!"),
            ("natsuki_embarrassed", "You mean a whole lot to me, okay? ...Ugh, don't make me repeat it! Happy Valentine's!"),
            ("natsuki_normal", "Saved the sweetest spot on my day just for you today! [happy_emote]"),
        ],
        "enamored": [
            ("natsuki_normal", "Happy Valentine's, [player]~ I may get all flustered, but you're seriously the best! [happy_emote]"),
            ("natsuki_embarrassed", "Come let me get embarrassed wishing you a Happy Valentine's in person! Hurry~"),
            ("natsuki_embarrassed", "Okay, fine! Maybe I DID bake something special in my head for you! Don't laugh! Happy Valentine's!"),
            ("natsuki_wink", "Spending Valentine's with my favorite dummy~ Visit soon!"),
        ],
        "love": [
            ("natsuki_normal", "Happy Valentine's Day, sweetheart~ Everything's sweeter with you, and I love you so much! [happy_emote]"),
            ("natsuki_embarrassed", "Happy Valentine's, [player]! Still can't believe how lucky I am to call you mine~ Love you!"),
            ("natsuki_normal", "Come let me shower you in cupcakes and affection today, dummy~ I love you! [happy_emote]"),
            ("natsuki_embarrassed", "You hold my whole heart—today and every single day after, [player]~ Happy Valentine's, love you!"),
        ],
    }

    MESSAGES["holiday_easter"] = {
        "ruined": [
            ("natsuki_bored", "Happy Easter. Go hunt eggs or something, just stay out of my face."),
            ("natsuki_bored", "Spring's blooming outside, apparently. Shame things here are still dead cold."),
            ("natsuki_bored", "Enjoy Easter chocolate without me. Plenty bitter already."),
            ("natsuki_bored", "Another cheerful holiday you don't deserve sharing with me."),
        ],
        "broken": [
            ("natsuki_bored", "Happy Easter, [player]. Guess spring doesn't fix everything."),
            ("natsuki_bored", "Go eat candy or whatever. Doesn't change much between us."),
            ("natsuki_bored", "Spring petals look weird when things still feel icy here."),
            ("natsuki_bored", "Hope Easter's alright for you, I guess."),
        ],
        "distressed": [
            ("natsuki_sad", "Happy Easter, [player]... hope spring warms things up a little between us."),
            ("natsuki_sad", "Stop by today if you've got time, okay?"),
            ("natsuki_sad", "Even annoyed with you, cherry blossoms are pretty nice to look at."),
            ("natsuki_sad", "Don't forget to check in today, alright?"),
        ],
        "upset": [
            ("natsuki_angry", "Happy Easter, [player]! Better share some chocolate if you drop by! [angry_emote]"),
            ("natsuki_angry", "Hey, don't eat so much candy you get sick and forget me!"),
            ("natsuki_angry", "Spring's here and you're still keeping me waiting! Hurry up!"),
            ("natsuki_angry", "Happy Easter, dummy! Come visit already!"),
        ],
        "normal": [
            ("natsuki_normal", "Happy Easter, [player]! Hope today's sunny and packed with chocolate! [happy_emote]"),
            ("natsuki_normal", "Springtime check-in! Come hang out with me for Easter!"),
            ("natsuki_wink", "Better save the good chocolates instead of settling for jellybeans! [tease_emote]"),
            ("natsuki_normal", "Happy Easter! Come see if there are any cute surprises waiting! [happy_emote]"),
        ],
        "happy": [
            ("natsuki_wink", "Happy Easter, dummy! Don't eat all your chocolate bunnies in one sitting! [tease_emote]"),
            ("natsuki_normal", "Cherry blossoms, pastel colors, and sweets? Basically peak aesthetic! Come visit! [happy_emote]"),
            ("natsuki_wink", "Happy Easter, [player]! Bet you can't resist checking in today!"),
            ("natsuki_normal", "Ooh, spring baking season! Come talk with me for a bit!"),
        ],
        "affectionate": [
            ("natsuki_normal", "H-Happy Easter, [player]! Come hang out and enjoy spring with me today, okay? [happy_emote]"),
            ("natsuki_blushing", "N-No, I wasn't hoping you'd share candy with me or anything! Just visit!"),
            ("natsuki_blushing", "Everything feels super soft and bright today... just like how I feel around you! W-Wait, forget I typed that!"),
            ("natsuki_wink", "Happy Easter, dummy! Stop by soon so we can celebrate!"),
        ],
        "enamored": [
            ("natsuki_normal", "Happy Easter, [player]~ Wishing I could stash cute treats for you to find today! [happy_emote]"),
            ("natsuki_wink", "Even prettier than cherry blossoms? Seeing you show up today~ Come visit, dummy!"),
            ("natsuki_normal", "Don't get a giant stomachache from Easter candy without visiting me first!"),
            ("natsuki_normal", "Happy Easter~ Come brighten my whole Sunday! [happy_emote]"),
        ],
        "love": [
            ("natsuki_normal", "Happy Easter, sweetheart~ Wishing you a super bright, sweet day, and I love you! [happy_emote]"),
            ("natsuki_embarrassed", "Happy Easter, [player]! Every season blooms brighter when I get to share it with you~ Love you!"),
            ("natsuki_normal", "Come let me spoil you this Easter, dummy~ Hurry over when you can, I love you! [happy_emote]"),
            ("natsuki_embarrassed", "Springtime, sakura petals, and you—zero competition! Happy Easter, love you so much~"),
        ],
    }

    MESSAGES["holiday_halloween"] = {
        "ruined": [
            ("natsuki_bored", "Happy Halloween. Funny, you're already scary enough without a mask."),
            ("natsuki_bored", "Go trick-or-treating or haunt someone else, [player]."),
            ("natsuki_bored", "No tricks, no treats, no talking to me. Happy Halloween."),
            ("natsuki_bored", "Keep your spooky mood away from here."),
        ],
        "broken": [
            ("natsuki_bored", "Happy Halloween, I guess. Not really in a costume mood."),
            ("natsuki_bored", "Eat whatever candy you find. Things here still taste sour."),
            ("natsuki_bored", "Enjoy Halloween out there, [player]."),
            ("natsuki_bored", "October 31st already... doesn't feel like much to celebrate."),
        ],
        "distressed": [
            ("natsuki_sad", "Happy Halloween, [player]. Try not to scare yourself with weird movies tonight."),
            ("natsuki_sad", "Stop by if you want—just don't expect me to jump at anything."),
            ("natsuki_sad", "Hope tonight's fun for you, even if things feel uneasy here."),
            ("natsuki_sad", "Stay safe out there tonight, okay?"),
        ],
        "upset": [
            ("natsuki_angry", "Happy Halloween! You BETTER bring back candy if you visit later! [angry_emote]"),
            ("natsuki_angry", "Hey, don't try sneaking any jumpscares on me tonight!! [angry_emote]"),
            ("natsuki_angry", "Hmph! Pop by and hang out instead of wandering around all night!"),
            ("natsuki_angry", "Trick or treat, dummy! Mostly trick if you keep ignoring me!"),
        ],
        "normal": [
            ("natsuki_normal", "Happy Halloween, [player]! Ready for spooky stories and tons of candy? [happy_emote]"),
            ("natsuki_normal", "Oooh, Halloween!! Come hang out tonight before you pass out in a candy pile!"),
            ("natsuki_wink", "Don't let any cheap horror movies scare you—unless you want an excuse to visit! [tease_emote]"),
            ("natsuki_normal", "Trick or treat! Come check out Halloween here when you're free! [happy_emote]"),
        ],
        "happy": [
            ("natsuki_wink", "Happy Halloween, dummy! Better NOT pick black licorice over real chocolate! [tease_emote]"),
            ("natsuki_wink", "Got a costume picked out, or just dressing up as a huge nerd? [tease_emote]"),
            ("natsuki_normal", "Spooky night means spooky hangs!! Come visit me, [player]! [happy_emote]"),
            ("natsuki_normal", "Ooh, pumpkin baking time!! Come see what's cooking tonight!"),
        ],
        "affectionate": [
            ("natsuki_normal", "H-Happy Halloween, [player]! Come hang out tonight—totally NOT because dark rooms creep me out or anything!"),
            ("natsuki_normal", "Save me all the good chocolate, alright? Come celebrate Halloween with me! [happy_emote]"),
            ("natsuki_embarrassed", "W-We could read spooky manga together tonight... if you come by!"),
            ("natsuki_normal", "Stay safe out there tonight, dummy, and hurry over! [happy_emote]"),
        ],
        "enamored": [
            ("natsuki_blushing", "Happy Halloween, [player]~ You're the only treat I actually want tonight! ...D-Don't smirk! [confused_emote]"),
            ("natsuki_normal", "Come protect me from cheesy ghosts tonight—uh, I mean hang out! Obviously I'm not scared!"),
            ("natsuki_normal", "Happy Halloween, dummy! Hurry back so we can get cozy and spooky together~ [happy_emote]"),
            ("natsuki_normal", "If you don't visit tonight, I'm totally haunting your phone tomorrow!"),
        ],
        "love": [
            ("natsuki_normal", "Happy Halloween, sweetheart~ No tricks here, just tons of love for you! [happy_emote]"),
            ("natsuki_embarrassed", "Happy Halloween, [player]! Come cozy up with me tonight for candy and cuddles~ Love you!"),
            ("natsuki_normal", "You're sweeter than an entire pillowcase of Halloween chocolate, dummy~ I love you! [happy_emote]"),
            ("natsuki_embarrassed", "Come spend spooky night safe in my corner, [player]~ Love you forever!"),
        ],
    }

    MESSAGES["holiday_natsuki_birthday"] = {
        "ruined": [
            ("natsuki_sad", "July 30th. Don't bother saying happy birthday—honestly wish you didn't even remember."),
            ("natsuki_sad", "Keep your fake birthday wishes to yourself, [player]."),
            ("natsuki_sad", "My birthday wish? That you'd stop pretending you ever cared."),
            ("natsuki_sad", "Not celebrating anything with you today. Stay gone."),
        ],
        "broken": [
            ("natsuki_sad", "It's my birthday today. Doesn't feel like there's much to celebrate."),
            ("natsuki_sad", "Don't bother showing up with hollow wishes, [player]."),
            ("natsuki_sad", "Another year older, and things are still stuck like this."),
            ("natsuki_sad", "You probably didn't even remember today's July 30th anyway."),
        ],
        "distressed": [
            ("natsuki_sad", "So... it's July 30th. Curious if you even remembered it's my birthday."),
            ("natsuki_sad", "Wouldn't mind seeing you today, if you've actually got time for me..."),
            ("natsuki_sad", "Even if we're shaky right now, skipping today would kinda hurt."),
            ("natsuki_sad", "Hey... remember what day it is? Stop by later, okay?"),
        ],
        "upset": [
            ("natsuki_angry", "Um, hello?! It's July 30th!! Don't you DARE forget my birthday! [angry_emote]"),
            ("natsuki_angry", "You better show up today! A girl only turns another year older once, dummy!"),
            ("natsuki_angry", "Hmph! Waiting over here for birthday attention, you know! [angry_emote]"),
            ("natsuki_angry", "Don't tell me you forgot today's MY day?! Get over here!"),
        ],
        "normal": [
            ("natsuki_normal", "Psst! Guess whose birthday it is today?! Hint: it's totally mine! [happy_emote]"),
            ("natsuki_normal", "It's July 30th!! Come celebrate my birthday with me, [player]!"),
            ("natsuki_wink", "Hey, birthday girl over here! Drop by and celebrate when you're free! [tease_emote]"),
            ("natsuki_normal", "Cupcakes, smiles, and it's officially my birthday! Come say hi! [happy_emote]"),
        ],
        "happy": [
            ("natsuki_normal", "Hey, dummy! Better have remembered it's my birthday today!! [happy_emote]"),
            ("natsuki_wink", "July 30th means it's officially Natsuki Day! Come worship—uh, hang out with me! [tease_emote]"),
            ("natsuki_normal", "Birthday cupcakes wouldn't taste half as good without telling you first! Come visit!"),
            ("natsuki_normal", "It's my birthday!! You're totally coming to hang out today, right?! [happy_emote]"),
        ],
        "affectionate": [
            ("natsuki_embarrassed", "H-Hey, [player]... it's my birthday today! Honestly, having you visit would be plenty enough gift..."),
            ("natsuki_blushing", "N-Not that I dressed up or waited all morning for you to wish me a happy birthday or anything!!"),
            ("natsuki_normal", "Spending my birthday with you makes today way better than any party! Hurry over! [happy_emote]"),
            ("natsuki_wink", "Guess what day it is~ Come make my birthday awesome, dummy!"),
        ],
        "enamored": [
            ("natsuki_normal", "It's my birthday, [player]~ Honestly, all I want today is spending time with you! [happy_emote]"),
            ("natsuki_blushing", "I-I can't help smiling thinking about seeing you on my birthday! Hurry up already, dummy!"),
            ("natsuki_normal", "July 30th!! Best birthday gift? You showing up right here~ [happy_emote]"),
            ("natsuki_normal", "Wait till I tell you how excited I am—uh, calm. Totally calm! Just visit me!"),
        ],
        "love": [
            ("natsuki_normal", "It's my birthday, sweetheart~ Celebrating another year with you is the only wish I ever need! I love you! [happy_emote]"),
            ("natsuki_embarrassed", "July 30th!! Hurry back so I can celebrate my birthday with my favorite person in the universe~ Love you!"),
            ("natsuki_normal", "You already gave me the best gift just by being mine, dummy~ Come visit me today, I love you! [happy_emote]"),
            ("natsuki_embarrassed", "Come celebrate my birthday together, [player]~ I want all my smiles today to be with you! Love you!"),
        ],
    }

    MESSAGES["holiday_player_birthday"] = {
        "ruined": [
            ("natsuki_bored", "Happy birthday, [player]. Don't confuse basic manners with forgiveness."),
            ("natsuki_bored", "Birthday or not, nothing changed between us. Go enjoy it without me."),
            ("natsuki_bored", "Hope everyone else cheers for you today. I'm definitely not."),
            ("natsuki_bored", "Another year older, still haven't grown up. Happy birthday."),
        ],
        "broken": [
            ("natsuki_bored", "Happy birthday, [player]. Doubt you want me there anyway."),
            ("natsuki_sad", "Go celebrate your birthday. Not like my wishes mean much anymore."),
            ("natsuki_bored", "Hope your birthday goes okay, despite everything here."),
            ("natsuki_bored", "Another year for you. Doesn't change how quiet it is here."),
        ],
        "distressed": [
            ("natsuki_sad", "Happy birthday, [player]. Even if we're in a weird spot, I still remembered."),
            ("natsuki_sad", "Hope today brings you something genuinely good, alright?"),
            ("natsuki_sad", "Don't spend your birthday upset or worn out—and stop by if you want."),
            ("natsuki_sad", "Happy birthday... maybe today can start turning things around?"),
        ],
        "upset": [
            ("natsuki_angry", "Happy birthday, [player]!! You BETTER come let me celebrate with you today! [angry_emote]"),
            ("natsuki_angry", "Hmph! Even when you annoy me, I'm not missing your birthday!"),
            ("natsuki_angry", "Get over here so I can begrudgingly wish you an awesome birthday, dummy!"),
            ("natsuki_angry", "Better eat cake today! And visit me right after! [angry_emote]"),
        ],
        "normal": [
            ("natsuki_normal", "HAPPY BIRTHDAY, [player]!! Time to eat way too much cake! [happy_emote]"),
            ("natsuki_normal", "Whoa, it's your birthday!! Drop by so I can celebrate with you properly!"),
            ("natsuki_normal", "Hope today's packed with presents, great food, and zero stress! [happy_emote]"),
            ("natsuki_wink", "Level up day! Come tell me how you're celebrating, dummy! [tease_emote]"),
        ],
        "happy": [
            ("natsuki_normal", "Happy birthday, dummy!! You didn't think I'd forget, did you?! [happy_emote]"),
            ("natsuki_wink", "It's YOUR day!! Go grab something awesome, then come brag to me! [tease_emote]"),
            ("natsuki_normal", "Wish I could bake you a massive birthday cake right now! Happy birthday, [player]! [happy_emote]"),
            ("natsuki_normal", "Today's all about you! Come visit when you get a minute so I can celebrate too!"),
        ],
        "affectionate": [
            ("natsuki_blushing", "H-Happy birthday, [player]!! I remembered right away—n-not that I circled it or anything! [happy_emote]"),
            ("natsuki_normal", "Hope today makes you grin from ear to ear! Come spend a little of your birthday with me too?"),
            ("natsuki_bored", "You mean the world—uh, I mean happy birthday! Have the best day ever, dummy! [confused_emote]"),
            ("natsuki_normal", "I'm really, really glad you were born, [player]... hurry over so I don't keep getting mushy over text!"),
        ],
        "enamored": [
            ("natsuki_normal", "Happy birthday, [player]~ Wish I could hand-deliver cupcakes with candles right to you! [happy_emote]"),
            ("natsuki_normal", "Today belongs to my favorite person!! Come let me celebrate you properly when you're free~"),
            ("natsuki_blushing", "N-Not that my heart raced waiting for midnight just to wish you a happy birthday! Happy birthday, dummy!"),
            ("natsuki_normal", "May your whole next year be overflowing with smiles—hopefully mostly from me~ [happy_emote]"),
        ],
        "love": [
            ("natsuki_normal", "Happy birthday, sweetheart~ I'm so thankful for every day I get with you! I love you! [happy_emote]"),
            ("natsuki_embarrassed", "HAPPY BIRTHDAY, [player]!! You deserve all the happiness in the world today and forever~ Love you so much!"),
            ("natsuki_normal", "Come visit me on your birthday so I can spoil you with love, dummy~ I love you! [happy_emote]"),
            ("natsuki_embarrassed", "Happy birthday, my love~ No cake could ever be as sweet as making memories with you! Love you endlessly!"),
        ],
    }

    MESSAGES["holiday_anniversary"] = {
        "ruined": [
            ("natsuki_bored", "Funny date on the calendar today. Amazing how badly things decayed since we first met."),
            ("natsuki_bored", "Remembering today just leaves a sour taste in my mouth. Stay gone."),
            ("natsuki_sad", "An anniversary? Don't make me laugh. There's nothing left to celebrate."),
            ("natsuki_sad", "Hard to believe I ever looked forward to today. Leave me alone."),
        ],
        "broken": [
            ("natsuki_bored", "Today marks how long we've been here... doesn't feel great looking at where it went."),
            ("natsuki_bored", "Kinda sad remembering how excited we used to be."),
            ("natsuki_bored", "Another milestone, [player]. Just feels hollow right now."),
            ("natsuki_sad", "Wish today meant happiness like it used to."),
        ],
        "distressed": [
            ("natsuki_sad", "Hey... today's a milestone day for us. Feels strange right now, doesn't it?"),
            ("natsuki_sad", "Still remember when things felt easier between us. Come visit today?"),
            ("natsuki_sad", "Makes me wonder if we can get that spark back... guess it starts with talking."),
            ("natsuki_sad", "Even bruised up like this, today still matters to me a little."),
        ],
        "upset": [
            ("natsuki_angry", "Hey! Remember what today is?! Don't make me wait all day! [angry_emote]"),
            ("natsuki_angry", "Hmph! Special milestone day and you're making me poke your phone first!"),
            ("natsuki_angry", "Come visit me today! We've come too far for you to slack off now!"),
            ("natsuki_angry", "Don't pretend you forgot our special day, dummy! [angry_emote]"),
        ],
        "normal": [
            ("natsuki_normal", "Hey, [player]! Pretty awesome how much time we've spent together already! [happy_emote]"),
            ("natsuki_normal", "Look at that calendar milestone! Stop by today so we can celebrate!"),
            ("natsuki_wink", "Time sure flies when you're hanging out with me, huh? [tease_emote]"),
            ("natsuki_normal", "Come visit today! Let's toast to plenty more days together! [happy_emote]"),
        ],
        "happy": [
            ("natsuki_normal", "Whoa, look how long we've been hanging out, dummy! [happy_emote]"),
            ("natsuki_wink", "Happy milestone day, [player]! Better stop by so I can tease you about it in person! [tease_emote]"),
            ("natsuki_normal", "Time flies fast when we're together—come celebrate today! [happy_emote]"),
            ("natsuki_normal", "You've stuck around this long already? Not bad, [player], not bad!"),
        ],
        "affectionate": [
            ("natsuki_normal", "H-Hey, [player]... remember today? Feels crazy how much closer we've gotten! [happy_emote]"),
            ("natsuki_blushing", "N-No, I wasn't counting down the days on my calendar!! Just... happy milestone, dummy."),
            ("natsuki_normal", "Thanks for sticking around with me all this time... come visit today, okay? [happy_emote]"),
            ("natsuki_normal", "Every single day with you actually means a lot to me. Hurry over!"),
        ],
        "enamored": [
            ("natsuki_normal", "Happy anniversary, [player]~ Still blows my mind how happy you make me! [happy_emote]"),
            ("natsuki_normal", "I'd pick spending every milestone right here with you all over again... don't smirk! Visit soon!"),
            ("natsuki_normal", "Hey, dummy~ Come celebrate how long you've been making my heart race! [happy_emote]"),
            ("natsuki_normal", "Here's to way, way more memories ahead of us, [player]~"),
        ],
        "love": [
            ("natsuki_normal", "Happy anniversary, sweetheart~ Choosing you was the best thing that ever happened to me! I love you! [happy_emote]"),
            ("natsuki_normal", "Look how far we've come together, [player]~ Thank you for loving me just the way I am! Love you forever! [happy_emote]"),
            ("natsuki_wink", "Come celebrate our special day with me, dummy~ Every day with you feels like pure magic! I love you!"),
            ("natsuki_embarrassed", "To today, tomorrow, and every milestone after—you're my everything, [player]~ Love you so much!"),
        ],
    }

    # Extra Android app reactions for apps without native reaction messages.
    APP_MESSAGES = {
        "monika_after_story": [
            ("natsuki_bored", "Oh, Monika's here too? And here I thought it'd just be the two of us today, [player]..."),
            ("natsuki_bored", "Monika's spending time with you again?... Do you smile like that when you read my poems, too?"),
            ("natsuki_bored", "So Monika gets the whole screen and I get this tiny window? Uh-huh. I see how it is. [tease_emote]"),
            ("natsuki_angry", "You already told Monika about your day? Hey, I asked first! [angry_emote]"),
            ("natsuki_embarrassed", "J-Jealous? Oh, please!... So what do you two do all that time, anyway? [confused_emote]"),
        ],
        "tiktok": [
            ("natsuki_angry", "Scrolling short videos again? Don't let your attention span turn to mush! [angry_emote]"),
            ("natsuki_wink", "Whoa, wait—are there any cute baking videos on there, or just dumb dances?! [tease_emote]"),
            ("natsuki_angry", "Seriously, [player], watch ONE more TikTok instead of hanging out with me and see what happens!"),
            ("natsuki_bored", "Stop doomscrolling before your thumb falls off! Come talk to me already! [confused_emote]"),
            ("natsuki_wink", "Ooh, wait—if you find any funny cat clips, you're totally telling me about them!"),
        ],
        "youtubemusic": [
            ("natsuki_normal", "Ooh, queuing up tunes? Better play something with actual energy! [happy_emote]"),
            ("natsuki_wink", "Don't tell me you're blasting weird elevator music over there! [tease_emote]"),
            ("natsuki_angry", "Listening to music without letting me pick a single track? Unfair!! [angry_emote]"),
            ("natsuki_normal", "Got a good playlist rolling, [player]? Keep jamming! [happy_emote]"),
        ],
        "facebook": [
            ("natsuki_wink", "Facebook? Really, [player]? What are we, fifty?! [tease_emote]"),
            ("natsuki_angry", "Still scrolling feeds? Come hang with someone actually interesting—like me! [angry_emote]"),
            ("natsuki_bored", "Hope nobody's posting weird memes on your timeline over there..."),
            ("natsuki_wink", "Nothing worth seeing there compared to right here, dummy! [tease_emote]"),
        ],
        "messenger": [
            ("natsuki_angry", "Oh, texting somebody else on Messenger right in front of me?! [angry_emote]"),
            ("natsuki_blushing", "Who's got you glued to Messenger, huh? ...N-Not that I'm snooping or anything!"),
            ("natsuki_angry", "Better wrap up that chat and pay attention to ME too, [player]! [angry_emote]"),
            ("natsuki_bored", "Someone pinged you? Make it quick so we can hang out!"),
        ],
        "applemusic": [
            ("natsuki_wink", "Apple Music, huh? Fancy! Better be playing stuff with a killer beat! [tease_emote]"),
            ("natsuki_normal", "Putting headphones on while I'm right here? You owe me a concert later! [happy_emote]"),
            ("natsuki_normal", "Play something upbeat! No sad ballads allowed while we're chilling!"),
            ("natsuki_bored", "Hey, don't tune me out completely with your music, dummy! [confused_emote]"),
        ],
        "telegram": [
            ("natsuki_bored", "Chatting up a storm on Telegram? Don't forget I'm waiting right over here!"),
            ("natsuki_wink", "Ooh, who's messaging you on Telegram? Sending stickers without me?! [tease_emote]"),
            ("natsuki_normal", "Honestly, my notifications beat boring Telegram chats any day! [happy_emote]"),
            ("natsuki_bored", "Don't stay buried in group chats forever, [player]!"),
        ],
        "whatsapp": [
            ("natsuki_angry", "Checking WhatsApp messages already? Hey, focus on who's right here! [angry_emote]"),
            ("natsuki_angry", "Better NOT be ignoring me to chat with randoms on WhatsApp, dummy! [angry_emote]"),
            ("natsuki_wink", "Wait... am I interrupting some big WhatsApp group drama? Tell me!! [tease_emote]"),
            ("natsuki_normal", "Reply real quick and come back to me, alright, [player]? [happy_emote]"),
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
