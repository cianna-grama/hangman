# Cianna Grama
# Hangman Game
# Hangman Game Methods Class

from random import *
from graphics import *
from Button import *
from imageClass import *
from time import sleep
import os

class HangmanGameMethods:
    """Attributes of this Hangman Class are as follows. 
    """

    def __init__(self, topic):
        """Constructor that initalizes instance variables.
        It allows the selected topic to be imputted into the gamemode
        and selects a random word from the topics list. Assigns the selected
        word to self.gameWord"""

        self.topic = topic

        # create file path
        filepath = os.path.join("documents", topic + ".txt")

        # open the file of the selected topic
        file = open(filepath, mode = "r")

        # reads the file
        topicFile = file.read()

        # split the words from the file into a list
        topicWords = topicFile.split()

        # pick a random word from the file and set it as the game word
        self.gameWord = topicWords[randrange(0, len(topicWords))].upper()


    def getWord(self):
        """Method that returns the word for the game."""

        return self.gameWord

    def checkifLetter(self, letter):
        """Method checks if a letter is in the game word.
        It returns true if the letter is in the word and returns
        false if the letter is not in the word."""

        # if the letter is in the word, return true
        if letter in self.gameWord:

            return True

        # if the letter is not in the word, return false
        else:

            return False

    def checkLetterAm(self, letter):
        """Method checks the amount of  times a letter is
        in the game word.  This method returns the amount
        of times when called."""

        # count how many times the letter is in the game word
        # count method found at simplilearn.com
        letterAm = self.gameWord.count(letter)

        return letterAm


    def findIndex(self, letter, letterAm):
        """Method finds the index(s) of a letter depending
        on the amount of times the letter is in the word.
        This method accounts for a letter being in a word 4
        times max."""

        # if the letter is in the word 1 time
        if letterAm == 1:
    
            # find the index of the letter for each time the letter is in the word
            index1 = self.gameWord.find(letter) # find method found at stackoverflow.com

            # return a list of the indexes
            return [index1]


        # if the letter is in the word 2 times
        elif letterAm == 2:

            # find the index of the letter for each time the letter is in the word
            index1 = self.gameWord.find(letter)

            index2 = self.gameWord.find(letter, index1 + 1) 

            # return a list of the indexes
            return [index1, index2]

        # if the letter is in the word 3 times
        elif letterAm == 3:

            # find the index of the letter for each time the letter is in the word
            index1 = self.gameWord.index(letter)

            index2 = self.gameWord.index(letter, index1 + 1)

            index3 = self.gameWord.index(letter, index2 + 1)

            # return a list of the indexes
            return [index1, index2, index3]

        # if the letter is in the word 4 times
        elif letterAm == 4:

            # find the index of the letter for each time the letter is in the word
            index1 = self.gameWord.index(letter)

            index2 = self.gameWord.index(letter, index1 + 1)

            index3 = self.gameWord.index(letter, index2 + 1)

            index4 = self.gameWord.index(letter, index3 + 1)            

            # return a list of the indexes
            return [index1, index2, index3, index4]


    def drawLetter(self, win, letter, indexes):
        """This method draws a correctly guessed letter in
        the right place on the screen, corresponding with
        the index position and the empty line that symbolizes
        where the letter should go."""

        # for each index in the index list
        for index in indexes:

            # draw the index in the correct place using the drawIndexCorrectly method
            self.drawIndexCorrectly(win, index, letter)


    def drawIncorrectLetter(self, win, letter, errorNum):
        """This method draws an incorrectly guessed letter in
        the area on the screen labeled as incorrect guesses.
        The location of the drawing of the letter is
        dependant on the amount of incorrect letter guesses
        that have been made."""

        # set starting x and y positions for the first error
        Xpos = 12
        Ypos = 20

        if errorNum == 1:

            Xpos = Xpos

        elif errorNum == 2:

            Xpos += (5 * (errorNum - 1))

        elif errorNum == 3:

            Xpos += (5 * (errorNum - 1))            

        elif errorNum == 4:

            Xpos += (5 * (errorNum - 1))            
        
        elif errorNum == 5:

            Xpos += (5 * (errorNum - 1))

        elif errorNum == 6:

            Xpos += (5 * (errorNum - 1))

        elif errorNum == 7:

            Xpos += (5 * (errorNum - 1))

        # draw the letter on the screen
        drawletter = Text(Point(Xpos, Ypos), letter)
        drawletter.setSize(30)
        drawletter.draw(win)
        
        
    def drawIndexCorrectly(self, win, index, letter):
        """This method draws a letter in the corresponding
        empty line depending on the index. This a helper
        function for the draw letter method."""

        # set starting x and y positions for the index 0 letter
        Xpos = 10
        Ypos = 75

        # creates a text object for the letter depending on what index the letter is
        if index == 0:

            drawindex = Text(Point(Xpos, Ypos), letter)

        elif index == 1:

            drawindex = Text(Point(Xpos + (7 * index), Ypos), letter)

        elif index == 2:

            drawindex = Text(Point(Xpos + (7 * index), Ypos), letter)

        elif index == 3:

            drawindex = Text(Point(Xpos + (7 * index), Ypos), letter)

        elif index == 4:

            drawindex = Text(Point(Xpos + (7 * index), Ypos), letter)

        elif index == 5:

            drawindex = Text(Point(Xpos + (7 * index), Ypos), letter)

        elif index == 6:

            drawindex = Text(Point(Xpos + (7 * index), Ypos), letter)

        elif index == 7:

            drawindex = Text(Point(Xpos + (7 * index), Ypos), letter)
            
        elif index == 8:

            drawindex = Text(Point(Xpos + (7 * index), Ypos), letter)

        elif index == 9:

            drawindex = Text(Point(Xpos + (7 * index), Ypos), letter)

        elif index == 10:

            drawindex = Text(Point(Xpos + (7 * index), Ypos), letter)

        elif index == 11:

            drawindex = Text(Point(Xpos + (7 * index), Ypos), letter)

        drawindex.setSize(30)
        drawindex.draw(win)                  


###################### PAGES HELPER FUNCTIONS ######################        
def winpage(win):
    
    # write you win on the screen 
    winText = Text(Point(50, 50), "YOU WIN!")
    winText.setSize(60)
    winText.setFill("white")

    winBox = Rectangle(Point(25, 40), Point(75, 60))
    winBox.setFill("blue")

    winBox.draw(win)                   
    winText.draw(win)
    
def losepage(win):

    # write you lose on the screen around a white box
    loseText = Text(Point(50, 50), "YOU LOSE")
    loseText.setSize(60)
    loseText.setFill("white")

    loseBox = Rectangle(Point(25, 40), Point(75, 60))
    loseBox.setFill("red")

    loseBox.draw(win)                   
    loseText.draw(win)                     


###################### HELPER FUNCTIONS ######################
def playGame(win, pt, playButton):
    
    # undraw the click to play button
    playButton.undraw()

    # ask user to select a topic that they want to play the game with
    topicInstructions = Text(Point(50, 80), "Select the topic of the word for your game")
    topicInstructions.setSize(20)
    topicInstructions.setFill("black")
    topicInstructions.draw(win)

    # create buttons for each possible topic selection:
    # create animal button
    animalButton = Button(win, Point(20, 60), 15, 7, "Animals")

    #create food button
    foodButton = Button(win, Point(39, 60), 15, 7, "Food")

    #create colors button
    colorsButton = Button(win, Point(58, 60), 15, 7, "Colors")

    #create shapes button
    shapesButton = Button(win, Point(77, 60), 15, 7, "Shapes")

    # get a mouse click
    pt = win.getMouse()

    # set topic choice to false
    topicChoice = False

    # while not button pressed
    while topicChoice == False:
    
        if animalButton.isClicked(pt):

            selectedTopic = "animal"
            topicChoice = True

        elif foodButton.isClicked(pt):

            selectedTopic = "food"
            topicChoice = True

        elif colorsButton.isClicked(pt):

            selectedTopic = "color"
            topicChoice = True
            
        elif shapesButton.isClicked(pt):

            selectedTopic = "shape"
            topicChoice = True
       
    # start the hangman game class (which randomly selects a word from the lists of each possible topic)
    game = HangmanGameMethods(selectedTopic)

    # undraw all the topic buttons and instructions from the screen
    topicInstructions.undraw()
    animalButton.undraw()
    foodButton.undraw()
    colorsButton.undraw()
    shapesButton.undraw()

    # draw the starting empty gallows object for the images
    hImages = ImageH(win) # see class in other file

    # get the selected game word
    gameWord = game.getWord()
    
    # find the length of the selected word
    gameWordLength = len(gameWord)

    # set location of first letter placeholders
    Xpos = 7.5
    Ypos = 73

    # for the length of the selected word
    for i in range(gameWordLength):

        # create a line with the first x and y positions
        line = Line(Point(Xpos, Ypos), Point(Xpos + 5, Ypos))
        line.draw(win)

        # add 7 to the first x position
        Xpos += 7

    # have an input box where the user can put their letter guess with instructions near the input box
    inputInstructions = Text(Point(20, 60), "Enter a letter to guess!")
    inputInstructions.setSize(20)
    inputInstructions.draw(win)
    
    inputText = Entry(Point(20, 55), 10)
    inputText.draw(win)

    # create a label for the place where the incorrectly guessed letters will go
    incorrectGuessLabel = Text(Point(20, 25), "Incorrect Guesses:")
    incorrectGuessLabel.setSize(20)
    incorrectGuessLabel.draw(win)

    return game, hImages, gameWord, gameWordLength, inputText, pt


def guessFunction(win, pt, guessButton, inputText, game, hImages, gameWord, gameWordLength):

    # set the amount of incorrect guesses to 0
    incorrectGuesses = 0
    
    # create an empty list to put all the guessed words
    # make one for correct guesses and one for incorrect guesses too
    guesses = []
    correctGuessList = []
    
    while not incorrectGuesses == 6:

        # if the guess button is pressed:
        if guessButton.isClicked(pt):
    
            # get the guessed letter from the input
            letterGuess = inputText.getText().upper()
            
            # check for some user error: remind user of instructions if user inputs a non letter, more than one letter, or the letter has already been guessed
            if not letterGuess.isalpha():

                reminder1 = Text(Point(40, 55), "Please enter one alphabetical letter!")
                reminder1.draw(win)
                sleep(2)
                reminder1.undraw()

                pt = win.getMouse()

                letterGuess = inputText.getText().upper()

            if len(letterGuess) > 1:

                reminder1 = Text(Point(40, 55), "Please enter one alphabetical letter!")
                reminder1.draw(win)
                sleep(2)
                reminder1.undraw()

                pt = win.getMouse()

                letterGuess = inputText.getText().upper()

            if letterGuess in guesses:

                # tell user that they already guessed that letter
                alrguessed = Text(Point(40, 55), "Letter already guessed!\nPlease guess another letter")
                alrguessed.draw(win)
                sleep(2)
                alrguessed.undraw()

                pt = win.getMouse()

                letterGuess = inputText.getText().upper()                

            # add the letter to the list of guesses
            guesses.append(letterGuess)

           # use checkLetter method on the guessed letter to see if the letter is in the word
            ifLetter = game.checkifLetter(letterGuess) # returns True or False

            # if the letter is in the word
            if ifLetter == True:

                # add the letter to the list of correct guesses
                correctGuessList.append(letterGuess)                
                
                # use checkLetterAm method to check how many times the letter is in the word
                letterAm = game.checkLetterAm(letterGuess)# returns the amount of times the letter is in the word

                # add the letter to the list of correct guesses as many times as the letter exists in the list
                for i in range(letterAm - 1):
                    
                    correctGuessList.append(letterGuess)
                    
                # return the index list of the letter
                indexes = game.findIndex(letterGuess, letterAm) # returns a list of the indexes, even if there is just one

                # use the drawLetter method to draw the letter on screen at the corresponding empty guess lines
                game.drawLetter(win, letterGuess, indexes)

                # if the length of correct guess list is equal to the length of the selected word                      
                if len(correctGuessList) == len(gameWord):

                    # deactivate the guess button
                    guessButton.deactivate()

                    # sleep for 1 seconds before the win page
                    sleep(1)

                    # draw the win page
                    winpage(win)

                    
            # if the letter is not in the word
            elif ifLetter == False:
                
                # increase the incorrect guesses counter    
                incorrectGuesses += 1

                # draw the hangamn image corresponding to the incorrect guess
                hImages.drawImage(win, errorNum = incorrectGuesses)
                
                # use drawIncorrectLetter method draw the letter under incorrect guesses
                game.drawIncorrectLetter(win, letterGuess, incorrectGuesses)

                # if the incorrect guesses reach 6:
                if incorrectGuesses == 6:

                    # deactivate the guesses button
                    guessButton.deactivate()

                    # sleep for 2 seconds before lose page
                    sleep(1)

                    # draw the lose page
                    losepage(win)

                    # tell the user what the word was
                    correctWord = Text(Point(50, 43), "The correct word was " + gameWord.lower())
                    correctWord.setSize(20)
                    correctWord.setFill("white")
                    correctWord.draw(win)

        # get another mouse click if the guess button is not clicked
        pt = win.getMouse()

    # if the incorrect guesses reaches 6 (while loop breaks):
    return pt


###################### MAIN ######################
def main():
    #
    file = open("README.txt", "w")
              
    #create graphics window, define the dimensions,set coordinates 
    win = GraphWin("Hangman Game", 800, 800) #Define the dimensions
    win.setCoords(0,0,100,100) #set the coordinates
    win.setBackground("white") #set the background color

    # draw big text that says "Hangman"
    gameName = Text(Point(50, 90), "HANGMAN")
    gameName.setSize(60)
    gameName.setFill("purple")
    gameName.draw(win)
    
    #Create "Click to Play" Button
    playButton = Button(win, Point(50, 60), 15, 7, "Click to Play")

    #create quit button
    quitButton = Button(win, Point(90, 5), 10, 5, "Quit")

    # get a mouse click
    pt = win.getMouse()

    # while the quit button is not pressed
    while quitButton.isClicked(pt) == False:

        # if play/ start game button is clicked:
        if playButton.isClicked(pt):

            game, hImages, gameWord, gameWordLength, inputText, pt = playGame(win, pt, playButton)

            # create a button that user presses once they have enterd a word
            guessButton = Button(win, Point(20, 50), 10, 5, "Guess")

        if guessButton.isClicked(pt):

            pt = guessFunction(win, pt, guessButton, inputText, game, hImages, gameWord, gameWordLength)
        
        # if nothing is clicked, get another mouse click
        pt = win.getMouse()

    # if quit button is clicked, close the window
    win.close()    

if __name__ == "__main__":
    main()

    
