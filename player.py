from typing import Tuple, List, Dict, Union
from marble import Marble
import marble
import copy
from board import Board
import random

Coordinates = Tuple[int, int]
"""
Chen.Levy_1234
206619025
chen levy
"""


class Player:
    """A class represents a player in a game of Chinese checkers"""

    def __init__(self, name: str):
        # player name
        self.__name = name
        # tuple with numbers of wins and looses (wins, looses)
        self.__grade = (0, 0)
        # the marbles colour of this player in this game
        self.__temp_colour = ""
        # number of plays that player was play
        self.__num_of_plays = 0

    def get_name(self) -> str:
        return self.__name

    def get_colour(self) -> str:
        return self.__temp_colour

    def start_play_game(self, colour: str) -> None:
        self.__num_of_plays += 1
        self.__temp_colour = colour

    def __str__(self) -> str:
        my_str = self.__name + "\n" + str(self.__grade)
        return my_str

    def set_colour(self, col: str) -> bool:
        self.__temp_colour = col
        return True

    def try_one_marble_human(self, loc: Coordinates, board: Board()) -> (
            Coordinates):
        """The function performs a player's attempt to move with a selected
           marble on the current board,
           The function receives a cell containing the marble that the player
           chose to move and an up-to-date board of the game,
           When the player decides that he has finished his turn, the function
           returns the last coordinate to which the marble will move"""
        temp_board = copy.deepcopy(board)
        target = (0, 0)
        finish = False
        while finish is False:
            my_marble = Marble(loc)
            possible_moves = temp_board.move_requirements(my_marble)
            # If it is not possible to move with the marble
            if len(possible_moves) == 0:
                break
            print(possible_moves)
            temp_target = input("please write target location from list. "
                                "write like 1,2")
            temp_target = marble.str_to_cord(temp_target)
            try:
                temp_target = Coordinates(temp_target)
            except Exception:
                print("not feet to Coordinates = Tuple[int, int]")
            while temp_target not in possible_moves:
                temp_target = input("please write legal target location from "
                                    "list. write like 1,2/n "
                                    "If you want stop use this marble or you "
                                    "finish write x")
                if temp_target == "x":
                    finish = True
                    break
                temp_target = marble.str_to_cord(temp_target)
                # the player not finish
            if temp_target != "x":
                target = (temp_target[0], temp_target[1])
                if temp_board.move_marble(loc, target) is False:
                    print("prob")
                # If the player did not jump over his marble and
                # is therefore not entitled to another move
                if (0 <= abs(target[0] - loc[0]) <= 1 and 0 <=
                        abs(target[1] - loc[1]) <= 2):
                    finish = True
                # The player is entitled to an additional move
                else:
                    loc = (temp_target[0], temp_target[1])
                print(temp_board)
        return target

    def player_turn(self, colour: str, board: Board()) -> list[Coordinates]:
        """The function takes a single player's turn
        The function gets the color of the player playing and the current board
        And when he decides to end his turn, the board is return the marble
        and the target locations"""
        finish = False
        while finish is False:
            print(board)
            my_marbles_locs = board.get_marbles_by_colour(colour)
            print(my_marbles_locs)
            # choose marble for move
            marble_for_move = input("please choose marble to move. "
                                    "write like 1,2")

            try:
                marble_for_move = marble.str_to_cord(marble_for_move)
            except ValueError:
                print("Its not Coordinate")
            while marble_for_move not in my_marbles_locs:
                marble_for_move = input("please choose legal marble to move. "
                                        "write like 1,2")
                marble_for_move = marble.str_to_cord(marble_for_move)
            # get the last location for the move marble
            temp_target = self.try_one_marble_human(marble_for_move, board)
            ask_end = input("do you finish your turn? please write Y or N")

            if ask_end == "Y" and temp_target != (0, 0):
                finish = True
                # if temp_target != (0, 0):
                board.move_marble(marble_for_move, temp_target)
                move = [marble_for_move, temp_target]
        return move

    def computer_turn(self, colour: str, board: Board, loc_for_move=None) \
            -> tuple:
        """The function executes a random computer turn
        Receives a board, the player's color and a place to move to and returns
        True and the place to move to if the computer has chosen a place to move
        to otherwise returns false and empty coordinates"""
        if loc_for_move is not None:
            if random.random() > 0.5:
                return False, [None, None]
        if loc_for_move is None:
            print(board)
            my_marbles_locs = board.get_marbles_by_colour(colour)
            possible_moves = []
            while len(possible_moves) == 0:
                loc_for_move = random.choice(my_marbles_locs)
                my_marble = Marble(loc_for_move)
                possible_moves = board.move_requirements(my_marble)
        else:
            my_marble = Marble(loc_for_move)
            possible_moves = board.move_requirements(my_marble)
            if len(possible_moves) == 1:  # only return back
                return False, [None, None]

        if len(possible_moves) > 0:
            my_target = random.choice(possible_moves)
            board.move_marble(loc_for_move, my_target)
            my_last_target = my_target
            print(board)
            # The computer is entitled to an additional move
        move = [loc_for_move, my_last_target]
        return True, move

    def end_game(self, grade: int) -> None:
        """When the game ends, scores are updated for the players
        Receives a number that represents whether the player won or not and
        updates the number of his wins and losses"""
        wins = self.__grade[0]
        loses = self.__grade[-1]
        if grade == 1:
            wins += 1
        else:
            loses += 1
        self.__grade = (wins, loses)
        self.__temp_colour = ""
