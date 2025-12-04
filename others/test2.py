import turtle


wn =turtle.Screen()
wn.title("pong by karanja")
wn.bgcolor("black")
wn.setup(width = 800, height= 600)
wn.tracer(0)

#score
scoreA = 0
scoreB = 0
ball = turtle.Turtle()
ball.speed(0)
ball.shape('circle')
ball.color("white")
ball.goto(0,0)
ball.y = 0.5
ball.x = 0.5

y = 0
x = 0
while x<10 :
    wn.update()




    #ball.setx(ball.xcor() + ball.x)
    
    # y = ball.ycor()  #original y cooordinate of paddle A
    # y += 20    # adding 20 pixels to the y coordinate
    # ball.sety(y)
    
    # y = ball.ycor()
    # y -= 20
    # ball.sety(y)

    
    # y = ball.ycor()
    # y += 20
    # ball.sety(y)

    # y = ball.ycor()
    # y -= 20
    # ball.sety(y)

    # if ball.xcor() > 90:
    #     ball.setx(90)
    #     #ball.x *= -1
     
    # if ball.ycor() > 90:
    #      ball.sety(90)
         #ball.y *= -1 #this reverses the direction of the ball

    # if ball.xcor() < -90:
    #     ball.setx(-90)
    #     ball.x *= -1
    #     scoreB += 1
       
    # if ball.ycor() < -90:
    #     ball.sety(-90)
    #     ball.y *= -1 #this reverses the direction of the ball 
       
    ball.sety(ball.ycor() + ball.y)

   
   

