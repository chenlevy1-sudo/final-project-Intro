from typing import Tuple, List
from marble import Marble
from typing import List
tricks: List[str] = []

Coordinates = Tuple[int, int]
"""
Chen.Levy_1234
206619025
chen levy
"""
options_for_colours = dict()
options_for_colours["6"] = ["B", "R", "G", "Y", "P", "W"]
options_for_colours["2"] = ["B", "R"]
options_for_colours["4"] = ["G", "Y", "P", "W"]
options_for_colours["3"] = ["B", "G", "Y"]
colours = ["blue", "red", "purple", "green", "yellow", "white"]
options_for_players = ["2", "3", "4", "6"]
regular_board = [list(" " * 12 + "B" + " " * 12),
                 list(" " * 11 + "B B " + " " * 11),
                 list(" " * 10 + "B B B" + " " * 10),
                 list(" " * 9 + "B B B B" + " " * 9),
                 list("Y " * 4 + "* " * 5 + "G " * 3 + "G"),
                 list(" Y" * 3 + " *" * 6 + " G" * 3),
                 list(" " * 2 + "Y " * 2 + "* " * 7 + "G " * 2),
                 list(" " * 3 + "Y " + "* " * 8 + "G " + " "),
                 list(" " * 4 + "* " * 9 + " "),
                 list(" " * 3 + "P " + "* " * 8 + "W " + " "),
                 list(" " * 2 + "P " * 2 + "* " * 7 + "W " * 2),
                 list(" P" * 3 + " *" * 6 + " W" * 3),
                 list("P " * 4 + "* " * 5 + "W " * 3 + "W"),
                 list(" " * 9 + "R R R R " + " " * 9),
                 list(" " * 10 + "R R R " + " " * 10),
                 list(" " * 11 + "R R " + " " * 11),
                 list(" " * 12 + "R" + " " * 12)]


class Board:
    """A class representing a board in the game of Chinese checkers"""

    def __init__(self):
        # Anywhere on the board where there is no space there is
        # a cell on the board
        # Each letter represents a marble with the color according
        # to the given dictionary
        # * represents an empty cell
        self.__board = [
            list(" " * 12 + "B" + " " * 12),
            list(" " * 11 + "B B " + " " * 11),
            list(" " * 10 + "B B B" + " " * 10),
            list(" " * 9 + "B B B B" + " " * 9),
            list("Y " * 4 + "* " * 5 + "G " * 3 + "G"),
            list(" Y" * 3 + " *" * 6 + " G" * 3),
            list(" " * 2 + "Y " * 2 + "* " * 7 + "G " * 2),
            list(" " * 3 + "Y " + "* " * 8 + "G " + " "),
            list(" " * 4 + "* " * 9 + " "),
            list(" " * 3 + "P " + "* " * 8 + "W " + " "),
            list(" " * 2 + "P " * 2 + "* " * 7 + "W " * 2),
            list(" P" * 3 + " *" * 6 + " W" * 3),
            list("P " * 4 + "* " * 5 + "W " * 3 + "W"),
            list(" " * 9 + "R R R R " + " " * 9),
            list(" " * 10 + "R R R " + " " * 10),
            list(" " * 11 + "R R " + " " * 11),
            list(" " * 12 + "R" + " " * 12)
        ]
        self.__players = dict()
        self.__num_of_players = 0

    def set_board(self, board: list, num_players: int):
        self.__board = board
        self.__num_of_players = num_players

    def get_my_board(self) -> list:
        return self.__board

    def feet_board_for_players_num(self, number: int) -> None:
        """A function that adjusts a starting board to the number of players
        in the game"""
        # remove- dict for the colours that not use in this game
        # and need to remove from board
        remove = {"3": ["W", "R", "P"],
                  "2": ["G", "W", "Y", "P"], "4": ["R", "B"]}
        while str(number) not in options_for_players:
            number = input("The number players illegal please choose from "
                           "{2,3,4,6}")
            number = int(number)
        self.__num_of_players = number
        num_players_str = str(self.__num_of_players)
        if number != 6:
            for row in range(len(self.__board)):
                for col in range(len(self.__board[row])):
                    if (self.__board[row][col] != " "
                            and self.__board[row][col] != "*"):
                        if self.__board[row][col] in remove[num_players_str]:
                            self.__board[row][col] = "*"

    def get_marbles_by_colour(self, colour: str) -> List[Coordinates]:
        """A function that receives a color and returns all the locations
        where there is a marble with the given color"""
        my_marbles = []
        for row in range(len(self.__board)):
            for col in range(len(self.__board[row])):
                if self.__board[row][col] == colour:
                    my_marbles.append((row, col))
        return my_marbles

    def target_cells(self, colour: str) -> list[Coordinates]:
        """A function that receives a string with the nickname of a color
         and retrieves the cells from which the marbles of the same
         color must be moved to in order to win"""
        while colour not in options_for_colours[str(self.__num_of_players)]:
            colour = input("your colour illegal please try again")
        res = []
        if colour == "B":
            targets = "R"
        if colour == "R":
            targets = "B"
        if colour == "G":
            targets = "P"
        if colour == "P":
            targets = "G"
        if colour == "Y":
            targets = "W"
        if colour == "W":
            targets = "Y"
        for row in range(len(regular_board)):
            for col in range(len(regular_board[row])):
                if regular_board[row][col] == targets:
                    res.append((row, col))
        return res

    def __get_next_cell_by_direction(self, loc: Coordinates, direction: str) \
            -> Coordinates:
        """The function receives a position on the board and a direction
        and returns the coordinates of the cell
        closest to the given position in the direction you receive"""
        try:
            temp_marble = Marble(loc)
        except Exception:
            print("not feet to type Coordinates = Tuple[int, int]")
        close_locs = temp_marble.coord_around_me()
        res = close_locs[direction]
        return res

    def move_requirements(self, marble: Marble) -> list[Coordinates]:
        """The function returns all the positions to which the function
        can move the sphere
        Gets the places that are next to the marble, and checks if they are
        available to jump to, for each of the directions (and cells) check
        if there is room to jump
        on the diagonal if each adds to the list using a helper function"""
        if type(marble) != Marble:
            raise TypeError("marble neet be type Marble")
        loc = marble.get_location()
        res = []
        my_close_cells = marble.coord_around_me()
        mar_in_prev_cell = True
        for ind in my_close_cells.keys():
            temp_loc = my_close_cells[ind]
            # Checking whether the cell we received is inside the board
            if (0 <= temp_loc[0] <= 16 and
                    0 <= temp_loc[1] <= len(self.__board[temp_loc[0]]) - 1):
                # Check if the cell is empty - if so you can jump to it
                if self.__board[temp_loc[0]][temp_loc[1]] == "*":
                    res.append(temp_loc)
                    # function that adds to the list locations that can be
                    # jumped to by jumping over other marbles
                    self.__check_direction_steps(loc, res, ind,
                                                 False,
                                                 0)
                elif self.__board[temp_loc[0]][temp_loc[1]] != " ":
                    self.__check_direction_steps(temp_loc, res, ind,
                                                 True,
                                                 0)
        return res

    def __num_of_jumps(self, temp_cell: Coordinates, direction: str) -> list:
        """A function receives a position and counts how many cells there are
        between it and a cell with a marble in it
        If it reaches such a cell - returns the cell it reached and the number
        of cells it counted in list by this order otherwise returns []"""
        res = -1
        next_loc = self.__get_next_cell_by_direction(temp_cell, direction)
        row = next_loc[0]  # Advance to the next cell in the same direction
        col = next_loc[1]

        while 0 <= row <= 16 and 0 <= col <= len(self.__board[row]) - 1:
            if self.__board[row][col] == " ":
                return []
            if self.__board[row][col] != "*":
                loc_and_res = [(row, col), res]
                return loc_and_res
            else:
                res += 1
            next_loc = self.__get_next_cell_by_direction(next_loc, direction)
            row = next_loc[0]  # Advance to the next cell in the same direction
            col = next_loc[1]
        return []

    def __check_direction_steps(self, temp_cell: Coordinates, res: list,
                                direction: str, mar_in_prev_cell: bool,
                                sum_of_jumps: int) -> list:
        """The function checks if there are valid jumps on the diagonal
        in the direction received if there are any updates the list"""
        num_of_jumps = -100
        # if last cell empty
        if not mar_in_prev_cell:
            jumps = self.__num_of_jumps(temp_cell, direction)
            if len(jumps) > 1:
                coord = (jumps[0][0], jumps[0][1])
                num_of_jumps = jumps[1] + 1
        else:
            num_of_jumps = sum_of_jumps
            coord = (temp_cell[0], temp_cell[1])
        if num_of_jumps > -100:
            for ind in range(num_of_jumps + 1):
                next_loc = self.__get_next_cell_by_direction(coord, direction)
                row = next_loc[0]  # Advance to the next cell in the same direction
                col = next_loc[1]
                if 0 <= row <= 16 and 0 <= col <= len(self.__board[row]) - 1:
                    if self.__board[row][col] != "*":
                        break
                    if ind == num_of_jumps:
                        # if cell empty
                        if self.__board[row][col] == "*":
                            res.append((row, col))
                    coord = (row, col)
                else:
                    break
        return res

    def move_marble(self, marble_loc: Coordinates, new_loc: Coordinates) -> bool:
        """A function that moves a marble on the board
        Gets the current position of the marble and the position to which the
        marble should be moved and returns true if the move occurred otherwise
        returns false"""
        num_play_str = str(self.__num_of_players)
        if (self.__board[marble_loc[0]][marble_loc[1]] not in
                options_for_colours[num_play_str]):
            return False
        marble = Marble(marble_loc)
        options_moves = self.move_requirements(marble)
        my_colour = self.__board[marble_loc[0]][marble_loc[1]]
        self.__board[new_loc[0]][new_loc[1]] = my_colour
        self.__board[marble_loc[0]][marble_loc[1]] = "*"
        return True

    def win_by_col(self, colour: str) -> bool:
        """A function that receives the name of a color and checks if it won,
        if so returns true otherwise false"""
        # if colour in options_for_colours[str(self.__num_of_players)]:
        target_cells = self.target_cells(colour)
        for ind in range(len(target_cells)):
            row = target_cells[ind][0]
            col = target_cells[ind][1]
            if self.__board[row][col] != colour:
                return False
        return True

    def get_colours_in_this_board(self) -> list:
        """A function that returns list with the colors are participating
        in the current game"""
        str_n_o_p = str(self.__num_of_players)
        return options_for_colours[str_n_o_p]

    def get_loc_value(self, loc: Coordinates) -> str:
        """A function that receives a position on the board and returns
        what is inside the cell on the board If the cell is not in the
        board returns NONE"""
        res = None
        row = int(loc[0])
        col = int(loc[1])
        if 0 <= row <= len(self.__board) - 1:
            if 0 <= col <= len(self.__board[row]) - 1:
                res = self.__board[row][col]
        return res

    def __str__(self):
        res = ""
        for row in self.__board:
            res = res + ("".join(row)) + "\n"
        return res
