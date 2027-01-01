""" game_main.py
#
# Contains the Game class and the code to start-up the applications
Written by: Agrim Verma
# 
"""

class Node():
    def __init__(self, pose, parent, action):
        # the state
        self.pose = pose
        # the parent node
        self.parent = parent
        # what actions we took to get from parent.location to this.location
        self.action = action         
        
        self.depth = 0
        if parent:
            self.depth = self.parent.depth + 1     
            
        self.g = 0
        if parent:
            self.g = self.parent.g + 1 # all actions cost 1 so we just add 1 (... could re-use depth in this case)  
        
        self.h = 0
        self.f = 0
        self.p = 0

    def __repr__(self):
        return f"<Node location:{self.pose} action:{self.action}>"

    def __str__(self):
        return f"[location:{self.pose} action:{self.action}]"
    
    def __eq__(self, other):
        """Checks if two Nodes are the same just using the pose attribute. 
            When checking if the position has been visited/explored or added to frontiers, we can make use of "in".
                Overrides the default implementation
        """
        if isinstance(other, Node):
            return (self.pose == other.pose)
        return False
