# Richard's Math Marathon:
[text](main.py) ![text](data/images/preview.png) ![text](data/images/preview2.png) ![text](data/images/preview3.png) ![text](data/images/preview4.png) ![text](data/images/preview5.png)
![alt text](data/images/preview6.png)![alt text](data/images/preview7.png) 

# Why I made this game:
A dedication for a teacher, who teaches maths and statistics. This game earns to give the player an experience with quiz like mechanics to better their skills. A player will be given a time before a question thrown by Sir Richard approaches the player, in that time he is presented 3 choices, he must find the correct answer before then to survive the marathon.

# Gameplay
3 lives
Score and High Score(saves)
Stars (correct answers)
Click book to learn stats and math formulas
Pause (esc)
Jump(space)

Avoid cars and cone to not lose a live
Get lives and Stars 
- Stars 
- Lives for regaining lives

Gameboosts : 
- Shield  > gives you immunity from wrong answer , time out, and obstacles DURATION = 15 SECS
- 2x Star  > gives you double the stars DURATION = 20 SECS
- slowtime > slows down the time DURATION = 10 SECS
- Golden Heart (Rare) > 2 hearts give
- Black Heart > Instant death
 
== Set Keybinds on settings ==
Default you can use A,S,D keys for Choosing answers.. you can change this on Pause,settings, set keybinds...

==Shop==

After gathering enough stars, buy skins and backgrounds to customize tour experience at Menu, Shop...

Practice mode

No Time limit
No score
Casual gamemode

== If run out of lives, Continue but cost stars (10 stars), gives 1 live



# Learnings 
I learned how to use dictionary 
Sometime "" is not needed specially for numbers in a dictionary, I learned the hard way wheb determining if an answer is correct

Multiple lines text without long code
Using weight

Inventing json
How to nest def inside of def
inflate_ip



Assets made:
 -  Player (w/animations?)
 -  Background (if possible changing background synced with chasing)
 -  Road (space at rge bottom for choices)
 -  Sky
 -  Richard (w/animations 
 -  Button for choices (one normal version and one for highlight wheb mouse is hovering)
 -  Formulas 
 -  New  Ui
 -  Menu
 -  OBSTACLES (CARS, cone)
 -  Shield collectible
 -  Heart collectible
 -  Slow Time collectable 


# Features 

Week 6
 -  Showing the background and assets as well as Richard and the player
 -  Buttons showing
 -  Show formula
 -  Randomize formulas 
 -  Delay before next questions
 -  Make formulas move toward player 
 -  Book for learnibg
 -  Button choices rect
 -  Button lights up when mouse is there
 -  Button choices synced with random formula
 -  Make formulas disappear when player solve using button 
 -  Make state (solved, hit, and game over)
 -  Win or lose
 -  3 hearts for survival 
 -  If you get 1 answer wrong you move on 
 -  Animations for player
 -  Make score
 -  Save the best score
 -  Stars 
 -  Menu
 -  Pause

Week 7
 -  Pause dark bg (transparent)
 -  Lose red bg(transparent)
 -  Better user interface (hearts ,stars)
 -  Tutorial
 -  Countdown before start
 -  Countdown additional effects based on timee left before start
 -  Restart (under pause)
 -  Pause highlights button that is hovered by button
 -  Correct effect
 -  Incorrect effect
 -  Change scoring from tine to answered
 -  Other mechanics like jumping(dinosaur)
 -  Cactus like obstacle 
 -  Collectibles star
 -  Collectibles (immunity)
 -  Collectibles (regain heart)

Week 8
 -  Expand the hitbox of choices to click the button easier 
 -  Save the star count
 -  Ui for gameboost
 -  Ui show durations using bar
 -  Music

 -  Practice mode
 -  Practice mode: Randomize question, Choices 
 -  Practice mode: if you get wrong answer shows the correct answer with green color
 -  Practice mode: Book button 

=GameBoosts= ( 3 gameboost )
 -  Time slow
 -  Stars multiplier
 -  Shield
 -  Shield works with question,obstacle, and wrong answer

 -  Gameboost duration pauses 
 -  Difficulty section in Main menu
 -  Shows easy medium and difficulty
 -  Save difficulty choosed
 -  Link to main game
 -  Changes speeds of questions obstacle and RdEL in game
 -  Highlights choosen difficulty and saved one
 -  Difficulty in settings in pausemenu
 

 -  Combo 
 -  Combo disappear after losing lives or incorrect question
 -  Fading text of combo
 -  Additional effects( like for the game boosts [ dark effect for slowtime, greenish effect for Shield, yellowish for 2xstar)
 -  Pause_settings (mute sounds)



Week 9 :
 -  Text for receiving a gameboost (like "2xstar ", "Slowtime")
 -  Fading text of the Receiving Gameboost
 -  Shows RdEl duration in text
 -  RdEL text has different colors based on what you received 

 -   Modify settings to divide settings into 4 clickable buttons, each opening their respective tab
 -   1st button = Difficulty tab (clickable) [pausemenu/settings/Difficulty]This Allow players to choose game difficulty.  same as last update

 -   2nd button = Music tab (clickable) [pausemenu/settings/Music]
 -   Save settings (mute sound)
 -   Use ON and OFF toggle for mute sound

 -  3rd button = Hitbox tab (clickable) 
 -  Add option to toggle hitbox visibility ON/OFF
 -  Saves if you turn on or off the hitbox

 -  Key bindings for buttons
 -  4th button jn settings for setting keybinds
 -  Shows current keybinds for the 3 buttons
 -  Change the keybinds by clicking it and clicking a key in your laptop
 -  Saves your new keybind for the button choices

 -  Display the keybinds on the upper right of the button choices with small text 

 -  If run out of lives, Continue but cost stars (10 stars), gives 1 live

Road Elements:
 -  Black heart = Instant death potion RdEL
 -  Gold heart (+2 lives)

 -  Change Practice Mode background

Star shop :
 -   Character skins (unlock different player appearances)
 -  Backgrounds
 -  Buyable
 -  Saves what is owned
 -  If bought shows the button "use" and if currently using shows the button as "using"
 -  Decrease star when buy bases on the price and saves it
 -  Link it to the game
 -  You can use skins and backgrounds you want after you buy it
 -  Won't allow purchase if stars is not enough
 -  Fading text wheb star decreases

Difficulty Changes  :
 -  Different spawn rates for both Obstacle and Road Elements or gameboost based in difficulty 






Soon:
 -  If an item is in slot 1 go to slot 2
 -  If item duration is slot 1 run out next item go to slot 1
 -  Practice Mode :
 -   Skip questuon option item
Achievements  :
 -  Milestones (you've answer __ , you answered consecutively for ___, you got a scored of ___ without losing lives,  etc).

Practice Mode :
 -  Option for more difficult [ click to show a question for a specific time like only shows it for 3 seconds]
 -  Game stats

 -  Combo rewards like double the score
 -  Json for loading choices instead of formula
 -  Boss fight
 -  Quicktime 
 -  Multiplayer?? (Soon)



# Current Questions 

 - Formulas :
 - T test
 - F test
 - Range
 - Mean
 - Median odd
 - Median even
 - Median
 - Mode
 - Standard deviation
 - Variance 

Equations:
5 + (4 * 3)= 17
3* 5/2 + 5= 12.5
8÷4+5×3=17
2×(4+2)=12

 # Developer Notes

- there is one bug right now if the countdown finishes it just stay there without anything happening , in this case just restart (I haven't fix it yet)
- the hitbox of the cars cone and Road Elements(RdEL) is  not  visible  , you can change this at settibgs  to make sure you see where you should and a
Where you shouldn't jump to not touch



# How to install

You may download the Linux exe (no windows for now)

Or you may download source 

After you download exe make sure to give acces to run as executable either in the files or in the console with chmod 

The run by double clicking 

RichardMathMarathon

or in at the terminal
./main.py

