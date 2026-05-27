from player import Player
from typing import Tuple, List, Dict, Union
from marble import Marble
import copy
from board import Board
import random

Coordinates = Tuple[int, int]
"""
Chen.Levy_1234
206619025
chen levy
"""

last_line_tar = {"B": 16, "R": 0, "G": 4, "Y": 4, "P": 12, "W": 12}
far_tar_loc = {"B": (16, 12), "R": (0, 12), "G": (4, 0), "Y": (4, 12),
               "P": (9, 12), "W": (9, 0)}

"""A class that represents a computer player with a strategy that indicates
the move that will have the most moves with
the same marble and among the moves with that marble prefers the last target to
which the marble will move which is farthest from the rows where the player's
marbles are in the initial state of the board, the marbles that already in
target cell not moved"""


class Computer_1(Player):
    def __init__(self, name=None):
        super().__init__(name)
        self.__name = "computer_1"
        self.__marb_use_last = (0, 0)
        self.round = 0

    def player_turn(self, colour: str, board: Board()) -> list[bool, Coordinates]:
        """A function receives a board and a player's color and executes the
        turn according to the player's strategy"""
        move = self.my_ast_1(board, colour)
        board.move_marble(move[0], move[1])
        return True, move

    def __marbs_not_in_target(self, my_marbs: list, board: Board) -> list:
        """A function receives a board and a list of the locations where the
        player's marbles are
        and returns a list of all the player's marbles that are not already in
        the player's target cells. The target cells are
        the cells to which all the marbles must be transferred forever"""
        my_target_locs = board.target_cells(self.get_colour())
        for marb in my_marbs:
            if marb in my_target_locs:
                my_marbs.remove(marb)
        return my_marbs

    def get_name(self) -> str:
        return "computer_1"

    def my_ast_1(self, board: Board, colour: str) -> list[Coordinates]:
        """The function receives the player's board and color and checks where
        it is correct to move according to the strategy, and returns the
        position of the marble that should be moved and the target to which
        it is correct to move the marble according to the strategy"""
        target = (0, 0)
        max_steps = 0

        my_marbs = board.get_marbles_by_colour(colour)
        if self.__marb_use_last != (0, 0) and len(my_marbs) > 1:
            my_marbs.remove(self.__marb_use_last)

        my_marbs = self.__marbs_not_in_target(my_marbs, board)
        marb_for_move = my_marbs[0]
        for marb in range(len(my_marbs)):
            ququ = []
            loc = my_marbs[(self.round + marb) % (len(my_marbs) - 1)]
            self.count_jumps(loc, board, ququ)
            max_lenght_by_step = self.max_steps(ququ)
            temp_target_loc, sum_steps_for_marb = (self.helper
                                                   (max_lenght_by_step, colour,
                                                    board))
            if sum_steps_for_marb >= max_steps:
                if target != (0, 0) and target != []:
                    # if computer cant do more steps
                    if (abs(temp_target_loc[0] - last_line_tar[colour]) >=
                            abs(target[0] - last_line_tar[colour])):
                        max_steps = sum_steps_for_marb
                        target = temp_target_loc
                        marb_for_move = loc
                else:
                    max_steps = sum_steps_for_marb
                    target = temp_target_loc
                    marb_for_move = loc
        self.round = +1
        if target == (0, 0):
            return
        res = [marb_for_move, target]
        self.__marb_use_last = (target[0], target[1])
        return res

    def count_jumps(self, loc: Coordinates, board: Board, ququ: list) -> None:
        """The function executes all possible moves for the given pawn
        Enters into a list all the options that can be done with each
        step in the board"""
        temp_marb = Marble(loc)
        t_m_v = board.move_requirements(temp_marb)
        if len(t_m_v) == 1 and loc in t_m_v or len(t_m_v) == 0:
            return

        if len(ququ) > 0:
            prev = ququ[-1]
            if ((len(t_m_v) == 2 and prev in t_m_v) or
                    (0 <= abs(prev[0] - loc[0]) <= 1 and
                     0 <= abs(prev[1] - loc[1]) <= 2)):
                ququ.append(loc)
                ququ.append("!")
                return

        for ind in range(len(t_m_v)):
            l = t_m_v[ind]
            if l not in ququ:
                ququ.append(loc)
                self.count_jumps(t_m_v[ind], board, ququ)
        return

    def max_steps(self, steps: list) -> Dict:
        """The function receives a list with all the options for moving any
        marble that may be in the track. Between each option there is a
        question mark. The function selects the longest track for each possible
        position in the track and puts it in the dictionary that corresponds to
        the location of the following marble"""
        max_l_j = {}
        temp_lst = []
        for ind in range(len(steps) - 1, -1, -1):
            if steps[ind] != "!":
                temp_lst.insert(0, steps[ind])
            if (ind != 0 and steps[ind - 1] == '!') or ind == 0:
                if steps[ind] not in max_l_j:
                    max_l_j[steps[ind]] = temp_lst
                else:
                    if len(max_l_j[steps[ind]]) <= len(temp_lst):
                        max_l_j[steps[ind]] = temp_lst
                ind -= 1
                temp_lst = []
        return max_l_j

    def helper(self, max_l_j: Dict, colour: str, board: Board) -> tuple:
        """The function receives a dictionary in which for each location to
        which the marble can be moved, the current one has the longest possible
        route, the function makes combinations between the steps and returns the
        last cell in the longest route and its length"""
        max_lst = []
        copy_max = copy.deepcopy(max_l_j)
        for ind in max_l_j.keys():
            val_ind = copy_max.pop(ind)
            temp_ind = ind
            my_lst = val_ind
            max_lentgh = len(my_lst)
            for rest in copy_max.keys():
                if temp_ind in max_l_j[rest]:
                    ind_place = max_l_j[rest].index(temp_ind)
                    if ind_place + len(my_lst) > len(max_l_j[rest]):
                        my_lst = max_l_j[rest][:ind_place]
                        my_lst.extend(val_ind)
                        temp_ind = my_lst[0]
            copy_max[ind] = val_ind
            if len(max_lst) < len(my_lst):
                max_lst = my_lst
                max_lentgh = len(max_lst)
        if len(max_lst) > 0:
            # If the farthest place to enter is empty
            if board.get_loc_value(far_tar_loc[colour]) == "*":
                # If the farthest place to enter in the list
                if far_tar_loc[colour] in max_lst:
                    my_end = max_lst.index(far_tar_loc[colour])
                    return far_tar_loc[colour], max_lentgh
            return max_lst[-1], max_lentgh
        else:
            return max_lst, 0
