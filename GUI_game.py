import tkinter as tk
from board import Board
from game import Game
from marble import Marble
from typing import Tuple, Callable, Dict, List, Any
import tkinter as tk
import time

Coordinates = Tuple[int, int]
colours_nicknames = {"B": "blue", "R": "red", "P": "purple", "G": "green", "Y": "yellow", "W": "white"}
col_for_empty_cell = "#D2B48C"
label_style = {"font": ("Helvetica Neue", 10, 'bold'), "bg": "white",
               "fg": "blue", "anchor": 'c', "width": 100, "height": 4}
button_style = {"font": ("Helvetica Neue", 10, 'bold'), "bg": "white",
               "fg": "blue", "anchor": 'c', "width": 50, "height": 4}



"""A class responsible for creating the game's gui interface
     and running the game through the interface"""
class Gui_game:
    def __init__(self, board: list, controller):
        self.controller = controller
        self.__board = board
        self.root = tk.Tk()
        self.label_article = None
        self.labels_for_game()
        self.marb_buttons = {}
        self.loc_for_button = {}
        self.canvas = tk.Canvas(self.root, width=len(board[0]) * 30, height=len(board) * 30)
        self.canvas.pack()
        self.finish_button = None
        self.menu_button = None
        self.__create_chinese_checkers_board(board)
        self.__color_turn: str

    def labels_for_game(self) -> None:
        self.label_article = tk.Label(self.root, text="Welcome!", **label_style)
        self.label_article.pack(pady=20)  # Add padding between elements

    def get_board(self) -> list:
        return self.__board

    def on_circle_click(self, event):
        """A function that is responsible for the response created by
                pressing a button"""
        x, y = event.x, event.y
        cell_size = 30  # Size of each cell on the board in pixels
        row = y // cell_size
        col = x // cell_size
        if 0 <= row < len(self.__board) and 0 <= col < len(self.__board[0]):
            if self.__board[row][col] == "*":
                color = "#D2B48C"
            else:
                color = colours_nicknames[self.__board[row][col]]
            print(f"Circle clicked with color {color} at coordinates ({row}, {col})")
        for item in self.canvas.find_all():
            tags = self.canvas.gettags(item)

            if ("circle" in tags and self.canvas.coords(item)[0] <= x <=
                    self.canvas.coords(item)[2] and self.canvas.coords(item)[1] <= y
                    <= self.canvas.coords(item)[3]):
                color = tags[1]

                # Add animation (change color temporarily)
                self.canvas.itemconfig(item, fill="black")  # Change color to black
                self.root.update()  # Update the display to show the change
                time.sleep(0.2)  # Wait for a short duration (0.2 seconds in this case)
                self.canvas.itemconfig(item, fill=color)  # Change color back to original color
                self.root.update()

                self.controller.action((row, col))
                return row, col

    def __create_chinese_checkers_board(self, board: list) -> None:
        """A function that creates a game board"""
        for y, row in enumerate(board):
            for x, cell in enumerate(row):
                if cell == " ":
                    continue  # Skip empty sockets
                else:
                    if cell == "*":
                        color = "#D2B48C"
                    else:
                        color = colours_nicknames[cell]
                    circle = self.canvas.create_oval(x * 30, y * 30, (x + 1) * 30, (y + 1) * 30, fill=color,
                                                     outline="black",
                                                     tags=("circle", color))
                    self.canvas.tag_bind(circle, '<Button-1>', self.on_circle_click)

                    self.marb_buttons[(y, x)] = circle
                    self.loc_for_button[circle] = (x, y)

        self.finish_button = tk.Button(self.root, text="I'm finish", **button_style)
        self.finish_button.pack()

    def set_article(self, new_article) -> None:
        """A function that receives text and puts it in the title of board"""
        self.label_article["text"] = new_article

    def get_item_by_coord(self, row: int, col: int) -> Any:
        """A function that receives a position on the game board - row
                and column and return what the position contains"""
        if (row, col) in self.marb_buttons:
            return self.marb_buttons[(row, col)]

    def return_to_menu(self):
        menu_window = tk.Toplevel(self.root)
        menu_window.title("Main Menu")

    def set_button_command(self, button_name: Any, cmd: Any) -> None:
        """A function that receives a button and a function and turns the
                function into the result of pressing a button"""
        if button_name in self.marb_buttons:
            self.marb_buttons[button_name]  # .configure(command=cmd)
        elif button_name == "finish_button":
            self.finish_button.configure(command=cmd)

    def get_button_loc_in_board(self, button: tk.Button) -> Coordinates:
        """A function that receives a button and returns its position
                on the board"""
        return self.loc_for_button[button]

    def change_location_color(self, row, col, new_color):
        """A function that receives position and color and changes
                their color in the panel"""
        x, y = row, col
        if (x, y) in self.marb_buttons:
            item = self.marb_buttons[(x, y)]
            tags = list(self.canvas.gettags(item))
            tags[1] = new_color
            tags = tuple(tags)
            self.canvas.itemconfig(item, fill=new_color, tags=tags)
            self.root.update()
        else:
            print(f"No item found at location ({x * 30}, {y * 30})")
        # item_id = f"button_{row}_{col}"
        # items = self.canvas.find_withtag(item_id)
        # if items:
        #     self.canvas.itemconfig(items[0], fill=new_color)
        # else:
        #     print(f"No item found at location ({row}, {col})")

    def move_marble(self, my_loc: Coordinates, target: Coordinates) -> None:
        """A function that performs a displacement of a marble on the board"""
        item = self.marb_buttons[my_loc]
        original_color = self.canvas.itemcget(item, "fill")
        self.change_location_color(my_loc[0], my_loc[1], col_for_empty_cell)
        self.change_location_color(target[0], target[1], original_color)

    def disable_buttons_except_color(self, color_to_keep: str) -> None:
        """A function that turns off all the buttons on the panel
                except the buttons in the received color"""
        x = 0
        for item in self.canvas.find_all():
            tags = self.canvas.gettags(item)
            if "circle" in tags:
                current_color = tags[1]
                if current_color == color_to_keep:
                    self.canvas.itemconfig(item, state='normal')
                else:
                    self.canvas.itemconfig(item, state='disabled')

    def disable_buttons_except_positions(self, positions_to_keep) -> None:
        """A function that receives a list of locations and disables all
                buttons except the buttons at the received locations"""
        items_to_keep = [self.marb_buttons[loc] for loc in positions_to_keep]
        for item in self.canvas.find_all():
            if item not in items_to_keep:
                self.canvas.itemconfig(item, state='disabled')
            else:
                self.canvas.itemconfig(item, state='normal')
        else:
            print(f"No item found at location")

    def make_cell_light(self, cells) -> None:
        """A function that receives a list of locations and colors
               them light blue"""
        for ind in range(len(cells)):
            temp_loc = cells[ind]
            row = temp_loc[0]
            col = temp_loc[1]

            if (row, col) in self.marb_buttons:  # Check if the location is in the dictionary
                item = self.marb_buttons[(row, col)]
                original_color = self.canvas.itemcget(item, "fill")  # Get the original color of the button
                self.canvas.itemconfig(item, fill="light blue")  # Change the color to the new color
                self.root.update()  # Update the display to show the change
                time.sleep(0.1)  # Wait for a short duration (0.2 seconds in this case)
                # self.canvas.itemconfig(item, fill=original_color)  # Change the color back to the original color
            else:
                print(f"No item found at location ({row}, {col})")

    def make_cell_clear(self, cells) -> None:
        for ind in range(len(cells)):
            temp_loc = cells[ind]
            row = temp_loc[0]
            col = temp_loc[1]

            if (row, col) in self.marb_buttons:  # Check if the location is in the dictionary
                item = self.marb_buttons[(row, col)]
                original_color = self.canvas.itemcget(item, "fill")  # Get the original color of the button
                self.canvas.itemconfig(item, fill=col_for_empty_cell)  # Change the color to the new color
                self.root.update()  # Update the display to show the change
                time.sleep(0.1)  # Wait for a short duration (0.2 seconds in this case)
                # self.canvas.itemconfig(item, fill=original_color)  # Change the color back to the original color
            else:
                print(f"No item found at location ({row}, {col})")

    def start(self) -> None:
        """A function that activates the GAME GUI"""
        self.root.mainloop()

    def win(self, name: str) -> None:
        """A function that changes the board when a win happens"""
        win_article = name + " WIN!!"
        self.set_article(win_article)
        time.sleep(4.0)
        self.root.destroy()


# Example usage:
regular_board = [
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
