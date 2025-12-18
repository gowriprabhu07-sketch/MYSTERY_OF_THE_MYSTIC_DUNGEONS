import time
import random
import sys
import os  # for the interface
import threading
import winsound

#--------------------------------------------------
# SOUNDS[Gowri]
#--------------------------------------------------
def play_sound(file_name):
    # Get the directory of the current python script
    script_dir = os.path.dirname(os.path.abspath(__file__))
    # Build the full path to the sound file
    sound_path = os.path.join(script_dir, "Sounds", file_name)

    # DEBUG: Check if file actually exists before playing
    if not os.path.exists(sound_path):
        print(f"\n[Sound Error]: Could not find file at: {sound_path}")
        return

    try:
        # SND_NODEFAULT ensures it doesn't play a system 'ding' if it fails
        winsound.PlaySound(sound_path, winsound.SND_FILENAME | winsound.SND_ASYNC | winsound.SND_NODEFAULT)
    except Exception as e:
        print(f"[Sound error]: {e}")

# -------------------------------------------------
# TYPEWRITER EFFECT AND PAUSE EFFECT[Harini]
# -------------------------------------------------
def slow(text, delay=0.04):  # gives a typewriter effect
    for ch in text:
        print(ch, end="", flush=True)
        time.sleep(delay)
    print()

def pause():  # pauses and continues when the player presses enter
    input("\n Press ENTER To continue")

# -------------------------------------------------
# BASIC INTERFACE [Gowri]
# -------------------------------------------------
def clear():  # clears the window, creates a new window
    os.system("cls" if os.name == "nt" else "clear")

def header(title):  # for the header, or the heading
    print("\n" + "=" * 100)
    print(title.center(80))
    print("=" * 100 + "\n")

def status_bar():  # status of the character
    if char in ["SAVANT", "3"]:
        print(f" 🧠 SANITY: {savant_sanity}")
    else:
        print(f"🩸 POINTS: {total_points}   |")

#--------------------------------------------------
# INTRODUCTION [Gargi]
#--------------------------------------------------
intro_text = """Welcome TO OUR GAME--MYSTERY OF THE MYSTIC DUNGEONS!!✨✨✨
You are truly courageous to have embarked on this bold and adventurous journey!
⚔️

It is an old Myth of the GREAT MYSTIC DUNGEONS to choose it's crawler...😶
and it seems to have chosen you this time!
This must mean you are special!! 
YOU NEED TO STAND STRONG THROUGHOUT THIS JOURNEY AND NEVER YEILD
TO THE CHALLENGES NO MATTER HOW TERRIFYING THEY ARE!!!!💪
Let's see what surprises The Great MYSTIC DUNGEONS holds...
🤔


********************DRUMMM ROOLLLLLLL************************
RULES OF THE GAME:
1. ONCE YOU ENTER A DOOR, THERE IS NO GOING BACK. YOU CANNOT GO BACKWARDS OR CHANGE DOORS IN BETWEEN THE GAME
    (STRONG PEOPLE DON'T LOOK BACK).💪
    
2. ONLY ONE CHARACTER CAN BE CHOSEN, YOU SHALL REMAIN TO BE THE SAME CHARACTER THROUGHOUT THE GAME. 
    IF YOU DIE, YOU CAN CHOOSE A DIFFERENT CHARCATER NEXT TIME.👌
    
3. YOU HAVE TO COMPLETE THE CHALLENGE TO MOVE ON IN THE GAME. ANY WRONG MOVES OR MISTAKES LEADS TO IMMEDIATE DEATH.☠️

4. AFTER ENTERING THE DOORS, YOU ARE GOING TO BE FACED WITH A CHALLENGE, WHETHER IT IS DIFFICULT DEPENDS ON YOUR LUCK. IF YOUR MOVE IS TOO WEAK, THEY WILL KILL YOU, IF THEY ARE STRONG ENOUGH TO KILL THE CHALLENGE, REMEMBER, IT REDUCES YOUR HEALTH POINTS, AND YOU DONT WANNA DIE!

5. THE NUMBER OF POINTS ARE FIXED. THEY ARE IMPORTANT THROUGHOUT THE GAME.😶

6. INCASE YOUR POINTS GET OVER, YOU DIE.💀

7. BEWARE, MESSING AROUNG WITH THE AREA AROUND THE DUNGEON IS DANGEROUS. YOU MIGHT DIE if you wath the wrong route...😈


------------CHARACTER INFO-------------
WARRIOR:
    ⚔️--LORD OF THE BATTLE FIELD. WEILDER OF THE WEAPONS CRAFTED BY THE GODS.
    ⚔️--IF YOU CHOOSE TO BE A WARRIOR, YOU CAN CHOOSE ONE OF THE THREE WEAPONS IN EACH ROUND TO DEFEAT THE ENEMY.
    ⚔️--WARRIORS ARE BRAVE AND NEVER LOOK BACK. THEY ALWAYS FACE THE CHALLENGER IN FRONT OF THEM, CLAIMING VICTORY EACH TIME THEY SLAY THE FOE.
    ⚔️--CHOOSE THIS CHARACTER IF YOU ARE BOLD ENOUGH TO CHALLENGE YOUR CHALLENGERS.

ENCHANTRESS:
    ⚔️--AN AMBITIOUS WITCH, WHO CLAIMS TO RULE OVER THE WORLD. IF YOU CHOOSE TO BE AN ENCHANTRESS, YOU CHOOSE TO BECOME THE QUEEN OF MAGIC.
    ⚔️--ENCHANTRESS NEVER BOTHERS ABOUT PAIN. EVEN IF HER HEART IS CUT OUT, SHE WOULD PURSUE TO KILL HER ENEMY TILL HER LAST BREATHE.
    ⚔️--ARE YOU PREPARED ENOUGH TO BE THE GREAT ENHCANTRESS?
    
SAVANT:
    ⚔IF YOU THINK YOU HAVE WHAT IT TAKES TO BE A SAVANT, REMEMBER TIME IS WATCHING YOU… EVEN WHEN YOU ARE NOT WATCHING IT.
    ⚔️--BRAIN SHARPER THAN A NEEDLE. THE SMARTEST AMONGST THE 100 MOST SMART PEOPLE. 
    ⚔️--WEILDS THE BRAIN POWER OF A MIX OF ALL EXISTENT AND NON EXISTENT GENIUSES TO EVER EXIST. UNDEFEATABLE IN MIND GAMES. 
    ⚔️--CHOOSING THIS CHARACTER WOULD MEAN THAT YOU CHOOSE YOUR BRAIN AS THE MAIN WEAPON. 
    ⚔️--YOU WILL HAVE TO SOLVE SOME VERY TOUGH PUZZLES AND RIDDLES TO GET THROUGH YOUR CHALLENGES. 
    ⚔️--RISKY, AS YOU WILL HAVE ONLY ONE ATTEMPT. TAKE TOO LONG, YOU MIGHT DIE. WRONG ANSWER, DEATH AGAIN. 
    ⚔️--CAREFUL WHAT YOU CHOOSE!"""

clear()
header("THE GREAT MYSTIC DUNGEONS")
play_sound("1.wav")
slow(intro_text, delay=0.04)
pause()
play_sound("1.wav")

# -------------------------------------------------
# SAVANT SANITY SYSTEM[Gowri]
# -------------------------------------------------
savant_sanity = 300

sanity_cost = {
    "easy": 40,
    "medium": 80,
    "hard": 120
}

time_limits = {
    "easy": 13,
    "medium": 18,
    "hard": 20
}

# -------------------------------------------------
# POINT SYSTEM [Gowri]
# -------------------------------------------------
total_points = 750

def points_system(pointslost):
    global total_points
    total_points -= pointslost
    if total_points <= 0:
        slow("No more health points left to use!!")
        loser()
    else:
        slow(f"You survived this round! Total points left: {total_points}")
        status_bar()

#-------------------------------------------------
# STATEMENTS AFTER LOSING [Gargi]
#-------------------------------------------------
def loser():
    play_sound("2.wav")
    slow("\n💀 GAME OVER…")
    slow("The monsters thank you for the free entertainment.")
    slow("Your journey ends… but the Dungeon remembers your bravery.")
    slow("In case you didn't get it… YOU LOST.")
    sys.exit()

# -------------------------------------------------
# STATEMENTS AFTER LOSING [Isha]
# -------------------------------------------------
victory_lines = [
    "The beast lets out a dramatic final scream… and collapses.",
    "The Great Mystic Dungeons fall silent… impressed.",
    "You stand victorious, brave crawler! ⚔️",
    "The Dungeon expected fear. It got fury instead."
]

# -------------------------------------------------
# THE CHALLENGES [Harini]
# -------------------------------------------------
def get_challenge(ch_name):
    if ch_name == "goblin ambush":
        return 100,"easy", "Goblins leap from the shadows, blades hungry for blood.\nJagged laughter echoes as they circle you, eyes glowing with malice.\nRusty weapons scrape against stone, promising pain rather than death.\nThe air reeks of sweat, steel, and violence.\nThis is not a fight they expect you to survive."
    elif ch_name == "bridge troll":
        return 200,"medium", "A massive troll rises, cracking stone beneath its feet.\nIts roar shakes the bridge, sending pebbles tumbling into the abyss below.\nMoss and old bones cling to its skin like trophies of past victories.\nOne swing of its club could shatter both steel and courage.\nTo cross this bridge, you must face what guards it."
    elif ch_name == "enchanted vines":
        return 300,"hard", "Living vines coil around you, glowing with dark magic.\nThey slither across the ground like serpents, tightening with every breath you take.\nRunes pulse along their length, feeding on fear and hesitation.\nThorns dig into flesh, drawing warmth and strength from your body.\nThe forest itself seems eager to watch you struggle."
    elif ch_name == "mimic chest":
        return 100,"easy", "The chest growls and snaps open with razor teeth.\nIts wooden skin splits wide, revealing a wet, snarling maw.\nRows of jagged fangs slam shut where treasure should have been.\nSticky saliva drips onto the stone, hissing softly.\nThis chest was never meant to be opened—only fed."
    elif ch_name == "shadow puzzle":
        return 200, "medium","Your shadow detaches, waiting for a mistake.\nIt moves independently, mimicking thoughts you haven’t acted on yet.\nEvery wrong step makes it grow darker and more defined.\nThe room bends as light and logic begin to lie.\nSolve the puzzle quickly—or become part of the darkness."
    elif ch_name == "stone guardian":
        return 200, "medium","Stone cracks as the guardian awakens.\nDust pours from its joints as ancient eyes glow to life.\nEach movement sends shockwaves through the chamber floor.\nCarved runes ignite, binding forgotten oaths to its fists.\nThis sentinel has waited centuries—for you."
    elif ch_name == "maze of illusions":
        return 300, "hard","Reality bends. Paths lie. Truth hides.\nWalls shift when you look away, corridors folding into themselves.\nWhispers echo, tempting you toward traps cloaked as exits.\nEvery turn seems familiar… yet subtly wrong.\nThe maze doesn’t just trap your body—it ensnares your mind."
    elif ch_name == "lost soul riddle":
        return 100, "easy","A lost soul whispers, demanding an answer.\nIts voice drifts like smoke, curling around your ears and thoughts.\nEyes unseen seem to pierce your very intentions.\nEvery hesitation fuels its eerie, otherworldly presence.\nFail to answer… and become part of its eternal lament."
    elif ch_name == "dragon hatchling":
        return 300, "hard","A dragon hatches… fire fills the air.\nScales glint like molten metal as it shakes off the shell.\nSmoke curls from its nostrils, stinging your eyes and throat.\nTiny claws scrape the stone, sharp enough to pierce armor.\nIts gaze meets yours—curious, hungry, and unyielding."

# -------------------------------------------------
# TIMER (harini)
# -------------------------------------------------
def timed_input_countdown(time_limit=40):
    """
    Get user input with a countdown; returns None if time expires.
    """
    user_input = [None]
    done = [False]

    def get_input():
        user_input[0] = input("Your Answer: ").strip().lower()
        done[0] = True

    t = threading.Thread(target=get_input)
    t.daemon = True  # Ensure thread exits if main program exits
    t.start()

    for remaining in range(time_limit, 0, -1):
        if done[0]:
            break
        print(f"⏳ Time left: {remaining:02d}s", end='\r')
        time.sleep(1)

    if not done[0]:
        print("\n⏳ Time's up!")
        loser()

    return user_input[0]


# -------------------------------------------------
# SAVANT RIDDLE SYSTEM (gowri)
# -------------------------------------------------
def savant_riddle(question, answer, difficulty):
    global savant_sanity
    attempts = 2  # Number of tries allowed

    for attempt in range(1, attempts + 1):
        slow(f"⏱️ Time is watching... Attempt {attempt} of {attempts}")
        
        user = timed_input_countdown(time_limits[difficulty])

        if user is None:  # Time ran out
            slow("⏳ Too slow... your thoughts spiral.")
            savant_sanity -= sanity_cost[difficulty]
        elif user == answer:
            slow("✅ Correct!! 🧠 The Dungeon recoils from your intellect.")
            return True
        else:
            slow("❌ Wrong... your mind fractures under pressure.")
            savant_sanity -= sanity_cost[difficulty]

        if savant_sanity <= 0:
            slow("💀 Your sanity shatters. The Dungeon claims your mind.")
            loser()
        else:
            slow(f"🧠 Sanity left: {savant_sanity}")

    slow("All attempts exhausted... the riddle overwhelms your mind.")
    return False



# -------------------------------------------------
# CHARACTER CHOICE[Gargi]
# -------------------------------------------------
clear()
header("CHOOSE YOUR CHARACTER:")
slow("1. WARRIOR")
slow("2. ENCHANTRESS")
slow("3. SAVANT")

char = input("Type here: ").upper()

if char not in ["WARRIOR", "ENCHANTRESS", "SAVANT","1","2","3"]:
    slow("Indecision is death in the dungeon.")
    loser()

slow("(hmmm... INTERESTING CHOICE!)")

# -------------------------------------------------
# MOVES / SPELLS[Isha]
# -------------------------------------------------
warrior_moves = {"SHADOWBLADE": 100, "SPARKWAND": 200, "MOONSTAFF": 300}
enchantress_spells = {"G": 100, "T": 200, "P": 300}

# -------------------------------------------------
# RANDOMIZED CHALLENGES[Harini]
# -------------------------------------------------
challenge_pool = [
    "goblin ambush", "bridge troll", "enchanted vines",
    "mimic chest", "shadow puzzle", "stone guardian",
    "maze of illusions", "lost soul riddle", "dragon hatchling"
]
random.shuffle(challenge_pool)

# -------------------------------------------------
# FUNCTION TO RESOLVE A CHALLENGE[All of us]
# -------------------------------------------------
def resolve_challenge(ch_name):
    clear()
    play_sound("1.wav")
    header("A NEW CHALLENGE AWAITS")
    status_bar()
    req_points,difficulty, description = get_challenge(ch_name)

    slow(f"\n⚠️ CHALLENGE: {ch_name.upper()}")
    slow(description)
    savant_riddles = {"easy": [("1 + 1?", "2"),
                               ("Country with the largest area?", "russia"),
                               ("I have keys but open no locks. What am I?", "keyboard")],
                      "medium": [("A man’s father is my uncle. How am I related to the man?", "nephew"),
                                 ("If X$Y means X multiplied by the cube of Y, find 2$3", "54"),
                                 ("What has many teeth but cannot bite?", "comb")],
                      "hard": [("A tree doubled in height each year and reached full height in 10 years. When was it half its height?", "9"),
                               ("I speak without a mouth and hear without ears. What am I?", "echo"),
                               ("You see me once in June, twice in November, and not at all in May. What am I?", "e")]}


    if char in ["SAVANT", "3"]:
        riddle_list = savant_riddles[difficulty]
        q, a = random.choice(riddle_list)
        slow(f"🧠 SAVANT TRIAL ({difficulty.upper()}):")
        slow(q)
        success = savant_riddle(q, a, difficulty)
        slow(random.choice(victory_lines))
        pause()
        return


    elif char in ["WARRIOR" , "1"]:
        slow("Weapons ---->")
        time.sleep(0.8)
        slow("1. Shadowblade 🔪")
        time.sleep(0.1)
        slow("2. Sparkwand 🪄")
        time.sleep(0.1)
        slow("3. Moonstaff 🌑\n")
        time.sleep(0.8)
        slow("-- Shadowblade is worth 100 points")
        time.sleep(0.1)
        slow("-- Sparkwand is worth 200 points")
        time.sleep(0.1)
        slow("-- Moonstaff is worth 300 points\n")
        time.sleep(0.8)
        slow("Choose your attack: Shadowblade / Sparkwand / Moonstaff")
        used = warrior_moves.get(input(">").upper(), 0)

    else:  # ENCHANTRESS
        slow("INSTRUCTIONS ---->\nSPELLS TO USE:")
        time.sleep(0.8)
        slow("1. Glaciocutis!!! 🥶 - Ice so thin, freeze their skin!")
        slow("2. Tenebravoco!!! 🐺 - Shadows wake, prey to take!")
        slow("3. Pressuraeoculus!!! 😵‍💫 - Pressure rise, blind their eyes!\n")
        slow("-- Glaciocutis is worth 100 points")
        slow("-- Tenebravoco is worth 200 points")
        slow("-- Pressuraeoculus is worth 300 points\n")
        time.sleep(0.8)

        slow("Choose your spell: G / T / P")
        used = enchantress_spells.get(input(">").upper(), 0)

    if used < req_points:# The point system for enchantress and warrior
        loser()
    else:
        points_system(used)
        slow(random.choice(victory_lines))
        pause()

# -------------------------------------------------
# DOOR TREE [Isha]
# -------------------------------------------------
play_sound("5.wav")
clear()
header("\nChoose your first door:")
slow("d1 → Dungeon of the 73rd Demon King")
slow("d2 → Asmodeus's Lair")
door = input(">").lower()
play_sound("3.wav")

if door == "d1":
    resolve_challenge(challenge_pool.pop())

    slow("Choose next door: d3 or d4")
    door = input(">")
    play_sound("3.wav")

    if door == "d3":
        resolve_challenge(challenge_pool.pop())
    elif door == "d4":
        resolve_challenge(challenge_pool.pop())
    else:
        loser()

elif door == "d2":
    resolve_challenge(challenge_pool.pop())

    slow("Choose next door: d5 or d6")
    door = input(">")
    play_sound("3.wav")


    if door == "d5":
        resolve_challenge(challenge_pool.pop())
    elif door == "d6":
        resolve_challenge(challenge_pool.pop())
    else:
        loser()
else:
    loser()

# -------------------------------------------------
# FINAL PART [Isha]
# -------------------------------------------------
slow("\nFINAL GATE OPENS...")
resolve_challenge(challenge_pool.pop())

# -------------------------------------------------
# VICTORY STATEMENTS (ENDING) [Isha]
# -------------------------------------------------
play_sound("4.wav")
slow("The Dungeon falls silent, its ancient trials finally undone.")
slow("Monsters retreat into legend, whispering your name in fear and awe.")
slow("Stone and shadow remember your footsteps — proof that you were here.")
slow("Beyond these gates, a new legend walks free… and it is YOU.")
play_sound("4.wav")
slow("\n🏆 YOU HAVE CONQUERED THE GREAT MYSTIC DUNGEONS 🏆")

# -------------------------------------------------
# PYGAME CAT DANCE AFTER VICTORY[Gargi]
# -------------------------------------------------
import pygame

def cat_dance():
    pygame.init()

    WIDTH, HEIGHT = 500, 400
    screen = pygame.display.set_mode((WIDTH, HEIGHT))
    pygame.display.set_caption("Pixel Cat Dance 🐱")

    clock = pygame.time.Clock()

    # Colors
    BLACK = (20, 20, 20)
    CAT = (255, 200, 170)
    EYES = (0, 0, 0)
    PIXEL = 16

    cat_1 = [
        "  X   X  ",
        " XXXXXXX ",
        " X  O OX ",
        " X  ___X ",
        " XXXXXXX ",
        "   XXX   ",
        "  X   X  ",
        " X     X ",
        "X       X"
    ]

    cat_2 = [
        " X   X   ",
        " XXXXXXX ",
        " X O  OX ",
        " X  ___X ",
        " XXXXXXX ",
        "   XXX   ",
        " X   X   ",
        "  X     X",
        "   X   X "
    ]

    frames = [cat_1, cat_2]
    frame_index = 0
    timer = 0

    def draw_cat(frame, x, y):
        for r, row in enumerate(frame):
            for c, ch in enumerate(row):
                if ch == "X":
                    pygame.draw.rect(screen, CAT, (x + c*PIXEL, y + r*PIXEL, PIXEL, PIXEL))
                elif ch == "O":
                    pygame.draw.rect(screen, EYES, (x + c*PIXEL, y + r*PIXEL, PIXEL, PIXEL))

    # Main loop
    running = True
    while running:
        for event in pygame.event.get():
            if event.type == pygame.QUIT:
                running = False

        screen.fill(BLACK)

        timer += 1
        if timer > 18:
            frame_index = (frame_index + 1) % 2
            timer = 0

        draw_cat(frames[frame_index], 180, 80)

        pygame.display.flip()
        clock.tick(60)

    pygame.quit()
    sys.exit()

# Run the cat dance after victory
play_sound("4.wav")
cat_dance()
