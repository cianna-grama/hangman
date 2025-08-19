# Cianna and Sarah
# Final Project
# Hangman Game
# Hangman Game image class

from graphics import *

class ImageH:

    """A image class for Hangman creates the different images required
    for a Hangman game. The hanging location is initialized in the class.
    The images are drawn using drawImage() method with a parameter for
    the error amount that draws the corresponding part of the hangman.
    The drawn image can be undrawn using the undrawImage() method with a
    parameter for the image to be undrawn."""

    def __init__(self, win):
        """ Draws an image of the hangman location in a gui window,
        eg: hImages = ImageH(win)"""    
        
        self.pole0 = Line(Point(60, 25), Point(90, 25))
        self.pole1 = Line(Point(80, 25), Point(80, 70))
        self.pole2 = Line(Point(80, 70), Point(65, 70))
        self.pole3 = Line(Point(65, 70), Point(65, 63))
                     
        self.pole0.draw(win)
        self.pole1.draw(win)
        self.pole2.draw(win)
        self.pole3.draw(win)


    def drawImage(self, win, errorNum):
        """ Draws an image of the corresponding error number in the
        gui window. There are 6 possible errors before the player loses,
        and each correspondes with a part of the hanging man: head, body,
        arm 1, arm 2, leg 1, and leg 2."""

        if errorNum == 1:

            self.head = Circle(Point(65, 58), 5)
            self.head.draw(win)

        elif errorNum == 2:

            self.body = Line(Point(65, 53), Point(65, 35))
            self.body.draw(win)
            
        elif errorNum == 3:

            self.arm1 = Line(Point(65, 45), Point(58, 50))
            self.arm1.draw(win)

        elif errorNum == 4:

            self.arm2 = Line(Point(65, 45), Point(72, 50))
            self.arm2.draw(win)

        elif errorNum == 5:

            self.leg1 = Line(Point(65, 35), Point(58, 30))
            self.leg1.draw(win)

        elif errorNum == 6:

            self.leg2 = Line(Point(65, 35), Point(72, 30))
            self.leg2.draw(win)


    def undrawImage(self, errorNum):
        """ Undraws an image of the corresponding error number in the
        gui window. The 6 errors corresponde with a part of the hanging
        man: head, body, arm 1, arm 2, leg 1, and leg 2."""

        if errorNum == 1:

            self.head.undraw()

        elif errorNum == 2:

            self.body.undraw()
            
        elif errorNum == 3:

            self.arm1.undraw()

        elif errorNum == 4:

            self.arm2.undraw()

        elif errorNum == 5:

            self.leg1.undraw()

        elif errorNum == 6:

            self.leg2.undraw()


    def clearScreen(self):
        """ Clears the screen of the images in the hImages class:
        Undraws the gallows (self.pole) drawing and all the drawings
        of the parts of the hanging man's body"""

        for i in range(1, 7):

            self.undrawImage(errorNum = i)
                
        self.pole0.undraw()
        self.pole1.undraw()
        self.pole2.undraw()
        self.pole3.undraw()
             
    
def main():
    print("Test Run")

    win = GraphWin("Image Practice", 800, 800)
    win.setCoords(0, 0, 100, 100)
    win.setBackground("white")

    hImages = ImageH(win)

    hImages.drawImage(win, errorNum = 1)

    hImages.drawImage(win, errorNum = 2)

    hImages.drawImage(win, errorNum = 3)

    hImages.drawImage(win, errorNum = 4)

    hImages.drawImage(win, errorNum = 5)

    hImages.drawImage(win, errorNum = 6)

    pt = win.getMouse()

    hImages.clearScreen()


        


if __name__ == "__main__":

    main()



        
        
