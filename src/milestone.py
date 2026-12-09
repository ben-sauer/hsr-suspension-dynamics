#
# hw11starter.py
#

# import vpython functions
from vpython import *

# Initial Parameters
# scene.bind('keydown', keydown_fun)     # Function for key presses
# scene.bind('click', click_fun)         # Function for mouse clicks
scene.background = 0.8*vec(1, 1, 1)    # Light gray (0.8 out of 1.0)
scene.width = 640                      # Make the 3D canvas larger
scene.height = 480

# A really simple vpython program, with two objects:

b = box(pos=vec(5,0,0))    # object number 1 is b, of class box


while True:   # now, the "time loop" which "makes the universe run" ... 
    rate(30)  # the universe, like TV, is running at 30 updates per second ...


# Try changing the color:  color = vec(1.0, 0.0, 1.0)
#   Try a couple of other values:
#   the components are    red, green, blue ~ each from 0.0 to 1.0

# Then, add a second parameter:   size = vec(2.0, 1.0, 0.1)
#       The order of those three numbers: Length, Height, Width

# Then, a third parameter:  axis = vec(2, 5, 1)
#       The order of those three numbers: x, y, z