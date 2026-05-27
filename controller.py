from typing import Tuple
from board import Board
from GUI_game import Gui_game
from game import Game

Coordinates = Tuple[int, int]
from marble import Marble

colours_nicknames = {"B": "blue", "R": "red", "P": "purple", "G": "green",
                     "Y": "yellow", "W": "white"}
button_style = {"font": ("Helvetica", 20, 'bold'), "bg": "light blue",
                "fg": "white", "anchor": 'c',
                "width": 10, "height": 1}


class Control_game():
    """A class that is responsible for the connect
    between a GUI game and the normal game and activates both
    when executing a game according to each step as required"""
    def __init__(self, board_lst, players, num_of_players: int):
        my_board = Board()
        my_board.set_board(board_lst, num_of_players)
        self.__reg_game = Game(my_board)
        self.__gui_game = Gui_game(my_board.get_my_board(), self)
        self.__gui_game.controller = self

        self.__players = players
        self.__num_of_players = num_of_players
        self.__temp_player = None

        self.n_player_moves = 0
        self.select = []
        self.available_moves_option = []

    def show_move_requirements(self, loc: Marble) -> None:
        """
        A function that receives a marble and updates the GUI game with all the
        coordinates of the places to which the marble can move, and the GUI
        changes their color"""
        board = self.__reg_game.get_board()
        cells_to_show = board.move_requirements(loc)
        self.__gui_game.make_cell_light(cells_to_show)

    def move_marble(self, board: Board, my_loc: Coordinates, target:
    Coordinates, colour: str) -> None:
        """
        A function that receives the current position of the marble,
        the target to which you want to move the marble, 
        the color of the current player and the current board and is responsible 
        for moving the marble"""
        self.__gui_game.move_marble(colour, my_loc, target)
        self.__reg_game.move_marble(board, my_loc, target)

    def prepare(self) -> None:
        """
        The function prepares the boards in the
        gentile and normal game for starting a game"""
        num = self.__num_of_players
        players_lst = self.__players
        self.__reg_game.preparing_game(num, players_lst)
        order = self.__reg_game.get_order()
        self.__temp_player = order[0]
        self.__gui_game.set_button_command("finish_button",
                                           self.finish)

    def start_round(self):
        """A function responsible for starting a round in the game"""
        order = self.__reg_game.get_order()
        self.set_command_to_start_turn()

    def start(self, cell: Coordinates) -> None:
        """A function that starts the game"""
        board = self.__reg_game.get_board()
        moves_option = self.__reg_game.show_options(cell, board)
        if len(moves_option) == 0:
            print("marble cant move")
            return
        positions_to_anable = [x for x in moves_option]
        if self.n_player_moves == 0:
            my_cells = self.__reg_game.get_coords_by_color(self.__temp_player)
            positions_to_anable.extend(my_cells)
        self.__gui_game.make_cell_light(moves_option)
        self.__gui_game.disable_buttons_except_positions(positions_to_anable)
        self.select = cell
        self.available_moves_option = moves_option

    def step(self, prev_loc: Coordinates, target: Coordinates,
             computer_move=False) -> None:
        """A function that is responsible for a player's step in the game"""
        if target in self.available_moves_option:
            self.available_moves_option.remove(target)
        self.__gui_game.move_marble(prev_loc, target)
        self.__gui_game.make_cell_clear(self.available_moves_option)
        self.available_moves_option = []
        if not computer_move:
            board = self.__reg_game.get_board()
            self.__reg_game.move_marble(board, prev_loc, target)

    def set_command_to_start_turn(self, cells,
                                  color_turn: str) -> None:
        for ind in range(len(cells)):
            self.__gui_game.set_button_command(cells[ind], None)
            x = 0
        x = 0

    def turn(self, color_turn: str) -> None:
        temp_player = self.__reg_game.my_players[color_turn]
        player_name = temp_player.get_name()
        article = color_turn + " " + player_name + " YOUR TURN"
        self.__gui_game.disable_buttons_except_color(colours_nicknames[color_turn])
        self.__gui_game.set_article(article)
        self.n_player_moves = 0

        if "computer" == player_name:
            move, source = True, None
            while move:
                move, [source, target] = (self.__reg_game.get_computer_move
                                          (color_turn, source))
                if not move:
                    break
                self.step(source, target, computer_move=True)
                if self.__reg_game.finish_turn(source, target) is True:
                    break
                source = target
            self.finish()
        elif "computer_1" == player_name:
            move, [source, target] = (self.__reg_game.get_computer_move
                                      (color_turn, None))
            self.step(source, target, computer_move=True)
            self.finish()

    def finish(self) -> None:
        """
        A function that is responsible for ending a turn in the game
        Checks if a win has occurred, and initializes the GUI game
        buttons accordingly"""
        self.__reg_game.save_game_board_to_log()
        self.__gui_game.make_cell_clear(self.available_moves_option)
        self.available_moves_option = []
        order = self.__reg_game.get_order()
        ind = order.index(self.__temp_player)
        if self.__reg_game.win(self.__temp_player) is True:
            self.win()
        else:
            next = self.__reg_game.next_turn(ind)
            self.__temp_player = next
            self.turn(next)

    def win(self):
        """A function that works when there is a victory in the game"""
        winner_name = self.__reg_game.my_players[self.__temp_player].get_name()
        self.__gui_game.set_article(winner_name + " WIN!!!")
        self.__gui_game.win(winner_name)
        self.__reg_game.end_game()


    def play(self):
        """A function that manipulates the preparations and
         turns in the game"""
        self.prepare()
        self.turn(self.__temp_player)
        self.__gui_game.start()


    def action(self, coordinate):
        """A function that runs an entire game"""
        try:
            if self.select == []:
                self.start(coordinate)
            else:
                if coordinate in self.available_moves_option:
                    self.n_player_moves += 1
                    self.step(self.select, coordinate)
                    if (self.__reg_game.finish_turn(self.select, coordinate)
                            is True):
                        self.finish()
                    else:
                        (self.__gui_game.disable_buttons_except_positions
                         ([coordinate]))
                else:
                    print(f"marble cant move to {coordinate}")
                    self.__gui_game.make_cell_clear(self.available_moves_option)
                    self.turn(self.__temp_player)
                self.select = []
        except RuntimeError as e:
            print("probably stack overflow ")
