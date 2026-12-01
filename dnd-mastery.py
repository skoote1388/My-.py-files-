#!/usr/bin/env python3
"""D&D 5e Starter Set mastery trainer: learn core tabletop RPG fundamentals."""

import os
import sys

HERE = os.path.dirname(os.path.abspath(__file__))
HOME = os.path.expanduser("~")
for p in (HERE, HOME):
    if p not in sys.path:
        sys.path.insert(0, p)

from mastery_engine import mc, typed, run_app  # noqa: E402

CORE = "Core Rules & Table Basics"
ABILITY = "Abilities, Checks & Skills"
COMBAT = "Combat & Actions"
CHAR = "Characters, Races & Classes"
MAGIC = "Magic, Spells & Resting"
GEAR = "Equipment, Exploration & Adventuring"
DM = "DMing, Story & Running the Game"

CATEGORIES = [CORE, ABILITY, COMBAT, CHAR, MAGIC, GEAR, DM]

QUESTIONS = []

# Core Rules & Table Basics
QUESTIONS += [
    mc("core-d20", CORE, "What die is rolled most often to determine success or failure in D&D 5e?",
       ["d6", "d10", "d20", "d100"], 2,
       "The d20 is the core resolution die. You roll it for attack rolls, ability checks, and saving throws, then add modifiers and compare to a target number."),
    mc("core-dc", CORE, "What does DC stand for?",
       ["Damage Class", "Difficulty Class", "Dice Count", "Direct Check"], 1,
       "Difficulty Class is the target number for an ability check or saving throw. Meet or beat the DC to succeed."),
    mc("core-modifier", CORE, "An ability modifier is:",
       ["A random bonus rolled every turn", "A number derived from an ability score that is added to relevant d20 rolls",
        "Only used by spellcasters", "The same as your character level"], 1,
       "Ability modifiers come from ability scores (e.g., 16 gives +3). They apply to related attacks, checks, saves, and sometimes damage."),
    mc("core-advantage", CORE, "When you have advantage, you:",
       ["Roll two d20s and take the higher result", "Roll two d20s and take the lower result",
        "Add +5 to the roll", "Reroll any 1"], 0,
       "Advantage means roll 2d20 and use the higher roll. Disadvantage means take the lower. They do not stack; one of each cancels out."),
    mc("core-disadvantage", CORE, "If you have both advantage and disadvantage on the same roll, what happens?",
       ["You get advantage", "You get disadvantage", "They cancel and you roll one d20 normally",
        "You roll four d20s"], 2,
       "Any amount of advantage and disadvantage cancels to a normal roll in 5e, even if multiple sources apply."),
    mc("core-round", CORE, "In combat, a round represents about how much time in the game world?",
       ["1 second", "6 seconds", "1 minute", "10 minutes"], 1,
       "A round is about 6 seconds. Each participant gets a turn during the round."),
    mc("core-inspiration", CORE, "Inspiration is best described as:",
       ["A spell slot", "A reward you can spend to gain advantage on a roll",
        "Extra hit points", "A type of armor"], 1,
       "Inspiration rewards good roleplaying or character moments. You usually spend it to gain advantage on one attack roll, saving throw, or ability check."),
    mc("core-proficiency", CORE, "A proficiency bonus represents:",
       ["A penalty for wearing armor", "Training/competence added to rolls you are proficient in",
        "Your movement speed", "The number of spells you know"], 1,
       "You add your proficiency bonus to attack rolls with proficient weapons, proficient skill checks, proficient saving throws, and other trained areas."),
    typed("core-meet-dc", CORE, "If your total equals the DC on a check, do you succeed or fail? (answer: succeed/fail)", "succeed",
          "Meeting the DC is a success. You only fail if your total is lower than the DC.",
          accept=["you succeed", "success"]),
    mc("core-roleplay", CORE, "D&D is primarily:",
       ["A competitive game where one player must win", "A collaborative storytelling game guided by rules and a DM",
        "A video game only", "A solo board game"], 1,
       "Players control characters and work together in a shared story. The DM presents the world, adjudicates rules, and plays nonplayer characters."),
]

# Abilities, Checks & Skills
QUESTIONS += [
    mc("ab-six", ABILITY, "Which is NOT one of the six ability scores?",
       ["Strength", "Agility", "Wisdom", "Charisma"], 1,
       "The six abilities are Strength, Dexterity, Constitution, Intelligence, Wisdom, and Charisma. Agility is not a 5e ability score."),
    mc("ab-str", ABILITY, "Strength checks are most associated with:",
       ["Noticing hidden creatures", "Physical force like lifting, pushing, or breaking",
        "Recalling history", "Persuading an NPC"], 1,
       "Strength covers athletic power and physical force. Athletics is the common Strength skill."),
    mc("ab-dex", ABILITY, "Dexterity commonly affects:",
       ["Armor Class, initiative, and Stealth", "Hit point maximum only", "Spell memorization for all classes",
        "How many languages you know"], 0,
       "Dexterity influences AC (especially light armor), initiative, ranged/finesse attacks, and skills like Stealth and Acrobatics."),
    mc("ab-con", ABILITY, "Constitution mainly represents:",
       ["Social influence", "Health, stamina, and resilience", "Book knowledge", "Balance and reflexes"], 1,
       "Constitution affects hit points and Constitution saving throws, which often matter for concentration and resisting physical harm."),
    mc("ab-wis", ABILITY, "Perception is usually based on which ability?",
       ["Intelligence", "Wisdom", "Charisma", "Dexterity"], 1,
       "Wisdom reflects awareness and intuition. Perception, Insight, Survival, Medicine, and Animal Handling are Wisdom skills."),
    mc("ab-cha", ABILITY, "Which skill is typically Charisma-based?",
       ["Stealth", "Arcana", "Persuasion", "Athletics"], 2,
       "Charisma covers social influence. Persuasion, Deception, Intimidation, and Performance are Charisma skills."),
    mc("ab-check", ABILITY, "An ability check is used when:",
       ["A character attempts something with uncertain outcome", "Rolling damage", "Determining initiative only",
        "Taking a long rest"], 0,
       "Ability checks resolve uncertain actions. The DM picks the ability and sometimes a skill, sets a DC, and the player rolls d20 + modifier."),
    mc("ab-save", ABILITY, "A saving throw represents:",
       ["An attack with a weapon", "An attempt to resist or avoid a harmful effect",
        "Buying items at a discount", "A short rest"], 1,
       "Saving throws are reactive rolls to resist danger like traps, spells, poison, or dragon breath."),
    mc("ab-contest", ABILITY, "In a contest, how is the outcome determined?",
       ["Both sides roll and compare totals; higher wins", "Only the DM rolls", "The higher ability score always wins",
        "Both sides automatically succeed"], 0,
       "Contests pit one creature's effort against another's, such as grappling or hiding vs. perception. Ties usually mean no change."),
    typed("ab-prof-add", ABILITY, "If you are proficient in a skill, what bonus do you add to that skill check besides the ability modifier?", "proficiency bonus",
          "You add your proficiency bonus when using a skill, tool, save, or weapon you are proficient with.",
          accept=["your proficiency bonus", "proficiency"]),
]

# Combat & Actions
QUESTIONS += [
    mc("cbt-init", COMBAT, "Initiative determines:",
       ["How much damage you deal", "The order of turns in combat", "Your armor class", "Your spell save DC"], 1,
       "At combat start, creatures roll initiative (usually d20 + Dexterity modifier) to set turn order."),
    mc("cbt-ac", COMBAT, "If an attack roll total is equal to the target's Armor Class, the attack:",
       ["Misses", "Hits", "Critically hits", "Must be rerolled"], 1,
       "Meeting or exceeding AC means the attack hits. A natural 20 is a critical hit, but any total equal to AC is still a hit."),
    mc("cbt-crit", COMBAT, "A natural 20 on an attack roll usually means:",
       ["Automatic miss", "Critical hit: roll damage dice twice", "Double your ability score", "You gain inspiration"], 1,
       "A critical hit hits regardless of AC and you roll the attack's damage dice twice, then add modifiers once as normal."),
    mc("cbt-action", COMBAT, "On your turn, you typically get:",
       ["One action, one move, and possibly one bonus action", "Three actions and no movement",
        "Only movement", "One action every other round"], 0,
       "A turn usually includes movement, one action, and possibly a bonus action if a feature grants it. You also get one reaction per round."),
    mc("cbt-bonus", COMBAT, "Can you take a bonus action whenever you want?",
       ["Yes, everyone gets any bonus action", "No, only when a spell/feature/ability gives you one",
        "Yes, but it costs movement", "No, bonus actions are only for DMs"], 1,
       "Bonus actions are not automatic. You need something that specifically uses a bonus action, like certain spells or class features."),
    mc("cbt-reaction", COMBAT, "An opportunity attack usually uses:",
       ["Your action on your next turn", "Your reaction", "A bonus action", "No resource"], 1,
       "When a hostile creature you can see moves out of your reach, you can use your reaction to make one melee attack, unless a rule prevents it."),
    mc("cbt-cover", COMBAT, "Half cover gives a target:",
       ["+2 bonus to AC and Dexterity saving throws", "+5 bonus to AC and Dexterity saving throws",
        "Immunity to ranged attacks", "Disadvantage on attacks"], 0,
       "Half cover gives +2 to AC and Dex saves. Three-quarters cover gives +5. Total cover cannot be targeted directly by most attacks/spells."),
    mc("cbt-hp-zero", COMBAT, "When a player character drops to 0 hit points, they usually:",
       ["Die instantly unless level 10", "Fall unconscious and make death saving throws",
        "Lose all equipment", "Get teleported to town"], 1,
       "At 0 HP, a PC is usually unconscious and starts death saves on their turns, unless massive damage causes instant death."),
    mc("cbt-heal", COMBAT, "If an unconscious creature at 0 HP receives healing, it:",
       ["Stays unconscious but stable", "Regains hit points and regains consciousness",
        "Must still finish death saves", "Gains temporary hit points only"], 1,
       "Any healing that restores hit points brings the creature back to consciousness with that HP, and death saves reset."),
    typed("cbt-d20-hit", COMBAT, "What number on a d20 attack roll is an automatic hit (critical hit)?", "20",
          "A natural 20 on an attack roll is a critical hit and hits regardless of modifiers or AC.",
          accept=["natural 20", "nat 20"]),
]

# Characters, Races & Classes
QUESTIONS += [
    mc("chr-class", CHAR, "A class mainly determines:",
       ["Only your character's name", "Core abilities, proficiencies, and how you contribute in adventures",
        "Your alignment only", "The DM's rules"], 1,
       "Class defines your role and features: fighting style, spellcasting, skills, hit dice, and progression."),
    mc("chr-race", CHAR, "In 5e character creation, a character's species/race choice typically provides:",
       ["Traits like size, speed, languages, and special abilities", "No mechanical effect",
        "Only a portrait", "Your starting gold only"], 0,
       "Species/race options grant traits and flavor. Depending on rules used, ability bonuses may come from race or another source; always follow your table's rules."),
    mc("chr-hp", CHAR, "A character's hit points represent:",
       ["Only physical wounds", "A mix of toughness, luck, and ability to avoid lethal harm",
        "Gold carried", "Spell power only"], 1,
       "HP is an abstract measure of endurance and survivability. Losing HP doesn't always mean a literal wound until you reach 0."),
    mc("chr-ac", CHAR, "Armor Class represents:",
       ["How much damage you deal", "How hard you are to hit effectively", "Your initiative bonus", "Your level"], 1,
       "AC combines armor, Dexterity, shields, and other defenses. Attackers must meet or beat it to hit."),
    mc("chr-background", CHAR, "A background usually gives:",
       ["Skill proficiencies, equipment, and story flavor", "A bonus action every turn", "Extra attacks",
        "Immunity to damage"], 0,
       "Backgrounds connect your character to the world and provide proficiencies, tools/languages, equipment, and roleplay hooks."),
    mc("chr-alignment", CHAR, "Alignment is:",
       ["A strict script you must follow", "A general guide to personality/ethics, not a straitjacket",
        "A combat stat", "Required to cast spells"], 1,
       "Alignment can help roleplay, but it should not override sensible character choices or table fun."),
    mc("chr-fighter", CHAR, "A Fighter is generally known for:",
       ["Martial combat proficiency and weapon/armor versatility", "Only healing spells", "Avoiding all armor",
        "Being unable to use weapons"], 0,
       "Fighters excel in combat, with strong weapon/armor proficiencies and features that improve martial effectiveness."),
    mc("chr-wizard", CHAR, "A Wizard primarily relies on:",
       ["A spellbook and Intelligence-based spellcasting", "Rage and heavy weapons only", "Sneak Attack only",
        "Divine oaths only"], 0,
       "Wizards study magic through spellbooks. Intelligence is their spellcasting ability, and they prepare spells from known spells in their book."),
    mc("chr-level", CHAR, "When characters level up, they typically gain:",
       ["New features, possible HP increase, and sometimes higher proficiency bonus", "A new character sheet with no history",
        "Only cosmetic changes", "Fewer abilities"], 0,
       "Leveling up represents growth: more HP, class features, spell options, and occasionally improved proficiency bonus."),
    typed("chr-six-abilities", CHAR, "How many ability scores does every D&D 5e character have?", "6",
          "Every character has six ability scores: Strength, Dexterity, Constitution, Intelligence, Wisdom, and Charisma.",
          accept=["six"]),
]

# Magic, Spells & Resting
QUESTIONS += [
    mc("mag-cantrip", MAGIC, "A cantrip is:",
       ["A spell that can be cast without using a spell slot", "A spell that always deals fire damage",
        "Only available after a long rest", "A magic item"], 0,
       "Cantrips are simple spells you can cast at will. Many become stronger at higher character levels."),
    mc("mag-slot", MAGIC, "Spell slots represent:",
       ["Physical items in your backpack", "Limited magical energy for casting leveled spells",
        "Your number of weapons", "Only ritual spells"], 1,
       "Leveled spells usually consume a spell slot. Slots return after resting as defined by your class."),
    mc("mag-conc", MAGIC, "If a spell requires concentration, the caster:",
       ["Can concentrate on any number of such spells", "Can maintain only one concentration spell at a time",
        "Never needs to roll checks", "Must stand still forever"], 1,
       "Concentration limits you to one concentration spell. Taking damage may require a Constitution save to maintain it."),
    mc("mag-conc-dmg", MAGIC, "When you take damage while concentrating, you usually must:",
       ["Drop concentration automatically", "Make a Constitution saving throw to keep concentrating",
        "Roll initiative", "Spend a spell slot"], 1,
       "The DC is 10 or half the damage taken, whichever is higher (some rules details vary). Fail and concentration ends."),
    mc("mag-ritual", MAGIC, "A ritual spell can be cast:",
       ["Only in combat", "Without a slot if cast with extra time, if the caster has ritual casting",
        "Only by Wizards", "Never outside a temple"], 1,
       "Ritual casting takes longer but doesn't expend a spell slot, when the spell has the ritual tag and your feature allows it."),
    mc("mag-short-rest", MAGIC, "A short rest is at least:",
       ["1 minute", "1 hour", "8 hours", "24 hours"], 1,
       "A short rest takes at least 1 hour of light activity. Some classes recover features or spend Hit Dice during it."),
    mc("mag-long-rest", MAGIC, "A long rest is at least:",
       ["1 hour", "4 hours", "8 hours", "12 hours"], 2,
       "A long rest is typically 8 hours with sleep/light rest. It restores HP, some abilities, and usually spell slots depending on class."),
    mc("mag-hit-dice", MAGIC, "Hit Dice are commonly spent during:",
       ["A short rest to recover hit points", "Initiative rolls", "Buying equipment", "Casting cantrips"], 0,
       "During a short rest, you can spend Hit Dice to regain HP, adding your Constitution modifier per die spent."),
    mc("mag-spell-attack", MAGIC, "A spell attack roll is used when:",
       ["The spell description calls for an attack roll against AC", "Any spell is cast", "A spell heals someone",
        "You take a long rest"], 0,
       "Some spells require attack rolls; others force saving throws or just work. Always read the spell's description."),
    typed("mag-one-conc", MAGIC, "How many concentration spells can a character maintain at once?", "1",
          "You can concentrate on only one spell at a time. Starting another concentration spell ends the first.",
          accept=["one"]),
]

# Equipment, Exploration & Adventuring
QUESTIONS += [
    mc("gear-gp", GEAR, "In D&D currency, gp stands for:",
       ["Game points", "Gold pieces", "General power", "Guild pass"], 1,
       "Gold pieces are the common currency unit. There are also copper, silver, electrum, and platinum in the standard system."),
    mc("gear-armor", GEAR, "Wearing armor you are not proficient with can:",
       ["Give you extra AC", "Impose disadvantages/penalties, such as on some rolls and spellcasting depending on rules",
        "Have no effect", "Double your speed"], 1,
       "Lack of armor proficiency is a real drawback. Check class proficiencies before equipping armor."),
    mc("gear-pack", GEAR, "An adventurer's pack is useful because it:",
       ["Contains gear for exploration like rope, torches, or rations", "Replaces all class features",
        "Is required to roll initiative", "Only stores gold"], 0,
       "Basic equipment supports exploration and problem solving. The right gear can prevent or solve dangerous situations."),
    mc("gear-light", GEAR, "In dark areas without light, characters may have trouble:",
       ["Seeing, which can affect Perception and attacks", "Talking", "Taking rests", "Gaining levels"], 0,
       "Darkness imposes vision limits. Some creatures have darkvision, but light sources and positioning still matter."),
    mc("gear-trap", GEAR, "A cautious party dealing with a possible trap might:",
       ["Rush through loudly", "Use Perception/Investigation, tools, and careful narration",
        "Ignore it because traps are rare", "Delete the dungeon"], 1,
       "Players describe actions; the DM may call for checks. Thieves' tools, careful probing, and smart planning help."),
    mc("gear-travel", GEAR, "During travel/exploration, the party may assign activities such as:",
       ["Navigating, scouting, tracking, or watching for danger", "Only rolling damage", "Skipping all encounters automatically",
        "Casting only cantrips"], 0,
       "Travel procedures help structure exploration. Clear roles make the world feel active and give players agency."),
    mc("gear-rations", GEAR, "Tracking rations, ammo, or light can be important because:",
       ["It adds resource pressure and realism when the DM uses it", "It is forbidden in 5e",
        "It replaces all combat", "It gives infinite healing"], 0,
       "Some tables track resources closely; others abstract them. Resource management can create meaningful choices."),
    mc("gear-merchant", GEAR, "When buying or selling gear, players should:",
       ["Assume every item is always available", "Check with the DM about availability, price, and setting",
        "Ignore gold costs", "Only use weapons found in combat"], 1,
       "The DM controls shop stock and prices by setting. Not every village has every item."),
    mc("gear-stealth", GEAR, "Heavy noisy environments or bright light can make Stealth:",
       ["Easier", "Harder or impossible depending on circumstances", "Automatic", "Irrelevant in all cases"], 1,
       "Stealth depends on fiction and rules. The DM considers cover, light, noise, and observers."),
    typed("gear-d20-check", GEAR, "What die do you roll for an ability check to pick a lock or search a room?", "d20",
          "Ability checks use a d20 plus relevant modifiers. The DM may also ask for tool proficiency where appropriate.",
          accept=["a d20", "20-sided die"]),
]

# DMing, Story & Running the Game
QUESTIONS += [
    mc("dm-role", DM, "The Dungeon Master's main role is to:",
       ["Control every player decision", "Present the world, adjudicate rules, and facilitate fun",
        "Defeat the players", "Play only combat"], 1,
       "The DM describes situations, runs NPCs/monsters, makes rulings, and keeps the game moving. The goal is shared fun."),
    mc("dm-ruling", DM, "When a rule is unclear mid-game, a good DM practice is to:",
       ["Stop the game for an hour every time", "Make a fair ruling, note it, and revisit later if needed",
        "Always pick the harshest option", "Let players ignore all rules"], 1,
       "Keep momentum with a reasonable ruling. Consistency and fun matter more than perfect rule lookup in the moment."),
    mc("dm-npc", DM, "An NPC is:",
       ["A nonplayer character run by the DM", "A new player class", "A type of dice", "A magic weapon"], 0,
       "Nonplayer characters include allies, villagers, villains, and monsters. They make the world feel alive."),
    mc("dm-hook", DM, "An adventure hook is:",
       ["A weapon attachment", "A reason or prompt that draws characters into an adventure",
        "A rule for grappling", "A type of trap"], 1,
       "Hooks give players a clear reason to act: a plea for help, a mystery, a reward, or a threat."),
    mc("dm-balance", DM, "Good encounter design should consider:",
       ["Only monster damage", "Party level, resources, objectives, and fun pacing",
        "Making every fight unwinnable", "No story context"], 1,
       "Encounters should fit the story and challenge level. Mix combat, social, and exploration for variety."),
    mc("dm-yes", DM, "The 'yes, and' / 'yes, but' mindset means:",
       ["Always say no to players", "Accept creative ideas when possible while applying consequences or limits",
        "Let players break every rule", "Ignore the story"], 1,
       "Reward creativity, but keep the world consistent. Success, partial success, or complications can all move play forward."),
    mc("dm-safety", DM, "A session zero or safety tools help by:",
       ["Removing all roleplay", "Setting expectations, boundaries, and tone before or during play",
        "Making the DM unbeatable", "Replacing character sheets"], 1,
       "Clear expectations about themes, boundaries, and play style help everyone feel comfortable and have fun."),
    mc("dm-prep", DM, "DM preparation is most effective when it focuses on:",
       ["Scripting every player choice", "Key locations, NPC motives, likely encounters, and flexible notes",
        "Only memorizing monster stats", "No preparation at all"], 1,
       "Prepare situations, not rigid scripts. Players will surprise you; flexible prep adapts better."),
    mc("dm-story", DM, "Player choices should:",
       ["Never affect the world", "Have meaningful consequences in the story when possible",
        "Only matter in combat", "Be ignored by the DM"], 1,
       "Consequences make decisions matter. Even failures can create interesting new directions."),
    typed("dm-npc-full", DM, "What does NPC stand for?", "nonplayer character",
          "NPC stands for nonplayer character - any character in the world controlled by the DM rather than a player.",
          accept=["non-player character", "non player character"]),
]

# Study Guide
STUDY = {
    CORE: """CORE RULES & TABLE BASICS
  The d20 is the main die for checks, attacks, and saves.
  Roll: d20 + ability modifier + proficiency bonus (if applicable) vs DC or AC.
  Meeting a DC/AC is a success/hit. Natural 20 attack = critical hit; natural 1 attack = miss.

ADVANTAGE / DISADVANTAGE
  Advantage: roll 2d20, keep higher. Disadvantage: keep lower.
  They cancel each other 1-for-1 to a normal roll; they do not stack.

TIME & STRUCTURE
  Combat round ~ 6 seconds. Turns happen in initiative order.
  Exploration/social play is more flexible; the DM sets pacing and calls for rolls when needed.

TABLE HABITS
  Be clear about intent: say what your character does, not just the rule you want.
  Work as a team, track your turn resources, and keep notes on quests/NPCs.""",
    ABILITY: """ABILITIES, CHECKS & SKILLS
  Six abilities:
    STR - physical force, Athletics.
    DEX - agility/reflexes, AC/initiative/Stealth/Acrobatics.
    CON - endurance, hit points, concentration/resilience saves.
    INT - reasoning/memory, Arcana/History/Investigation.
    WIS - awareness/intuition, Perception/Insight/Survival.
    CHA - influence/presence, Persuasion/Deception/Intimidation.

CHECKS, SAVES, CONTESTS
  Ability check: attempt an uncertain action. DM sets ability/skill and DC.
  Saving throw: react to danger/effect. DC set by effect/spell/trap.
  Contest: opposing rolls compared; higher total wins.
  Passive check: 10 + modifiers, used for steady awareness without rolling.""",
    COMBAT: """COMBAT & ACTIONS
  Initiative: d20 + Dex mod sets turn order.
  On your turn: move + 1 action + maybe 1 bonus action. Reaction: 1 per round.

COMMON ACTIONS
  Attack, Cast a Spell, Dash, Disengage, Dodge, Help, Hide, Ready, Search, Use an Object.

ATTACKS
  Attack roll: d20 + ability mod + proficiency (if proficient) vs AC.
  Damage: roll weapon/spell damage dice + relevant modifier.
  Critical hit (nat 20): roll damage dice twice.

POSITIONING & SURVIVAL
  Cover grants AC/Dex save bonuses (+2 half, +5 three-quarters).
  Opportunity attack: reaction when enemy leaves your reach.
  0 HP: unconscious and death saves for PCs; healing restores consciousness.""",
    CHAR: """CHARACTERS, RACES & CLASSES
  A character concept combines story + mechanics: class, background, personality, and abilities.
  Class gives core features, hit dice, proficiencies, and role in party.
  Background gives skills/tools/languages and story hooks.

CORE STATS
  HP: survivability. AC: hard to hit. Initiative: turn order.
  Proficiency bonus grows with level and applies where trained.

STARTER SET MINDSET
  Learn what your class does best, but don't feel boxed in. Creative non-combat solutions matter.
  Keep your sheet readable: know your attack bonus, damage, AC, spell save DC, and key skills.""",
    MAGIC: """MAGIC, SPELLS & RESTING
  Cantrips: at-will spells, no slot.
  Leveled spells: usually cost spell slots; slot level can affect effect if cast higher.
  Spell attack or save DC: depends on spell and caster stats.

CONCENTRATION
  Only one concentration spell at a time. Damage can force a CON save to maintain it.
  Starting a new concentration spell ends the old one.

RESTING
  Short rest (1 hour): spend Hit Dice to heal; some features recover.
  Long rest (8 hours): major recovery; most classes regain spell slots and HP.
  Read class/spell text carefully - details matter.""",
    GEAR: """EQUIPMENT, EXPLORATION & ADVENTURING
  Gear enables problem solving: light, rope, rations, tools, healing, and weapons matter.
  Armor/shields affect AC; weapons determine damage and properties.
  Use proficiency rules: non-proficient armor/tools can be a drawback.

EXPLORATION
  Ask questions: what do I see, hear, smell? Where are exits? What looks dangerous?
  Common checks: Perception (notice), Investigation (deduce/search), Stealth (hide), Survival (track/navigate).
  Resource tracking (light, food, ammo) depends on table style but rewards planning.

SOCIAL PLAY
  Roleplay first, roll when outcome is uncertain. Persuasion, Deception, Intimidation, and Insight drive social scenes.""",
    DM: """DMING, STORY & RUNNING THE GAME
  DM role: referee, narrator, world-builder, and facilitator of fun.
  Prepare situations, not scripts: key NPC goals, locations, clues, and flexible encounters.

RUNNING THE TABLE
  Call for rolls only when outcome is uncertain and stakes matter.
  Use "fail forward" when useful: failure can add complication instead of stopping play.
  Keep pacing balanced: combat, exploration, and roleplay.

GOOD PRACTICES
  Be fair and consistent; make quick rulings and review later.
  Reward player creativity and teamwork.
  Use safety tools/session expectations. Make sure everyone is comfortable with tone and content.
  Track initiative, HP, conditions, and notes clearly.""",
}

EXAM_OVERVIEW = """HOW TO USE THIS TRAINER
  Goal: build confidence with 5e Starter Set fundamentals, not memorize every rule.
  Read a study section, then run its mastery test. Missed questions return until correct.
  After categories feel solid, run all-topics mastery and review explanations.

STARTER SET LEARNING PATH
  1) Core rules: d20, modifiers, DC/AC, advantage/disadvantage.
  2) Abilities and skills: know what each ability is used for.
  3) Combat flow: initiative, action economy, attacks, damage, 0 HP.
  4) Character basics: class role, proficiencies, HP/AC, leveling.
  5) Magic/rests: cantrips, slots, concentration, short/long rests.
  6) Exploration/gear: light, tools, checks, resource choices.
  7) DM basics: rulings, hooks, pacing, safety, flexible prep.

TABLE TIPS
  Ask "What do I want to do?" then let rules support that intent.
  Keep turns moving: know your options before your turn.
  Take notes on names, quests, and clues.
  Roleplay is not optional fluff - it creates choices and fun.
  When unsure, ask the DM; when DMing, make a fair call and keep going.

IMPORTANT
  This is an original study aid for learning D&D 5e basics inspired by Starter Set play.
  It is not affiliated with or endorsed by Wizards of the Coast.
  For exact rules wording and official content, use your official rulebooks/materials."""

CONFIG = {
    "title": "D&D 5e Mastery Trainer",
    "subtitle": "Learn D&D Starter Set fundamentals by study, quiz, and mastery repetition.",
    "progress_file": os.path.expanduser("~/.dnd-mastery-progress.json"),
    "categories": CATEGORIES,
    "questions": QUESTIONS,
    "study": STUDY,
    "exam_overview": EXAM_OVERVIEW,
    "disclaimer": (
        "Original study aid for learning D&D 5e basics. Not affiliated with or endorsed by Wizards of the Coast. "
        "Use official books/materials for exact rules text."
    ),
}


if __name__ == "__main__":
    try:
        run_app(CONFIG)
    except (KeyboardInterrupt, EOFError):
        print("\nSession ended. Progress is saved.")
