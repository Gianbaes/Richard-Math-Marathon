# Richard-Math-Marathon
![alt text](data/images/preview.png)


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
- Stars (80% chance of spawning)
- Lives for regaining lives(20% chance of spawning)



# Learnings 
I learned how to use dictionary 
Sometime "" is not needed specially for numbers in a dictionary, I learned the hard way wheb determining if an answer is correct

Multiple lines text without long code

Using weight

#progress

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



Features 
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


FUTURE PLANS
-  Music
-  Combos
-  Sound effects 
-  Power UP
-  Time freeze
-  Shield
-  Star shop
-   Character skins (unlock different player appearances)
-  Achievements 
-  Changing backgrounds 
-  Json for loading choices instead of formula
-  Boss fight
-  Quicktime


Current Questions 

Formulas :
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

Developer Notes

- there is one bug right now if the countdown finishes it just stay there without anything happening , in this case just restart (I haven't fix it yet)
- the hitbox of the cars cone and Road Elements(RdEL) is visible this is ti make sure you see where you should and a
Where you shouldn't jump to not touch it 


How to install

You may download the Linux exe (no windows for now)

Or you may download source 

After you download exe make sure to give acces to run as executable either in the files or in the console with chmod 

The run by double clicking 

RichardMathMarathon

or in at the terminal
./main.py

