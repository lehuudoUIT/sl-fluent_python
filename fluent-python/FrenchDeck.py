# Define a card type using a collection
class Card():
    rank: str = ""
    suit: str = ""
    def __init__(self, rank: str, suit: str) -> None:
        self.rank = rank
        self.suit = suit
    
    def __str__(self) -> str:
        return f"This card is {self.rank} of {self.suit}"

card: Card = Card(rank='2', suit='spade')
print(card)        

class FrenchDeck:
    # Define attribute of a Deck (ranks, suits)
    ranks: list[str] = [str(i) for i in range(2, 11)] + ['J', 'Q', 'K', 'A']
    suits: list[str] = ['spade', 'club', 'diamond', 'heart']
    cards: list[Card] = None

    def __init__(self) -> None:
        # Init a deck with 52 cards
        self.cards: list[Card] = [Card(rank=rank, suit=suit) for rank in self.ranks for suit in self.suits]

    def __len__(self) -> int:
        return len(self.cards)

    def __getitem__(self,  position: int) -> Card:
        return self.cards[position]

deck = FrenchDeck()
# print(len(deck))
# print(deck[10])

# Choose a random card from deck
from random import choice
random_card = choice(deck)
print(f"Random card: {random_card}") 
print(deck[:3])