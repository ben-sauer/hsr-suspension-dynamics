#
# milestone.py
#

# import vpython functions
from vpython import *

# import solution data from simulation.py
from simulation import x, start, steps, stop

# Initial Parameters
# scene.bind('keydown', keydown_fun)     # Function for key presses
# scene.bind('click', click_fun)         # Function for mouse clicks
scene.background = 0.97*vec(0.15, 0.7, 1)    # Light gray (0.8 out of 1.0)
scene.width = 1280                      # Make the 3D canvas larger
scene.height = 720
scene.autoscale = False


### Background and Environment

b = box(pos=vec(5,0,5))

ground = box(size = vec(400, 3, 400),
             pos = vec(0,-3.5,0),
             color = .4*vec(1,1,1)) # Grey


### Railcar

base = box(size = vec(18, 2, 2.1),
            pos = vec(0,1.15,0),
            color = .95*vec(1,0.35,0.2)) # Red

bogie_box = box(size = vec(18.2, 0.5, 2),
            pos = vec(0,0,0),
            color = .25*vec(1,0.75,0.6)) # Brown

railcar_objects = [base, bogie_box]
railcar = compound(railcar_objects, pos = vec(0,0,0))

# Wheels
def make_wheel(starting_position):
    """ Create a wheel object to place under carbody. 
        Pass in starting position based on center of wheel as vec().
    """
    w_base = cylinder(axis = vec(0, 0, 1),
                       pos = starting_position,
                       color = 1*vec(0.8,0.75,0.65), # light-grey
                       radius = 0.6,
                       length = 0.3)

    return w_base

wheel_fr = make_wheel(vec(7,-1.15,0.6))
wheel_fl = make_wheel(vec(7,-1.15,-0.8))
wheel_br = make_wheel(vec(-7,-1.15,0.6))
wheel_bl = make_wheel(vec(-7,-1.15,-0.8))

# roof = cylinder(axis = vec(3, 0, 0),
#                 pos = vec(-9,2.15,0),
#                 color = .95*vec(1,0.35,0.2),
#                 radius = 1.05,
#                 length = 18)


# Constants
RATE = 30
dt = 1.0/(1.0*RATE)
soln_dt = (stop-start)/steps
t = 0
# railcar.axis = 1*vec(1,0,0.2)

### Loop
while True:
    rate(RATE)

    # Get time index from solution
    i = round(t / soln_dt)
    print('x = ' + str(x[i, 0]))
    print('i = ' + str(i))
    # Carbody Bounce
    railcar.pos = 100*vec(0,x[i,0],0)


    if i == (998):
        t = 0
    # Increment Time
    t += dt