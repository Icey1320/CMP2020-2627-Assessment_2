""" pacman.py

Contains the Pacman class
"""

from config import Mode, MAX_LIVES, GHOST_FEAR_FACTOR, NOTICE_RANGE
from agent import Agent
from node import Node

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
                elif self.mode == Mode.PERCEPTIVE:
                    goals = self.world.get_pellets()
                    self.path = self.perceptive_search(goals)

            if len(self.path) != 0:
                if self.mode == Mode.PERCEPTIVE:
                    # checking for nearby ghost
                    found_ghost = self.depth_limited_ghost_search()
                    if found_ghost:
                        # find another path if find any ghost
                        goals = self.world.get_pellets()
                        self.path = self.perceptive_search(goals, found_ghost)
                
                self.direction = self.path.pop(0)

    def find_closest_pellet(self, start_pose=None):
        if not start_pose:
            start_pose = self.pose 

        pellets = self.world.get_pellets()
        closest_pellet = pellets[0]
        
        for pellet in pellets:
            dis_1 = start_pose.distance_to(pellet)
            dis_2 = start_pose.distance_to(closest_pellet)
            if(dis_1 < dis_2):
                closest_pellet = pellet

        return closest_pellet

    def perceptive_search(self, goals, avoid_path=[]):
        node = Node(self.pose, None, None)

        frontiers = [node] 
        explored = []        

        if avoid_path:
            point = node.pose
            for i in range(len(avoid_path)):
                avoid_path[i] = self.world.get_successor_state(point, avoid_path[i])
        
        while frontiers:
            node = min(frontiers, key=lambda x: x.p) # find the lowest costing item
            frontiers.remove(node) # remove the item from frontiers
            
            if node.pose in goals:
                print("Found goal at cost ", node.p)
                return self.recover_plan(node)
                
            explored.append(node)
            
            for action in self.world.get_actions(node.pose):
                child = self.create_perceptive_child_mode(node, action, goals, avoid_path)
                if child not in explored and child not in frontiers:
                    frontiers.append(child)                    
                elif child in frontiers and child.p < frontiers[frontiers.index(child)].p:
                    frontiers[frontiers.index(child)] = child # replacement                                                
        
        print("Failed to find a path")
        return []

    def depth_limited_ghost_search(self, limit=NOTICE_RANGE):
        node = Node(self.pose, None, None)        
        
        frontiers = [node] 
        explored = []
           
        while frontiers:
            node = frontiers.pop(0)
            
            explored.append(node)
            
            ghosts = self.world.get_ghosts()
            for ghost in ghosts:
                if node.pose == ghost.pose:
                    return self.recover_plan(node)
                
            if node.depth <= limit:
                for action in self.world.get_actions(node.pose):
                    child = self.create_child_node(node, action)
                    if child not in explored and child not in frontiers:
                        frontiers.insert(0, child) 
                                    
        print("Failed to find a path")
        return []
    
    def create_perceptive_child_mode(self, parent, action, goals, avoid_path=[]):
        child = self.create_child_node(parent, action)
        closest_pellet = self.find_closest_pellet(child.pose)
        child.h = child.pose.distance_to(closest_pellet)
        child.p = child.h + child.g
        if child.pose in avoid_path:
            print("Yes I got scared")
            child.p += GHOST_FEAR_FACTOR
        ghosts = self.world.get_ghosts()
        for ghost in ghosts:
            if child.pose == ghost.pose:
                child.p += GHOST_FEAR_FACTOR
        
        return child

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
