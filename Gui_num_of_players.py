import tkinter as tk
from GUI_game import Gui_game
from board import Board
from game import Game
from controller import Control_game


class num_of_players:
    def __init__(self, root):
        self.root = root
        self.__my_bottoms = []
        self.__bottoms()
        self.name_entry = None
        self.__board = Board()
        self.__num_of_players = 0
        self.entry_window = None
        self.players: list[str] = None

    def __bottoms(self):
        button_style = {"font": ("Helvetica", 20, 'bold'), "bg": "light blue",
                        "fg": "white", "anchor": 'c',
                        "width": 10, "height": 1}
        bottom1 = tk.Button(self.root, text="2 Players", **button_style,
                            command=self.two_players)
        bottom2 = tk.Button(self.root, text="3 Players", **button_style,
                            command=self.three_players)
        bottom3 = tk.Button(self.root, text="4 Players", **button_style,
                            command=self.four_players)
        bottom4 = tk.Button(self.root, text="6 Players", **button_style,
                            command=self.six_players)
        bottom1.pack(pady=10)  # Add padding between buttons
        bottom2.pack(pady=10)
        bottom3.pack(pady=10)
        bottom4.pack(pady=10)
        self.__my_bottoms = [bottom1, bottom2, bottom3, bottom4]

    def clear(self) -> None:
        """function close this window"""
        for ind in range(len(self.__my_bottoms)):
            self.__my_bottoms[ind].destroy()

    def entry_players(self)-> None:
        """A function that opens a window for typing the names of the players
        in the game """
        self.entry_window = tk.Tk()
        name_label = tk.Label(self.entry_window, text="Enter Players Name:")
        name_label.pack()
        self.name_entry = tk.Entry(self.entry_window)
        self.name_entry.pack()
        # creating a button to send the names
        submit_button = tk.Button(self.entry_window, text="Submit",
                                  command=self.submit_names)
        submit_button.pack()
        # activating the read loop for the window
        self.entry_window.mainloop()

    def submit_names(self)-> None:
        """A function that opens a window for naming players in the game and
        inserts the names typed as players into the game"""
        names_str = self.name_entry.get()
        names_lst = names_str.split()
        self.entry_window.destroy()
        self.players = names_lst

    def two_players(self)-> None:
        """The function starts the preparations for the game and the game with
        the number of players according to what is pressed on its corresponding
        button"""
        self.root.destroy()
        self.entry_players()
        self.__board.feet_board_for_players_num(2)
        self.__num_of_players = 2
        self.start_game(2)

    def three_players(self)-> None:
        """The function starts the preparations for the game and the game with
        the number of players according to what is pressed on its corresponding
        button"""
        self.root.destroy()
        self.entry_players()
        self.__board.feet_board_for_players_num(3)
        self.__num_of_players = 3
        self.start_game(3)

    def four_players(self)-> None:
        """The function starts the preparations for the game and the game with
        the number of players according to what is pressed on its corresponding
        button"""
        self.root.destroy()
        self.entry_players()
        self.__board.feet_board_for_players_num(4)
        self.__num_of_players = 4
        self.start_game(4)

    def six_players(self)-> None:
        """The function starts the preparations for the game and the game with
        the number of players according to what is pressed on its corresponding
        button"""
        self.root.destroy()
        self.entry_players()
        self.__board.feet_board_for_players_num(6)
        self.__num_of_players = 6
        self.start_game(6)

    def get_num_players(self) -> int:
        """The function returns the number of players in the game"""
        return self.__num_of_players

    def get_players(self) -> list:
        """The function returns the players participating in the game"""
        return self.players

    def start_game(self, num: int)-> None:
        """The function starts a game"""
        board_lst = self.__board.get_my_board()
        control_game = Control_game(board_lst, self.players, num)
        control_game.play()


