""" agent.py

Contains the Agent class

"""
from abc import ABC, abstractmethod
import random
from node import Node

class Agent(ABC):
    """ Class to represent the agents (e.g. Pacmen and Ghosts) within the world """    
    
    def __init__(self, world, pose, direction):
        self.world = world
        self.pose = pose
        
        self.direction = direction
        
        self.visible = True # Pacmen become invisble when they die. Ghost become invisible after eating a Pacman. 
        self.amount_eaten = 0 # Number of pellets or number of pacmen that have been eaten by this agent.

        self.path = []
      
    @abstractmethod
    def find_next_heading(self):
        """ Sets self.direction to the direction the agent should move in"""
        pass

    @abstractmethod
    def eat(self):
        """ All agents need to eat but they eat different items """
        pass

    
    def select_random_heading(self):    
        """ returns a random traversable direction """    
        return random.choice(self.world.get_actions(self.pose))
    
    def move_forward(self):
        """ moves the agent forwards by one grid square 
            If the grid location contains a wall, the agent stays still.
        """   
        self.pose = self.world.get_successor_state(self.pose, self.direction, not self.visible)     
    #--------
    # Seach algorithm
    def depth_first(self, goals):
        """Finds a path towards the nearest pellet using depth first search"""

        node = Node(self.pose, None, None)

        # goal test:
        if node.pose in goals:
            print("Initial state and goal are the same")
            return []
        
        frontiers = [node] 
        explored = []

        while frontiers:
            node = frontiers.pop(0)
            
            explored.append(node)
            
            # for each action the pacman can take
            for action in self.world.get_actions(node.pose):
                child = self.create_child_node(node, action) 
                if child not in explored and child not in frontiers:   
                    if child.pose in goals:
                        print("Found goal")
                        return self.recover_plan(child)
                    frontiers.insert(0, child)  # add to front                        
        
        print("Failed to find a path")
        return []
        
    def breadth_first(self, goals):
        """Finds a path towards the nearest pellet using breadth first search"""
        node = Node(self.pose, None, None)
        
        # goal test:
        if node.pose in goals:
            print("Initial state and goal are the same")
            return []
        
        frontiers = [node] 
        explored = []        
        
        while frontiers:
            node = frontiers.pop(0)
            
            explored.append(node)
            
            for action in self.world.get_actions(node.pose):
                child = self.create_child_node(node, action)
                if child not in explored and child not in frontiers:
                    if child.pose in goals:
                        print("Found goal")
                        return self.recover_plan(child)
                    frontiers.append(child) # add to the end
                            
        
        print("Failed to find a path")
        return []

    def uniform_search(self, goals):
        node = Node(self.pose, None, None)
        
        frontiers = [node] 
        explored = []        
        
        while frontiers:
            node = min(frontiers, key=lambda x: x.g) # find the lowest costing item
            frontiers.remove(node) # remove the item from frontiers
            
            if node.pose in goals:
                print("Found goal at cost ", node.g)
                return self.recover_plan(node)
                
            explored.append(node)
            
            for action in self.world.get_actions(node.pose):
                child = self.create_child_node(node, action)
                if child not in explored and child not in frontiers:
                    frontiers.append(child)                    
                elif child in frontiers and child.g < frontiers[frontiers.index(child)].g:
                    frontiers[frontiers.index(child)] = child # replacement                                                
        
        print("Failed to find a path")
        return []

    def greedy_search(self, goal):
        node = Node(self.pose, None, None)

        frontiers = [node] 
        explored = []        
        
        while frontiers:
            node = min(frontiers, key=lambda x: x.h) # find the lowest costing item
            frontiers.remove(node) # remove the item from frontiers
            
            if node.pose == goal:
                print("Found goal at cost ", node.h)
                return self.recover_plan(node)
                
            explored.append(node)
            
            for action in self.world.get_actions(node.pose):
                child = self.create_greedy_child_node(node, action, goal)
                if child not in explored and child not in frontiers:
                    frontiers.append(child)                    
                elif child in frontiers and child.h < frontiers[frontiers.index(child)].h:
                    frontiers[frontiers.index(child)] = child # replacement                                                
        
        print("Failed to find a path")
        return []
    
    def a_star_search(self, goal):
        node = Node(self.pose, None, None)

        frontiers = [node] 
        explored = []        
        
        while frontiers:
            node = min(frontiers, key=lambda x: x.f) # find the lowest costing item
            frontiers.remove(node) # remove the item from frontiers
            
            if node.pose == goal:
                print("Found goal at cost ", node.f)
                return self.recover_plan(node)
                
            explored.append(node)
            
            for action in self.world.get_actions(node.pose):
                child = self.create_a_star_child_mode(node, action, goal)
                if child not in explored and child not in frontiers:
                    frontiers.append(child)                    
                elif child in frontiers and child.f < frontiers[frontiers.index(child)].f:
                    frontiers[frontiers.index(child)] = child # replacement                                                
        
        print("Failed to find a path")
        return []
    #--------
     
    #--------
    # Node Creation
    def create_child_node(self, parent, action):
        successor_state = self.world.get_successor_state(parent.pose, action, not self.is_visible)
        return Node(successor_state, parent, action)

    def create_greedy_child_node(self, parent, action, goal):
        child = self.create_child_node(parent, action)
        child.h = child.pose.distance_to(goal)
        return child

    def create_a_star_child_mode(self, parent, action, goal):
        child = self.create_child_node(parent, action)
        child.h = child.pose.distance_to(goal)
        child.f = child.h + child.g
        return child
    #--------
    
    #--------
    # Plan
    def recover_plan(self, child):
        plan = []
        self.recover_plan_recursive(child, plan)
        return plan

    def recover_plan_recursive(self, node, plan):
        if node.parent:            
            self.recover_plan_recursive(node.parent, plan)
            plan.append(node.action)
    #--------
    
    #--------
    # Getters and setters
    
    def get_pose(self):
        return self.pose
        
    def get_direction(self):
        return self.direction
    
    def is_visible(self):
        return self.visible
    #-------


    # End of Agent class
#=============================
