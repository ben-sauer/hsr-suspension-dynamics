#
# final.py
#

# import vpython functions
from vpython import *

# import solution data from simulation.py
from simulation import x, start, steps, stop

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
    ball = sphere(radius = 0.24,
                color = vec(0.3, 0.5, 0.8))
    ball.pos = starting_position
    ball.mass = player.radius**2
    ball.vel = vec(0,0,0)

    return ball

### Railcar

# Original sizes based on high speed rail car:
# WIDTH = 2.1
# LENGTH = 18

# Sizes that make the game more fun
WIDTH = 4
LENGTH = 20

base = box(size = vec(LENGTH, 2, WIDTH),
            pos = vec(0,1.15,0),
            color = .95*vec(1,0.35,0.2)) # Red

bogie_box = box(size = vec(LENGTH+0.2, 0.5, WIDTH-0.1),
            pos = vec(0,0,0),
            color = .25*vec(1,0.75,0.6)) # Brown

railcar_objects = [base, bogie_box]
railcar = compound(railcar_objects, pos = vec(0,0,0))

# End Zone
end_zone = box (size = vec(3,100,WIDTH + 2),
                pos = vec(13,-30,0),
                color = vec(0.2,1,0.3),
                opacity = 0.4)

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
player = sphere(radius = 0.13,  # Ball is an object of class sphere
              color = vec(0.8, 0.5, 0.0))
player.mass = player.radius**2 * 1.8    # We cheat and make the player more massive so that it feels better to play
player.pos = vec(-6,6,0)
player.vel = vec(0,0,0)                 # This is its initial velocity

print(str(player.pos))

def reset_game():
    player.pos = vec(-8,6,0)
    player.vel = vec(0,0,0)
    ball1.pos = vec(0,7,0.2)
    ball1.vel = vec(0,0,0)

# Create interactable ball
ball1 = make_ball(vec(0,7,0.2))

print(str(ball1.pos))

# +++ Start of EVENT-HANDLING section--separate functions for
#                                keypresses and mouse clicks...

def check_keys(onGround = False):
    """This function will be called repetivively in while loop so 
    that we dont have input delay like when using usual windows input"""

    keys = keysdown()

    amount = 0.17 # acceleration amount with keypress
    max_vel = 28
    camera_vec = norm(vec(scene.forward.x,0,scene.forward.z))
    right_vec = norm(cross(camera_vec, scene.up))

    if any(k in keys for k in ['up', 'w', 'W', 'i', 'I']) and player.vel.x < max_vel:
        player.vel = player.vel + camera_vec*amount
    if any(k in keys for k in ['left', 'a', 'A', 'j', 'J']) and -player.vel.z < max_vel:
        player.vel = player.vel + right_vec*(-amount)
    if any(k in keys for k in ['down', 's', 'S', 'k', 'K']) and -player.vel.x < max_vel:
        player.vel = player.vel + camera_vec*(-amount)
    if any(k in keys for k in ['right', 'd', 'D', 'l', 'L']) and player.vel.z < max_vel:
        player.vel = player.vel + right_vec*amount
    if any(k in keys for k in ['r', 'R']):
        reset_game()
    if ' ' in keys and onGround:
        player.pos += vec(0,0.05,0) # Avoid collision trouble on next check
        player.vel += vec(0,5.3,0)

def click_fun(event):
    """This function is called each time the mouse is clicked."""
    print("event is", event.event, event.which)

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


def roof_collide(ball, vy, dt):
    """Handle dynamic collision with shaking roof and input object
    """
    normal = norm(railcar.up)
    rail_s0 = railcar.pos

    # Get y of shadow on roof
    EXTRA_RAILCAR_HEIGHT = 1.2
    local_y_roof = rail_s0.y - (normal.x * (ball.pos.x-rail_s0.x) + normal.z * (ball.pos.z-rail_s0.z)) / normal.y
    local_y_surface = local_y_roof + EXTRA_RAILCAR_HEIGHT + ball.radius

    # Check if contacting
    right_v = norm(cross(railcar.axis,normal))
    forward_v = norm(railcar.axis)
    if (ball.pos.y < local_y_surface and ball.vel.y < vy) and (abs(ball.pos.x) <= (LENGTH/2 * forward_v.x)) and (abs(ball.pos.z) <= (WIDTH/2 * right_v.z)):

        ball.pos.y = local_y_surface # reset to avoid spamming collisions.

        # Find projection of graity and effect on velocity
        slope = (5/7) * (GRAVITY - dot(GRAVITY,normal) * normal)
        ball.vel += 4 * slope * dt # multiply by 4 for exagerrated effect

        # aligning current velocity with sloope and shake so ball doesn't shake
        ball.vel -= dot(ball.vel, normal) * normal
        ball.vel.y += vy

        # friction
        ball.vel = (1-FRICTION)*ball.vel
        return True
    else:
        ball.vel += GRAVITY * dt
        return False


# Ball Collide
e_res = 0.8 # coefficient of restitution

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
SCALE = 54
FRICTION = 0.06 #Value from 0-1
GRAVITY = vec(0,-9.8,0)
dt = 1.0/(1.0*RATE)
soln_dt = (stop-start)/steps
t = 0
# railcar.rotate(axis=vec(1,0,0), angle=pi/4)
base_up = vec(0,1,0) # Defining default roll axis
base_forward = vec(1,0,0) # Defining default pitch axis
i = 0
scene.range = 2
scene.forward = vec(4,-2,0)
player.onGround = False
player.airtime = 0
ball1.airtime = 0

### Loop
while True:
    rate(RATE)

    # Check Keys being pressed
    check_keys(player.onGround)

    # Active Camera
    scene.center = player.pos
    # scene.camera.follow(player)

    z = x[i,0] # bounce
    phi = x[i,1] # Roll
    theta = x[i,2] # Pitch

    # Get time index from solution
    i = round(t / soln_dt)
    # print('phi = ' + str(phi))
    # print('i = ' + str(i))

    # Carbody Response
    railcar.pos = SCALE*vec(0,z,0) # Carbody Bounce
    railcar.up = base_up.rotate(axis = vec(1,0,0), angle = SCALE*phi) # Carbody Roll
    railcar.axis = base_forward.rotate(axis = vec(0,0,1), angle = SCALE*theta) # Carbody Pitch

    ### Dynamic Responses

    # Roof Collision
    player.onGround = roof_collide(player, x[i,7],dt)
    ball1.onGround = roof_collide(ball1,x[i,7],dt)

    # Airtime resets
    if player.onGround:
        player.airtime = 0
    else:
        player.airtime += 1

    if ball1.onGround:
        ball1.airtime = 0
    else:
        ball1.airtime += 1

    if player.airtime > 80 or ball1.airtime > 90:
        reset_game()
        player.airtime = 0
        ball1.airtime = 0

    # End Zone
    if ball1.pos.x > (end_zone.pos.x - ((end_zone.size.x)/2 - 0.5)):
        player.airtime = 0
        ball1.airtime = 0
        player.vel = vec(0,1,0)
        ball1.vel = vec(0,1,0)
        player.shininess = 0.9

    # Ball Collisions
    distance = mag(ball1.pos - player.pos)
    if distance < (player.radius + ball1.radius):
        ball_collide(player, ball1)

    # Apply player velocity
    player.pos = player.pos + player.vel * dt

    # Apply object velocity
    ball1.pos = ball1.pos + ball1.vel * dt

    # Floor Collisions
    # player.onGround = floor_collide(player)
    # if not player.onGround:
    #     player.vel = player.vel - vec(0,GRAVITY*dt,0)
    # else:
    #     player.vel = (1-FRICTION)*player.vel

    # ball1.onGround = floor_collide(ball1)
    # if not ball1.onGround:
    #     ball1.vel = ball1.vel + GRAVITY

    # Reset Sim
    if i == (998):
        t = 0
    # Increment Time
    t += dt
