""" pacman.py

Contains the Pacman class
"""

from config import Mode, MAX_LIVES
from agent import Agent
from pose import Direction


class Pacman(Agent):
    """ Class to represent the Pacman agent """
    
    def __init__(self, world, pose, direction, mode):
        super().__init__(world, pose, direction)
        
        self.mode = mode
        
        self.lives = MAX_LIVES 

        self.path = []
        
    def find_next_heading(self):   
        """ Sets the direction the pacman should head in """
        if self.mode == Mode.RANDOM:   
            self.direction = self.select_random_heading()
        elif self.mode == Mode.DEPTH_FIRST:
            # check if path to the pellets has been found 
            # and if pellet is still at the location
            if ((len(self.path) == 0) or 
                (self.path[0] not in self.world.get_pellets())):
                self.depth_first()

            self.find_heading_from_path()
        elif self.mode == Mode.BREADTH_FIRST:
            # check if path to the pellets has been found 
            # and if pellet is still at the location
            if ((len(self.path) == 0) or 
                (self.path[0] not in self.world.get_pellets())):
                    self.breadth_first()

            self.find_heading_from_path()

        #elif self.mode == ...
        
        #----
        # YOUR CODE
        # Hint: 
        #    (1) if there is no plan, create a plan.
        #    (2) self.direction = the next step in the plan 
        #----    
      
    def depth_first(self):
        """Finds a path towards the nearest pellet using depth first search"""
        # Initialize Stack, Path list and Visited_Location array
        Stack = []
        Path = []
        Visited_Location = []

        # adding current location to stack
        Stack.append(self.pose)

        is_destination_reached = False
        
        while not is_destination_reached: 
            current_location = Stack.pop()
            Path.append(current_location)

            neighbour_cell = None
            count_added_cell = 0

            for dir in Direction:
                neighbour_cell = current_location.get_neighbour(dir)
                
                if (self.world.is_traversable(neighbour_cell) and 
                    (neighbour_cell not in Visited_Location)):
                    Stack.append(neighbour_cell)
                    count_added_cell+=1
                    
                    # checking for pellet
                    if neighbour_cell in self.world.get_pellets(): 
                        # setting the path to pellet
                        Path.append(neighbour_cell)
                        Path = list(reversed(Path))
                        self.path = Path

                        # ending the search
                        is_destination_reached = True
                        break

            # marking the current location as visited
            Visited_Location.append(current_location)

            # check if no new neighbour were added from current location
            # this tells us if it's a dead-end
            if count_added_cell == 0:
                
                # removing all cell from path that are dead-end
                keep_removing = True
                while keep_removing:
                    for cell in reversed(Path):
                        # check if any neighbour is visitable
                        count_added_cell = 0
                        for dir in Direction:
                            neighbour_cell = cell.get_neighbour(dir)
                            if (self.world.is_traversable(neighbour_cell) and 
                                (neighbour_cell not in Visited_Location)):
                                count_added_cell += 1
                        
                        # remove if cell is a dead-end, or stop if its not.
                        if count_added_cell == 0:
                            Path.pop()
                        else:
                            keep_removing = False

    def breadth_first(self):
        """Finds a path towards the nearest pellet using breadth first search"""
        # Initialize queue and visited array
        Queue = []
        Visited_Location = []

        # Add the current pacman location to the queue
        Queue.append([self.pose])

        is_destination_reached = False
        while not is_destination_reached:

            # dequeue a new path and location
            current_path = Queue.pop(0)
            current_location = current_path[-1]

            neighbour_cell = None
            for dir in Direction:
                neighbour_cell = current_location.get_neighbour(dir)

                if (self.world.is_traversable(neighbour_cell) and 
                    (neighbour_cell not in Visited_Location)):
                    
                    # add a new path leading to this neighbour
                    new_path = current_path.copy()
                    new_path.append(neighbour_cell)
                    Queue.append(new_path)
                    
                    if neighbour_cell in self.world.get_pellets():
                        # setting the path to pellet
                        self.path = list(reversed(new_path))

                        # ending the search
                        is_destination_reached = True
                        break

            Visited_Location.append(current_location)

    def find_heading_from_path(self):
        """Changing the direction according to the next cell in the path"""
        next_loc = self.path.pop()

        if(self.pose == next_loc):
            next_loc = self.path.pop()
                    
        x_diff =  next_loc.x - self.pose.x
        y_diff =  next_loc.y - self.pose.y
        
        if(x_diff == 1):
            self.direction = Direction.RIGHT
        elif(x_diff == -1):
            self.direction = Direction.LEFT
        else:
            if(y_diff == 1):
                self.direction = Direction.DOWN
            elif(y_diff == -1):
                self.direction = Direction.UP
    
    
    def eat(self):
        """ Pacman eats a pellet :) """
        if self.is_alive() and self.world.remove_pellet_at_location(self.pose):
            self.amount_eaten = self.amount_eaten + 1
    
    
    def captured(self):
        """ A ghost ate Pacman :(  """
        self.lives = self.lives - 1
        if self.lives <= 0:
            self.visible = False
    
    
    def is_alive(self):
        """ Returns true if pacman has lives remaining """
        return self.lives > 0
           
    # End of Pacman class
#=========================
