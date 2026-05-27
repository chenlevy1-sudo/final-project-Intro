from GUI_Menu import Menu
import sys

"""
Chen.Levy_1234
206619025
chen levy
"""
explain="""Welcome to Chinese Checkers game!
In order to launch the game, you will need to declarethe MENU variable
When you activate, a 3-button menu will open for you

The first will allow you to start a new game –
You will need to select the number of players in the game and type in the names
of the players with a space separator between them,
Each name you write will be a player using the game, if you write fewer players
than the number of players you selected, the computer will complete the rest of
the players as computer players running automatically
When you write more players than the selected number, the game will ignore them
and select the first of them, based on the number you wrote.
All players will play with you in the same window, the title will say the name
of the player playing in the same turn and the letter that represents their
color.
The game is conducted by pressing the marbles that are the game's players -
buttons so that pressing your button will indicate to which positions you
can move the player you have chosen.
In the game there is a button that allows the player to end the turn - so if you
want to end your turn before it ends automatically, you can press Im finish


The second button in the main menu will let you choose to continue an
already played game


The third button in the main menu will signal exit from the game.
You can also play through the terminal by creating variables that are main
players and creating a game variable and running a game together with the
players you have built.
The game will print you the clipboard and the appropriate instructions,
and add or download players as when using theGUI.
Hope you enjoy"""

def main():
    if len(sys.argv) > 1:
        if sys.argv[1] == "--help":
            path = "help"
            print(explain)
    else:
        try:
            start = Menu()
        except Exception:
            print("ValueError")


if __name__ == '__main__':
    main()
