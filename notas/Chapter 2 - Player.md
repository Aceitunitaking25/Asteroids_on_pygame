👉🏻 Modules is a way to not have a massive file with all the code inside, so it is a methodology that will be used here

## Section 1 - Modules

👉🏻 Games often have a lot of **magic numbers** to represent things like player speeds, item costs, or attack damage. 
👉🏻 Thus, here will be used an specific file to store these numbers, called **`constants.py`**, with the following information:
![[Pasted image 20251107161801.png]]

🟢 Imported into the main.py file:

![[Pasted image 20251107161844.png]]

## Section 3 - Game loop

👉🏻 The simplest game loop has 3 steps:

1. Check for player inputs
2. Update the game world
3. Draw the game to the screen

👉🏻 In this part i will focus only in the third step