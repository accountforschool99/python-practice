import turtle

# Create the screen (the window the turtle draws in). Do not modify.
screen = turtle.Screen() 


# --- Setup code. Do not modify. ---
# Turtle draws inside a regular window. The two following lines
# find that window and make it stay on top of Thonny, so you can
# watch your drawing without it hiding behind other windows.
root = screen.getcanvas().winfo_toplevel()   # get the turtle window
root.attributes("-topmost", True)            # keep it in front
# --- End of setup code ---
t = turtle.Turtle() #creation of the object
t.speed('slowest')

colors = ['green', 'red', 'orange', 'purple']
size = 120          
hypotenuse = size * (2 ** 0.5)

x, y = 0, 0         

for color in colors:
    t.penup()
    t.goto(x, y)
    t.setheading(0) 
    t.pendown()
    t.pencolor(color)
    t.forward(size)
    t.left(90)
    t.forward(size)
    t.left(135)
    t.forward(hypotenuse)
    x -= 25
    y += 25

turtle.done()
   
    
    
    