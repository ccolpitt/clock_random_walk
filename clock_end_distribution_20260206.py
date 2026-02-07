"""
Consider a circle with N states.  We start in state 1, and the
numbers increment clockwise.  We can go left / right with 
probability prob_right.  This python
"""

import numpy as np


# Define parameters
prob_right = 0.5
num_positions = 12
curr_position = num_positions
min_pos = curr_position
max_position = curr_position
num_episodes = 500
end_state_distribution = 

for episode in range(1, num_episodes + 1):
    # roll the dice