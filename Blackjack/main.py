# Blackjack, with one deck is 52 cards (check)
#has to be assigned a suit (check)
#deck needs to be shuffled randomly (check)
# player and dealer gets dealt 2 cards each alternatively
# aim of the game is to get 21
# dealer must stand on 17
# if you draw the same cards you can split having two different bets going
# if you go over 21 it is a bust and game over
# you can hit to get another card or stand to stay at current number
# once game is over all cards go back into the deck and gets shuffled
# Face cards are worth 10 and aces are worth either 1 or 11, rest of the cards are numbered
# so we need a deck firstly
# then i will be making the bot count cards using the formula for it, adjusting to when there is
# more than 1 deck in the pot so the formula will be x amount of counts / x amount of decks

from operator import index
from random import shuffle
from urllib.response import addbase
card_values = {
    "2": 2, "3": 3, "4": 4, "5": 5, "6": 6, "7": 7, "8": 8, "9": 9, "10": 10,
    "Jack": 10, "Queen": 10, "King": 10, "Ace": 1
}


def deck(numbers,face_cards,aces, suits):
    full_deck = []
    for number in numbers:
        for suit in suits:
            full_deck.append(f"{number}{suit}")
    for face_card in face_cards:
        for suit in suits:
            full_deck.append(f"{face_card}{suit}")
    for ace in aces:
        for suit in suits:
            full_deck.append(f"{ace}{suit}")

    shuffle(full_deck)
    return full_deck


def calculate_hand_value(hand):
    total_value = 0
    ace_count = 0
    for card in hand:
        card_name = card.split()[0]  # Extract the card name (e.g., "Jack", "10", "Ace")
        total_value += card_values.get(card_name, 0)

        if card_name == "Ace":
            ace_count += 1


    for _ in range(ace_count):
        if total_value + 10 <= 21:
            total_value += 10



    return total_value


suits = [" of Hearts"," of Clubs"," of Diamonds"," of Spades"]
numbers = [2, 3, 4, 5, 6, 7, 8, 9, 10]
face_cards = ["Jack", "Queen", "King"]
aces = ["Ace"]



shuffled_deck = deck(numbers, face_cards, aces, suits )


players = {
           "Player 1": [],
           "Computer": []

           }

for player in players:
    for count in range(2):
        players[player].append(shuffled_deck.pop())

for player, cards in players.items():
    hand_value = calculate_hand_value(cards)
    print(f"{player}: {cards} {hand_value}")



