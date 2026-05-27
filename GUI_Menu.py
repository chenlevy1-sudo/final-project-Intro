import os
import tkinter as tk
from Gui_num_of_players import num_of_players
from controller import Control_game

button_style = {"font": ("Helvetica", 20, 'bold'), "bg": "light blue",
                "fg": "white", "anchor": 'c',
                "width": 10, "height": 1}


class Menu:
    def __init__(self):
        self.__master = tk.Tk()
        self.__my_labels = []
        self.__labels()
        self.__bottoms()
        self.__buttons = []
        self.__button1 = None
        self.__button2 = None
        self.__button4 = None
        self.games = 0
        self.__master.mainloop()
        self._players = {}

    def __labels(self):
        """labels in menu"""
        label_style = {"font": ("Helvetica Neue", 40, 'bold'), "bg":
            "white", "fg": "blue", "anchor": 'c', "width": 15,
                       "height": 4}
        label1 = tk.Label(self.__master, text="Welcome!", **label_style)
        label1.pack(pady=20)  # Add padding between elements
        self.__my_labels = [label1]

    def __bottoms(self):
        """Button in menu"""
        self.__button1 = tk.Button(self.__master, text="New Game", **button_style,
                                   command=self.start)
        self.__button2 = tk.Button(self.__master, text="Continue", **button_style,
                                   command=self.continue_game)
        self.__button4 = tk.Button(self.__master, text="Exit", **button_style,
                                   command=self.exit)
        self.__button1.pack(pady=10)  # Add padding between buttons
        self.__button2.pack(pady=10)
        self.__button4.pack(pady=10)


    def clear(self) -> None:
        """clear the window"""
        for ind in range(len(self.__buttons)):
            self.__buttons[ind].destroy()
        for ind in range(len(self.__my_labels)):
            self.__my_labels[ind].destroy()

    def set_button_command(self, button, cmd) -> None:
        """A function that changes the response to pressing a button"""
        try:
            button.cofigure(command=cmd)
        except:
            Exception("TypeError")

    def start(self) -> None:
        """A function that starts a game and takes the user to a menu where he
        will select the number of players in the game"""
        # swich to new menu
        if self.games == 0:
            self.set_button_command(self.__button2, self.continue_game)
        self.games += 1
        self.__master.destroy()
        root = tk.Tk()
        my_game = num_of_players(root)
        root.mainloop()

    def continue_game(self) -> None:
        """פונקציה שיוצרת חלון עם כפתורים שמאפשרים להמשיך את המשחק"""
        items_in_current_directory = os.listdir()
        item = "game_0_data"
        flage = True
        if item in items_in_current_directory:
            self.__master.destroy()
            master = tk.Tk()
            ind = 0
            while flage:
                name = "Game " + str(ind)
                button = tk.Button(master, text=name, **button_style,
                                   command=lambda num=ind:
                                   self.continue_num_game(num))
                button.pack(pady=10)
                ind += 1
                file = "game_" + str(ind) + "_data"
                if file not in items_in_current_directory:
                    flage = False
            master.mainloop()

    def continue_num_game(self, num: int):
        """A function that performs a game continuation of a previous game that
         was played by the player choise"""
        current_path = os.getcwd()
        folder_name = "game_" + str(num) + "_data"
        file_name = "game_" + str(num) + "_board.log"
        d = "game_" + str(num) + "_data/game_" + str(num) + "_board.log"
        p = os.path.join(d, "game_" + str(num) + "_board.log")
        folder_path = os.path.join(current_path, folder_name)
        file_path = os.path.join(folder_path, file_name)
        loaded_board = []
        try:
            with open(file_path, "r") as f:
                lines = f.readlines()
                lines = [line.strip("\n") for line in lines]
                for l in lines:
                    t = [x for x in l]
                    loaded_board.append(t)
        except:Exception("No such file or directory")
        num_of_players = 0
        players_names = []
        file_name = "game_" + str(num) + "_log.txt"
        folder_path = os.path.join(current_path, folder_name)
        file_path_txt = os.path.join(folder_path, file_name)
        try:
            with open(file_path_txt, "r") as f:
                lines = f.readlines()
                lines = [line.strip("\n") for line in lines]
                for l in lines:
                    if "Number of Players" in l:
                        parts = l.split(" ")
                        num_of_players = int(parts[-1])
                    if "Colour:" in l:
                        parts = l.split(" ")
                        players_names.append(parts[-1])
                        pass
                    if "Game Start" in l:
                        break
        except:Exception("No such file or directory")
        try:
            control_game = Control_game(loaded_board, players_names, num_of_players)
            control_game.play()
        except:Exception("ValueError")


    def exit(self) -> None:
        """close the window"""
        self.__master.destroy()