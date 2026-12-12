#
# milestone.py
#

# import vpython functions
from vpython import *

# import solution data from simulation.py
# from simulation import x, start, steps, stop

# Initial Parameters
scene.background = 0.97*vec(0.15, 0.7, 1)    # Light gray (0.8 out of 1.0)
scene.width = 1280                      # Make the 3D canvas larger
scene.height = 720
scene.autoscale = False



### Background and Environment

# b = box(pos=vec(5,0,5),
#         size = vec(2,2,2))

ground = box(size = vec(400, 3, 400),
             pos = vec(0,-3.5,0),
             color = .4*vec(1,1,1)) # Grey

def make_ball(starting_position):
    ball = sphere(radius = 1,
                color = vec(0.3, 0.5, 0.8))
    ball.pos = starting_position
    ball.mass = player.radius**2
    ball.vel = vec(0,0,0)

    return ball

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


# Create a ball that we will be able to control
#
player = sphere(radius = 1.5,  # Ball is an object of class sphere
              color = vec(0.8, 0.5, 0.0))
player.mass = player.radius**2
player.pos = vec(4,5,4)
player.vel = vec(0,0,0)                 # This is its initial velocity
print(str(player.pos))


# Create interactable balls
ball1 = make_ball(vec(7,6,7))
print(str(ball1.pos))

# +++ Start of EVENT-HANDLING section--separate functions for
#                                keypresses and mouse clicks...

def keydown_fun(event):
    """This function is called each time a key is pressed."""
    # player.color = randcolor()  # This turns out to be very distracting!
    key = event.key
    # ri = randint(0, 10)
    print("key:", key)      # Prints the key pressed--caps only...

    amount = 0.42               # "Strength" of the keypress's velocity changes
    if key == 'up' or key in 'wWiI':
        player.vel = player.vel + vec(amount, 0, 0)
    elif key == 'left' or key in 'aAjJ':
        player.vel = player.vel + vec(0, 0, -amount)
    elif key == 'down' or key in 'sSkK':
        player.vel = player.vel + vec(-amount, 0, 0)
    elif key == 'right' or key in "dDlL":
        player.vel = player.vel + vec(0, 0, amount)
    elif key in ' rR':
        player.vel = vec(0, 0, 0) # Reset! via R or the spacebar, " "
        player.pos = vec(0, 0, 0)

def click_fun(event):
    """This function is called each time the mouse is clicked."""
    print("event is", event.event, event.which)

scene.bind('keydown', keydown_fun)     # Function for key presses
scene.bind('click', click_fun)         # Function for mouse clicks

# +++ End of EVENT-HANDLING section

ground_y = -0.5

# Collisions and extra functions
def floor_collide(ball):
    """Floor collisions!
       Ball must have a .vel field and a .pos field.
    """
    onGround = False
    if ball.pos.y < ground_y:           # Hit--check for z
        ball.pos.y = ground_y           # Bring back into bounds
        if abs(ball.vel.y) > 0.1:
            ball.vel.y *= -0.6                 # Reverse the z velocity
        else:
            ball.vel.y = 0
            onGround = True
    return onGround

# Ball Collide
e_res = 0.6 # coefficient of restitution

def ball_collide(ball1,ball2):
    normal = (ball2.pos - ball1.pos) / mag(ball2.pos - ball1.pos) # Vector pointing from ball1 to ball2 position

    # Reset position so collision doesn't run multiple times
    distance = mag(ball2.pos-ball1.pos)
    desired_distance = ball1.radius + ball2.radius
    ball2.pos = ball2.pos + (desired_distance - distance + 0.01)*normal

    # Calculate Normal Velocities
    v1_normal0 = dot(ball1.vel, normal) # initial velocity component of ball one normal to contact plane
    v2_normal0 = dot(ball2.vel, normal) # initial velcoity component of ball two normal to contact plane
    # momentum0_normal = ball1.mass*v1_normal0 + ball2.mass*v2_normal0 # Initial momentum in normal direction
    v1_normalf = v1_normal0 + (ball2.mass*(1+e_res)*(v2_normal0-v1_normal0)) / (ball1.mass + ball2.mass)
    v2_normalf = v2_normal0 + (ball1.mass*(1+e_res)*(v1_normal0-v2_normal0)) / (ball1.mass + ball2.mass)

    # Set final velocities
    ball1.vel = ball1.vel + (v1_normalf-v1_normal0)*normal
    ball2.vel = ball2.vel + (v2_normalf-v2_normal0)*normal


# Constants
RATE = 60
SCALE = 30
GRAVITY = 9.8
dt = 1.0/(1.0*RATE)
# soln_dt = (stop-start)/steps
t = 0
# railcar.rotate(axis=vec(1,0,0), angle=pi/4)
base_up = vec(0,1,0) # Defining default roll axis
base_forward = vec(1,0,0) # Defining default pitch axis
i = 0

### Loop
while True:
    rate(RATE)

    # z = x[i,0] # bounce
    # phi = x[i,1] # Roll
    # theta = x[i,2] # Pitch

    # Get time index from solution
    # i = round(t / soln_dt)
    # print('phi = ' + str(phi))
    # print('i = ' + str(i))

    # Carbody Response
    # railcar.pos = SCALE*vec(0,z,0) # Carbody Bounce
    # railcar.up = base_up.rotate(axis = vec(1,0,0), angle = SCALE*phi) # Carbody Roll
    # railcar.axis = base_forward.rotate(axis = vec(0,0,1), angle = SCALE*theta) # Carbody Pitch

    # Dynamic Response
    player.pos = player.pos + player.vel * dt
    ball1.pos = ball1.pos + ball1.vel * dt

    # Floor Collisions
    player.onGround = floor_collide(player)
    if not player.onGround:
        player.vel = player.vel - vec(0,GRAVITY*dt,0)

    ball1.onGround = floor_collide(ball1)
    if not ball1.onGround:
        ball1.vel = ball1.vel - vec(0,GRAVITY*dt,0)

    # Ball Collisions
    distance = mag(ball1.pos - player.pos)
    if distance < (player.radius + ball1.radius):
        ball_collide(player, ball1)

    # Reset Sim
    if i == (998):
        t = 0
    # Increment Time
    t += dt
