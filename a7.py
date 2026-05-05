# a7.py
# Sharon Lin (sl3626)
# May 4, 2026

import dice

class Rules():
    """ A class to store some of the basic assumptions and rules of the game. """

    NUM_DICE = 5

    # Numbers for each of the 13 categories
    CHANCE = 0
    ONES = 1
    TWOS = 2
    THREES = 3
    FOURS = 4
    FIVES = 5
    SIXES = 6
    THREE_OF_A_KIND = 7
    FOUR_OF_A_KIND = 8
    FULL_HOUSE = 9
    SM_STRAIGHT = 10
    LG_STRAIGHT = 11
    YAHTZEE = 12
    NUM_CATEGORIES = 13

    # number constants
    FULL_HOUSE_PTS = 25
    SM_STRAIGHT_PTS = 30
    LG_STRAIGHT_PTS = 40
    YAHTZEE_PTS = 50

    #  class attributes
    THREE_SAME_NUM = 3
    FOUR_SAME_NUM = 4
    FIVE_SAME_NUM = 5

    MAX_FULL_THREE_NUM = 3
    MAX_FULL_TWO_NUM = 2

    # CHANCE has the value 0 above, and CHANCE  goes in location [0]
    # ...
    # YAHTZEE has the value 12 above, and YAHTZEE goes in location [12]
    names = ["Chance", "Ones", "Twos", "Threes", "Fours", "Fives", "Sixes",\
             "3 of a kind", "4 of a kind", "Full House", "Small Straight",\
             "Large Straight", "Yahtzee (5x!)"]

    descriptions = [" -- sum all 5 dice ",
                    "   -- sum 1s only    ",
                    "   -- sum 2s only    ",
                    " -- sum 3s only    ",
                    "  -- sum 4s only    ",
                    "  -- sum 5s only    ",
                    "  -- sum 6s only    ",
                    " -- sum all 5 ",
                    " -- sum all 5 ",
                    "      -- "+str(FULL_HOUSE_PTS)+" pts",
                    " -- "+str(SM_STRAIGHT_PTS)+" pts",
                    " -- "+str(LG_STRAIGHT_PTS)+" pts",
                    "  -- "+str(YAHTZEE_PTS)+" pts"]


class Category():
    """
    This is the Category class. You will need to create its subclasses to
    represent the different categories in Yahtzee. The Chance class is an
    example of one way to implement a category. You may choose to implement
    the categories differently, but you must have a way to represent each
    category and its associated score.
    """

    def __init__(self, index):
        """
        Creates an instance of a Category with the following attributes:

        index:      [int] which scorecard entry this is associated with
        is_filled:  [bool] whether a hand has been assigned to this category
                    (this is always False in the beginning)
        points:     [int] once a hand as been associated with this category,
                    the points attribute will reflect the score
        max_points: [int] the best score one can get with this category. this
                    field will be used for the scoreboard to let users know
                    how many points they stand to earn under this category

        Precondition: index is a valid category index (0-12)
        """
        assert index >= 0, "index must be a positive integer"
        assert index <= Rules.YAHTZEE, \
            "index must be no larger than "+str(Rules.YAHTZEE)
        self.index = index
        self.is_filled = False
        self.points = 0
        self.max_points = Rules.NUM_DICE * dice.Die.NUM_SIDES

    def score(self, hand):
        """
        Default score implementation that can be overridden by subclasses.

        This method does the following:
        1. Set the `is_filled` attribute to True
        2. Set the `points` attribute to the appropriate number of points,
            given the hand and category

        Returns None

        Default behavior: set points to 0.
        Subclasses must override this method for category-specific scoring.

        Precondition: hand is a Hand object
        """
        # Set the points attribute instead.
        self.is_filled = True
        self.points = 0

    def __str__(self):
        """ Returns a human-readable string representation of the Category. """
        end = "/"+str(self.max_points)+"]"
        if not self.is_filled:
            scoretext = " [ "+end
        else:
            scoretext = " ["+str(self.points)+end
        return str(self.index) + ": "+ Rules.names[self.index]+\
            Rules.descriptions[self.index] + scoretext


class Chance(Category):
    """
    Chance is the simplest category in Yahtzee. Any 5-dice hand meets the
    criteria to count for Chance. The score is the sum of the values of all
    the dice in the hand.
    """

    def __init__(self, index):
        assert index == Rules.CHANCE, "index must be " + str(Rules.CHANCE)
        super().__init__(index)

    def score(self, hand):
        """
        When Chance is scored, simply sum the value of all dice in the hand.
        Also mark the category as filled. Each category can only be used once.
        """
        self.points = hand.score()
        self.is_filled = True

class Upper(Category):
    """
    Upper is the subclass for the Categories: Ones, Twos, Threes, Fours, Fives,
    and Sixes.
    """
    def __init__(self, index):
        assert index in [Rules.ONES, Rules.TWOS, Rules.THREES, Rules.FOURS, \
            Rules.FIVES, Rules.SIXES]
        super().__init__(index)
        self.max_points = Rules.NUM_DICE * index

    def score(self, hand):
        score_upper = 0
        for i in hand.get_dice():
            if i.value == self.index:
                score_upper += i.value
        self.points = score_upper
        self.is_filled = True

class nOfAKind(Category):
    def __init__(self, index):
        assert index in [Rules.THREE_OF_A_KIND, Rules.FOUR_OF_A_KIND, \
            Rules.YAHTZEE]
        super().__init__(index)

        if index == Rules.THREE_OF_A_KIND or index == Rules.FOUR_OF_A_KIND:
            self.max_points = Rules.NUM_DICE * dice.Die.NUM_SIDES
        else:
            self.max_points = Rules.YAHTZEE_PTS

    def score(self, hand):
        counts = [0] * dice.Die.NUM_SIDES
        for i in hand.get_dice():
            counts[i.value - 1] += 1
        max_ofAKind = max(counts)

        if self.index == Rules.THREE_OF_A_KIND and max_ofAKind >= \
        Rules.THREE_SAME_NUM:
            self.points = hand.score()
        elif self.index == Rules.FOUR_OF_A_KIND and max_ofAKind >= \
        Rules.FOUR_SAME_NUM:
            self.points = hand.score()
        elif self.index == Rules.YAHTZEE and max_ofAKind == Rules.FIVE_SAME_NUM:
            self.points = Rules.YAHTZEE_PTS
        else:
            self.points = 0

        self.is_filled = True

class FullHouse(Category):
    def __init__(self, index):
        assert index == Rules.FULL_HOUSE
        super().__init__(index)
        self.max_points = Rules.FULL_HOUSE_PTS

    def score(self, hand):
        counts = [0] * dice.Die.NUM_SIDES
        for i in hand.get_dice():
            counts[i.value - 1] += 1

        if Rules.MAX_FULL_THREE_NUM in counts and Rules.MAX_FULL_TWO_NUM \
        in counts:
            self.points = Rules.FULL_HOUSE_PTS
        else:
            self.points = 0

        self.is_filled = True

class Straight(Category):
    def __init__(self, index):
        assert index in [Rules.SM_STRAIGHT, Rules.LG_STRAIGHT]
        super().__init__(index)
        if index == Rules.SM_STRAIGHT:
            self.max_points = Rules.SM_STRAIGHT_PTS
        else:
            self.max_points = Rules.LG_STRAIGHT_PTS

    def score(self, hand):
        counts = [0] * dice.Die.NUM_SIDES
        for i in hand.get_dice():
            counts[i.value - 1] += 1

        if self.index == Rules.SM_STRAIGHT:
            if 0 not in counts[0:4] or 0 not in counts[1:5] or 0 not in \
            counts[2:]:
                self.points = Rules.SM_STRAIGHT_PTS
        elif self.index == Rules.LG_STRAIGHT:
            if 0 not in counts[0:5] or 0 not in counts[1:]:
                self.points = Rules.LG_STRAIGHT_PTS
        else:
            self.points = 0

        self.is_filled = True

class Scorecard():
    """
    The scorecard tells you what categories there are, what points can be
    earned, which ones have been filled, and what your total score is so far.
    """

    def __init__(self):
        """
        Instance attributes:
          total_score: [int] tells you how  many points have been earned
          categories: [list of Category] there are 13 categories in the game
                  and this list keeps track of each of them
        """
        self.total_score = 0
        self.categories = [None]*Rules.NUM_CATEGORIES
        self.categories[Rules.CHANCE] = Chance(Rules.CHANCE)
        self.categories[Rules.ONES] = Upper(Rules.ONES)
        self.categories[Rules.TWOS] = Upper(Rules.TWOS)
        self.categories[Rules.THREES] = Upper(Rules.THREES)
        self.categories[Rules.FOURS] = Upper(Rules.FOURS)
        self.categories[Rules.FIVES] = Upper(Rules.FIVES)
        self.categories[Rules.SIXES] = Upper(Rules.SIXES)
        self.categories[Rules.THREE_OF_A_KIND] = nOfAKind(Rules.THREE_OF_A_KIND)
        self.categories[Rules.FOUR_OF_A_KIND] = nOfAKind(Rules.FOUR_OF_A_KIND)
        self.categories[Rules.FULL_HOUSE] = FullHouse(Rules.FULL_HOUSE)
        self.categories[Rules.SM_STRAIGHT] = Straight(Rules.SM_STRAIGHT)
        self.categories[Rules.LG_STRAIGHT] = Straight(Rules.LG_STRAIGHT)
        self.categories[Rules.YAHTZEE] = nOfAKind(Rules.YAHTZEE)

    def cat_prompt(self):
        print(self)
        print("How would you like to categorize these dice?")

    def set_hand(self, hand, choice):
        """ Associates a hand with one of the game categories. """
        self.categories[choice].score(hand)
        s = self.categories[choice].points
        print("You just earned "+str(s)+" points!\n")
        self.total_score += s

    def __str__(self):
        """ Prints out the scorecard, one category (row) at a time. """
        result = ""
        for c in self.categories:
            result += str(c)+"\n"
        return result

    def choice_okay(self, choice):
        """
        Makes the game more usable by not letting the user select a category
        that has already been chosen or that is not valid.
        """
        if not choice.isnumeric():
            print("Please enter a number.")
            return False
        choice = int(choice)
        if (choice < 0):
            print("category index must be a positive integer.")
            return False
        if (choice > Rules.YAHTZEE):
            print("The largest category index in Yahtzee is "+str(Rules.YAHTZEE))
            return False
        if (self.categories[choice] == None):
            print("This category has not been implemented yet.")
            return False
        if (self.categories[choice].is_filled):
            print("That category has already been filled.")
            return False
        return True

    def get_choice(self):
        """
        Prompts the user to pick a category that they wish apply
        their current hand to.
        """
        choice = input("Your choice: ")
        while(not self.choice_okay(choice)):
            choice = input("Your choice: ")
        return int(choice)

def get_hand():
    """ Rolls the dice and allows the user to re-roll up to 2 more times. """
    print("Rolling the dice...")
    hand = dice.Hand(Rules.NUM_DICE)
    if hand.initiate_reroll():
        hand.initiate_reroll()
    return hand

if __name__=='__main__':
    sc = Scorecard()
    print("Welcome to Yahtzee!")
    print(sc)
    n_turns = Rules.NUM_CATEGORIES - sc.categories.count(None)

    while (n_turns > 0):
        print("You have "+str(n_turns)+" turns left.")
        hand = get_hand()
        sc.cat_prompt()
        choice = sc.get_choice()
        sc.set_hand(hand, choice)
        print(sc)
        print("Current score = "+str(sc.total_score))
        print("--------------------------------------------")
        n_turns -= 1

    print("FINAL SCORE = "+str(sc.total_score)+"\nThanks for playing!")
