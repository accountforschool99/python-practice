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
franklin = turtle.Turtle() # creation of object
franklin.shape('turtle')
print(franklin.color())
print(franklin.shape())
print(franklin.pensize())
franklin.speed(1)
franklin.pensize(10)
franklin.pencolor('#fa46af')

franklin.begin_fill()
franklin.fillcolor('#fa46af')
for i in range(2):
    franklin.forward(200)
    franklin.left(90)

# franklin.penup()
franklin.goto(0, 0) #return turtle to origin

franklin.end_fill()
# franklin.pendown()
# #left side
# franklin.pencolor('#fa46af')
# franklin.forward(200)
# franklin.right(90)
# franklin.forward(200)
# --- Enter your code here ---



