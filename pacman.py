""" pacman.py

Contains the Pacman class
"""

from config import Mode, MAX_LIVES
from agent import Agent
from pose import Direction
from node import Node


class Pacman(Agent):
    """ Class to represent the Pacman agent """
    
    def __init__(self, world, pose, direction, mode):
        super().__init__(world, pose, direction)
        
        self.mode = mode
        
        self.lives = MAX_LIVES 

        self.path = []

        self.target_pellet = None

    def find_next_heading(self):   
        """ Sets the direction the pacman should head in """
        if self.mode == Mode.RANDOM:   
            self.direction = self.select_random_heading()
        else:
            if self.mode == Mode.DEPTH_FIRST:
                # check if path to the pellets has been found 
                # and if pellet is still at the location
                if ((len(self.path) == 0) or
                    (self.target_pellet not in self.world.get_pellets())):
                    self.path, self.target_pellet = self.depth_first()

            elif self.mode == Mode.BREADTH_FIRST:
                # check if path to the pellets has been found 
                # and if pellet is still at the location
                if ((len(self.path) == 0) or
                    (self.target_pellet not in self.world.get_pellets())):
                    self.path, self.target_pellet = self.breadth_first()

            elif self.mode == Mode.UNIFORM:
                # check if path to the pellets has been found 
                # and if pellet is still at the location
                if ((len(self.path) == 0) or
                    (self.target_pellet not in self.world.get_pellets())):
                    self.path, self.target_pellet = self.uniform_search()

            if len(self.path) != 0:
                self.direction = self.path.pop(0)

        #elif self.mode == ...
        
        #----
        # YOUR CODE
        # Hint: 
        #    (1) if there is no plan, create a plan.
        #    (2) self.direction = the next step in the plan 
        #----    
      
    def depth_first(self):
        """Finds a path towards the nearest pellet using depth first search"""

        node = Node(self.pose, None, None)

        # goal test:
        if node.pose in self.world.get_pellets():
            print("Initial state and goal are the same")
            return [], None
        
        frontiers = [node] 
        explored = []

        while frontiers:
            node = frontiers.pop(0)
            
            explored.append(node)
            
            # for each action the pacman can take
            for action in self.world.get_actions(node.pose):
                child = self.create_child_node(node, action) 
                if child not in explored and child not in frontiers:   
                    if child.pose in self.world.get_pellets():
                        print("Found goal")
                        return self.recover_plan(child), child.pose
                    frontiers.insert(0, child)  # add to front                        
        
        print("Failed to find a path")
        return [], None
       
        
    def breadth_first(self):
        """Finds a path towards the nearest pellet using breadth first search"""
        node = Node(self.pose, None, None)
        
        # goal test:
        if node.pose in self.world.get_pellets():
            print("Initial state and goal are the same")
            return [], None
        
        frontiers = [node] 
        explored = []        
        
        while frontiers:
            node = frontiers.pop(0)
            
            explored.append(node)
            
            for action in self.world.get_actions(node.pose):
                child = self.create_child_node(node, action)
                if child not in explored and child not in frontiers:
                    if child.pose in self.world.get_pellets():
                        print("Found goal")
                        return self.recover_plan(child), child.pose
                    frontiers.append(child) # add to the end
                            
        
        print("Failed to find a path")
        return [], None


    def uniform_search(self):
        node = Node(self.pose, None, None)
        
        frontiers = [node] 
        explored = []        
        
        while frontiers:
            node = min(frontiers, key=lambda x: x.g) # find the lowest costing item
            frontiers.remove(node) # remove the item from frontiers
            
            if node.pose in self.world.get_pellets():
                print("Found goal at cost ", node.g)
                return self.recover_plan(node), node.pose
                
            explored.append(node)
            
            for action in self.world.get_actions(node.pose):
                child = self.create_child_node(node, action)
                if child not in explored and child not in frontiers:
                    frontiers.append(child)                    
                elif child in frontiers and child.g < frontiers[frontiers.index(child)].g:
                    frontiers[frontiers.index(child)] = child # replacement                                                
        
        print("Failed to find a path")
        return [], None


    def find_heading_from_path(self):
        """Changing the direction according to the next cell in the path"""
        self.direction = self.path.pop(0)


    def create_child_node(self, parent, action):
        successor_state = self.world.get_successor_state(parent.pose, action, not self.is_visible)
        return Node(successor_state, parent, action)


    def recover_plan(self, child):
        plan = []
        self.recover_plan_recursive(child, plan)
        return plan


    def recover_plan_recursive(self, node, plan):
        if node.parent:            
            self.recover_plan_recursive(node.parent, plan)
            plan.append(node.action)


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
