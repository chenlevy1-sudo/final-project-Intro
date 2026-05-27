import copy
import random
from typing import Tuple, Dict, Any
import marble
from marble import Marble
from player import Player
from board import Board
import datetime
import os
from comp_player import Computer_1

Coordinates = Tuple[int, int]
"""
Chen.Levy_1234
206619025
chen levy
"""
computer1 = Player("computer")
computer2 = Player("computer")
computer3 = Player("computer")
computer4 = Player("computer")
computer5 = Player("computer")
computer6 = Player("computer")
computer_players = [computer1, computer2, computer3, computer4, computer5, computer6]

player1 = Player("")
player2 = Player("")
player3 = Player("")
player4 = Player("")
player5 = Player("")
player6 = Player("")
players = [player1, player2, player3, player4, player5, player6]

program_directory = os.path.dirname(__file__)


class Game:
    """A representative class for playing in the game of Chinese checkers"""

    num_game = 0  # A global variable that counts the number of games

    def __init__(self, board: Board) -> None:
        self.__my_board = board
        self.__original_board = copy.deepcopy(board)
        self.my_players: Dict[str: Player] = dict()
        self.__turns_order: list[str] = list()
        self.__win: str = None
        self.__my_num = Game.num_game
        Game.num_game += 1
        self.__move_numbers = 0
        self.new_directory_name = "game_" + str(self.__my_num) + "_data"
        self.new_directory_path = os.path.join(program_directory,
                                               self.new_directory_name)
        os.makedirs(self.new_directory_path, exist_ok=True)

    def get_number_game(self) -> int:
        """function get the number of players in this game"""
        return self.__my_num

    def __add_player(self, player: Player, num: int) -> None:
        """function add player to this game"""
        col = self.__turns_order[num]
        self.my_players[col] = player
        player.start_play_game(col)

    def get_coords_by_color(self, color: str) -> list[Coordinates]:
        """The function receives a name of a color and returns a list with all
        the positions where there are marbles of the same color in the board"""
        return self.__my_board.get_marbles_by_colour(color)


    def preparing_game(self, number: int, players) -> None:
        """The function receives a number of players and names of the players
        and adapts the board and the game to the data
        If fewer players were received than the number of players in the game
        the function places computer players in the appropriate places"""
        self.__my_board.feet_board_for_players_num(number)
        self.__original_board = copy.deepcopy(self.__my_board)
        self.__turns_order = self.__my_board.get_colours_in_this_board()
        # Placement of the players on the board and in the game
        comp_player = False
        for ind in range(number):
            # comp_player=False
            temp_colour = self.__turns_order[ind]
            # If a player has been accepted for the current position
            if ind < len(players):
                self.__add_player(Player(players[ind]), ind)
            # add computer players
            else:
                if comp_player is False:
                    comp = Computer_1()
                    self.__add_player(comp, ind)
                    comp_player = True
                else:
                    self.__add_player(computer_players[ind], ind)
        self.__create_log(number, self.my_players)

    def __open_log_file(self, number: int) -> Any:
        """A function receives a game number and opens the corresponding file
        Returns the contents of the file"""
        file_name = f"game_{number}_data.log"
        try:
            with open(file_name, "r") as log_file:
                file_content = log_file.read()
                game_board = [line.strip().split() for line in file_content]
                return game_board
        except FileNotFoundError:
            print(f"File {file_name} not found.")

    def save_game_board_to_log(self):
        """A function that saves the last game board in a file"""
        directory_path = self.new_directory_path
        log_file_name = os.path.join(directory_path,
                                     f"game_{self.__my_num}_board.log")
        with open(log_file_name, "w") as log_file:
            log_file.write(str(self.__my_board))

    def __load_game_board_from_log(self):
        """A function that opens the file where the current game board is
        located and returns its contents"""
        path = self.new_directory_path
        with open(path, "r") as log_file:
            game_board = [line.strip().split() for line in log_file]
        return game_board

    def __log_move(self, player, move):
        """A function that updates the game's file and writes in it the
        move made
        Gets a player's name and the move he made and updates the
        file accordingly"""
        timestamp = datetime.datetime.now().strftime("%Y-%m-%d %H:%M:%S")
        move_num = self.__move_numbers
        name_file = "game_" + str(self.__my_num) + "_log.txt"
        directory_path = self.new_directory_path
        name_file = os.path.join(directory_path, name_file)
        with open(name_file, 'a') as log_file:
            log_file.write(f"Move_number: {move_num}, {timestamp}: "
                           f"Colour: {player[0]} Player {player[1]} "
                           f"made move {move[0]} -> {move[1]}\n")

    def __create_log(self, num_players: int, my_players):
        """A function creates a new file in which the game data will be written"""
        name_file = "game_" + str(self.__my_num) + "_log.txt"
        directory_path = self.new_directory_path
        name_file = os.path.join(directory_path, name_file)
        with open(name_file, 'w') as log_file:
            log_file.write(f"N. game:{self.__my_num}\n "
                           f"Number of Players: {num_players}\n")
            log_file.write("Players:\n")
            for col in my_players.keys():
                temp_name = my_players[col].get_name()
                log_file.write(f"Colour:{col} Player: {temp_name}\n")
            log_file.write("\nGame Start\n")

    def __legal_coord_for_move(self, cord: str, colour: str, temp_board: Board) -> bool:
        """The function receives a board, current player's color and some
        position. Checks if the received position is inside the panel
         and matches the received color, if so returns true otherwise false"""
        my_loc = marble.str_to_cord(cord)
        value = temp_board.get_loc_value(my_loc)
        sign_colour = colour[0].upper()
        if value == sign_colour:
            return True
        else:
            return False

    def __try_for_one_move(self, marble: Coordinates, temp_board) -> Coordinates:
        ##לא בשימוש
        """הפונקציה מדמה תזוזה אפשרית לגולה שמתקבלת ומבצעת אותה על לוח
        שמתקבל הפונקציה מחזירה את המיקום שנבחרה אליו התזוזה"""
        # מוודאת שהבחרה קורדינאטה מתאימה לתזוזה
        my_marble = Marble(marble)
        possible_moves = temp_board.move_requirements(my_marble)
        if len(possible_moves) == 0:
            return "f"

        print(possible_moves)
        target = input("please write target location from list. write like 1,2")
        target = marble.str_to_cord(target)
        while target not in possible_moves:
            target = input("please write legal target location from list. write like 1,2/n "
                           "If you want stop use this marble write x")
            if target == "x":
                return None

            target = marble.str_to_cord(target)
        self.move_marble(temp_board, marble, target)
        return target

    def show_options(self, loc: Coordinates, board: Board) -> list[Coordinates]:
        """A function receives a board and a position where there is a marble
        and returns a list with all the positions to which the received
        marble can move"""
        my_marble = Marble(loc)
        possible_moves = board.move_requirements(my_marble)
        return possible_moves

    def __try_for_one_marble(self, loc: Coordinates) -> Coordinates:
        """The function receives the color of its turn and the position where
        there is a marble with which the player is trying to move now and
        allows him to take a turn - allows the player to make attempts with
        that marble on a copied board until the player confirms that this is his
        last move or until the player cancels the use of that marble the function
        returns the destination to which the expatriate was transferred for
        the last time"""
        temp_board = copy.deepcopy(self.__my_board)
        target = (0, 0)
        finish = False
        while finish is False:
            my_marble = Marble(loc)
            possible_moves = temp_board.move_requirements(my_marble)
            if len(possible_moves) == 0:
                break
            print(possible_moves)
            temp_target = input("please write target location from list. write like 1,2")
            try:
                temp_target = marble.str_to_cord(temp_target)
            except ValueError:
                print("not feet to Coordinates = Tuple[int, int]")
            while temp_target not in possible_moves:
                temp_target = input("please write legal target location from list. write like 1,2/n "
                                    "If you want stop use this marble or you finish write x")
                if temp_target == "x":
                    finish = True
                    break
                temp_target = marble.str_to_cord(temp_target)
            if temp_target != "x":
                target = (temp_target[0], temp_target[1])
                if self.move_marble(temp_board, loc, target) is False:
                    print("problem")
                if 0 <= abs(target[0] - loc[0]) <= 1 and 0 <= abs(target[1] - loc[1]) <= 2:
                    finish = True
                else:
                    loc = (temp_target[0], temp_target[1])
                print(temp_board)
        return target

    def move_marble(self, board: Board, loc: Coordinates, target: Coordinates) \
            -> bool:
        """A function receives a board, the current location of a marble and
        a target - a location to which the marble should be moved
        Moves the marble to the target and returns true if the step was taken
        otherwise returns false"""
        color = board.get_loc_value(loc)
        player_name = self.my_players[color].get_name()
        p = [color, player_name]
        move = [loc, target]
        self.__log_move(p, move)
        return board.move_marble(loc, target)

    def get_board(self) -> Board:
        """A function that returns the board in the current state of the game"""
        return self.__my_board

    def next_turn(self, ind_order_players: int) -> str:
        """A function moves a turn in the game
        Gets the position of the player in the current turn in the turn list,
        updates the player and returns his color"""
        ind_order_players = (ind_order_players + 1) % len(self.my_players)
        color = self.__turns_order[ind_order_players]
        temp_player = self.my_players[color]
        temp_player_name = temp_player.get_name()
        return color

        # if temp_player_name == "computer":
        #     move = temp_player.computer_turn(color, self.__my_board)
        #     p = [color, "computer"]
        #     self.__log_move(p, move)
        #     return self.next_turn(ind_order_players), move
        # else:
        #     return color, None

    def get_computer_move(self, color: str, source: Coordinates) -> tuple:
        """A function that accepts color and position
        If the received color is a computer player's color,
        it performs a computer player's turn and returns true and the move
        otherwise returns false and empty tuple """
        temp_player = self.my_players[color]
        temp_player_name = temp_player.get_name()
        if temp_player_name == "computer":
            flage, move = temp_player.computer_turn(color, self.__my_board,
                                                    source)
            p = [color, "computer"]
            self.__log_move(p, move)
            return flage, move
        if temp_player_name == "computer_1":
            flage, move = temp_player.player_turn(color, self.__my_board)
            p = [color, "computer"]
            self.__log_move(p, move)
            return flage, move
        if temp_player_name != "computer" and temp_player_name != "computer_1":
            return False, [None, None]

    def finish_turn(self, loc, target) -> bool:
        """The function checks if the player's turn has ended,
        if so returns true otherwise false"""
        finish = False
        if (0 <= abs(target[0] - loc[0]) <= 1 and 0 <= abs(target[1] - loc[1])
                <= 2):
            finish = True
        return finish

    def win(self, colour_turn: str) -> bool:
        """A function that checks if there is a win in the game
        If so returns true otherwise false"""
        if self.__my_board.win_by_col(colour_turn):
            self.__win = colour_turn
            return True
        else:
            return False

    def __round(self, ind_col: int) -> bool:
        """A function that simulates a game round if there is a win during the
        round returns true otherwise false"""
        if ind_col >= len(self.__turns_order):
            raise ValueError("ind_col out of turns_order range")
        for ind in range(ind_col, len(self.__turns_order)):
            self.__move_numbers += 1
            colour_turn = self.__turns_order[ind]
            temp_player = self.my_players[colour_turn]
            temp_player_name = temp_player.get_name()
            if temp_player_name == "computer":
                # If the computer wants to end the game
                if self.__just_comp_players():
                    if random.random() > 0.5:
                        return None
                move = self.get_computer_move(colour_turn, None)
                p = [colour_turn, "computer"]
                self.__log_move(p, move)
            if temp_player_name == "computer_1":
                # If the computer wants to end the game
                if self.__just_comp_players():
                    if random.random() > 0.5:
                        return None
                move = temp_player.player_turn(colour_turn, self.__my_board)
                p = [colour_turn, "computer"]
                self.__log_move(p, move)

            else:
                print(temp_player_name, colour_turn, " YOUR TURN!")
                stop = input("do you want stop the game?. please write Y or N")
                if stop == "Y":
                    return None
                move = temp_player.player_turn(colour_turn, self.__my_board)
                p = [colour_turn, temp_player_name]
                self.__log_move(p, move)  # Saving the move of the human player
                # in the move file
            self.save_game_board_to_log()
            if self.__my_board.win_by_col(colour_turn):
                self.__win = colour_turn
                print(temp_player_name, " WIN!!")
                return True
        print(self.__my_board)
        return False

    def end_game(self) -> None:
        """The function updates data to the players when the game is over"""
        for ind in range(len(self.__turns_order)):
            temp_colour = self.__turns_order[ind]
            tmp_player_name = self.my_players[temp_colour]
            if tmp_player_name != "computer":
                player = self.my_players[temp_colour]
                if self.__win == temp_colour:
                    player.end_game(1)
                else:
                    player.end_game(0)

    def get_order(self) -> list[str]:
        """The function returns the list with the order of the turns in the game"""
        return self.__turns_order

    def __just_comp_players(self):
        """chek if all players are computers"""
        for ind in self.my_players.keys():
            if self.my_players[ind].get_name() != "computer":
                return False
        return True

    def play(self, players) -> None:
        """A function that starts a game"""
        board = Board()
        num = input("please write num of players")

        if num.rstrip("0987654321") != "":
            raise ValueError("Not fit to int type")

        num = int(num)

        self.preparing_game(int(num), players)
        end = False
        while end is False:
            end = self.__round(0)
            if end is None:
                break
        if self.__win is not None:
            self.end_game()
        else:
            for ind in self.my_players.keys():
                self.my_players[ind].set_colour("")

    def __bring_col_to_players(self) -> bool:
        """A function puts each player his color in the game"""
        for ind in self.my_players.keys():
            if self.my_players[ind].get_colour() != "":
                raise (ValueError
                       ("The player ", {self.my_players[ind].gat_namr()},
                        " in another game"))
            self.my_players[ind].set_colour(ind)
        return True

    def continue_game(self):
        """A function that continues an existing game"""
        ind_first = 0
        if self.__win is not None:
            raise ValueError("GAME OVER")
        name_file = "game_" + str(self.__my_num) + "_log.txt"
        with open(name_file, "r") as file:
            lines = file.readlines()
            last_line = lines[-1]
            words = last_line.split()
            try:
                if len(words) > 2:
                    ind_first = self.__turns_order.index(words[5])
            except ValueError:
                print(f"The value {words[5]} is not in the list")
            if ind_first == len(self.__turns_order) - 1:
                ind_first = 0
            else:
                ind_first += 1
            end = False
            if self.__bring_col_to_players():
                while end is False:
                    end = self.__round(ind_first)
                    if end is None:
                        break
                if self.__win is not None:
                    self.end_game()
