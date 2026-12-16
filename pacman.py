""" pacman.py

Contains the Pacman class
"""

from config import Mode, MAX_LIVES
from agent import Agent

class Pacman(Agent):
    """ Class to represent the Pacman agent """
    
    def __init__(self, world, pose, direction, mode):
        super().__init__(world, pose, direction)
        
        self.mode = mode
        
        self.lives = MAX_LIVES 

        self.target = None

    def find_next_heading(self):   
        """ Sets the direction the pacman should head in """
        if self.mode == Mode.RANDOM:   
            self.direction = self.select_random_heading()
        else:
            # check if path to the pellets has been found 
            # and if pellet is still at the location
            if len(self.path) == 0:
                if self.mode == Mode.DEPTH_FIRST:
                    goals = self.world.get_pellets()
                    self.path = self.depth_first(goals)
                elif self.mode == Mode.BREADTH_FIRST:
                    goals = self.world.get_pellets()
                    self.path = self.breadth_first(goals)
                elif self.mode == Mode.UNIFORM:
                    goals = self.world.get_pellets()
                    self.path = self.uniform_search(goals)
                elif self.mode == Mode.GREEDY:
                    goal = self.find_closest_pellet()
                    self.path = self.greedy_search(goal)
                elif self.mode == Mode.A_STAR:
                    goal = self.find_closest_pellet()
                    self.path = self.a_star_search(goal)

            if len(self.path) != 0:
                self.direction = self.path.pop(0)

    def find_closest_pellet(self):
        pellets = self.world.get_pellets()
        closest_pellet = pellets[0]
        
        for pellet in pellets:
            dis_1 = self.pose.distance_to(pellet)
            dis_2 = self.pose.distance_to(closest_pellet)
            if(dis_1 < dis_2):
                closest_pellet = pellet

        return closest_pellet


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
