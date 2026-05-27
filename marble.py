from typing import Tuple, List, Dict, Union

Coordinates = Tuple[int, int]
"""
Chen.Levy_1234
206619025
chen levy
"""

def str_to_cord(loc: str) -> Coordinates:
    """A function that receives a string that represents a coordinate
       Returns the displayed coordinate"""
    my_loc = loc.split(",")
    if len(my_loc) < 2:
        raise ValueError("not feet to type Coordinates = Tuple[int, int]")
    row = int(my_loc[0])
    col = int(my_loc[1])
    return row, col

class Marble:
    """
    A variable represents the object being moved- marble
    """

    def __init__(self, location: Coordinates) -> None:
        """Constructor - receives the location of the expatriate (on the board)
        - coordinates
        and returns a marble"""
        self.__location = location

    def move(self, new_coord: Coordinates) -> bool:
        """Gets a new location and moves the sphere accordingly
         If the move was successful returns true, otherwise false"""
        if type(new_coord) is Coordinates:
            self.__location = new_coord
            return True
        else:
            return False

    def coord_around_me(self) -> dict():
        """
        An operation that returns all the locations around the sphere
        In a dictionary arranged according to the direction in which
        the cell is in relation to the sphere
        """
        row = self.__location[0]
        colum = self.__location[1]
        my_dict = dict()
        my_dict["NW"] = (row - 1, colum - 1) #North West
        my_dict["NE"] = (row - 1, colum + 1) #North East
        my_dict["E"] = (row, colum - 2) #east
        my_dict["W"] = (row, colum + 2) #west
        my_dict["SW"] = (row + 1, colum - 1) #South-West
        my_dict["SE"] = (row + 1, colum + 1) #Southeast
        return my_dict

    def get_location(self) -> Coordinates:
        return self.__location


    def __str__(self):
        return self.__location
