"""
Card and Deck classes for 5 Crowns game
"""
from enum import Enum
from typing import List, Optional
import random


class Suit(Enum):
    """Five suits in 5 Crowns"""
    STARS = "★"
    HEARTS = "♥"
    CLUBS = "♣"
    SPADES = "♠"
    DIAMONDS = "♦"


class Rank(Enum):
    """Card ranks in 5 Crowns"""
    THREE = 3
    FOUR = 4
    FIVE = 5
    SIX = 6
    SEVEN = 7
    EIGHT = 8
    NINE = 9
    TEN = 10
    JACK = 11
    QUEEN = 12
    KING = 13
    JOKER = 0  # Special case


class Card:
    """Represents a single card in 5 Crowns"""
    
    def __init__(self, rank: Rank, suit: Optional[Suit] = None, is_joker: bool = False):
        self.rank = rank
        self.suit = suit
        self.is_joker = is_joker
        
    @property
    def value(self) -> int:
        """Get point value of card"""
        if self.is_joker:
            return 50
        return self.rank.value
    
    def is_wild(self, round_num: int) -> bool:
        """Check if card is wild in given round"""
        if self.is_joker:
            return True
        # Wild card matches the number of cards dealt (round number)
        return self.rank.value == round_num
    
    def wild_value(self, round_num: int) -> int:
        """Get point value if card is wild (20 points)"""
        if self.is_wild(round_num):
            return 20
        return self.value
    
    def __str__(self):
        if self.is_joker:
            return "Joker"
        suit_symbol = self.suit.value if self.suit else ""
        rank_str = str(self.rank.value) if self.rank.value <= 10 else self.rank.name.capitalize()[:1]
        return f"{rank_str}{suit_symbol}"
    
    def __repr__(self):
        return self.__str__()
    
    def __eq__(self, other):
        if not isinstance(other, Card):
            return False
        return (self.rank == other.rank and 
                self.suit == other.suit and 
                self.is_joker == other.is_joker)
    
    def __hash__(self):
        return hash((self.rank, self.suit, self.is_joker))


class Deck:
    """Deck for 5 Crowns (two 58-card decks = 116 cards total)"""
    
    def __init__(self):
        self.cards: List[Card] = []
        self._build_deck()
        self.shuffle()
    
    def _build_deck(self):
        """Build the complete 5 Crowns deck"""
        # Build two decks
        for _ in range(2):
            # Add number cards and face cards for each suit
            for suit in Suit:
                for rank in [Rank.THREE, Rank.FOUR, Rank.FIVE, Rank.SIX, 
                            Rank.SEVEN, Rank.EIGHT, Rank.NINE, Rank.TEN,
                            Rank.JACK, Rank.QUEEN, Rank.KING]:
                    self.cards.append(Card(rank, suit))
            
            # Add 3 jokers per deck (6 total)
            for _ in range(3):
                self.cards.append(Card(Rank.JOKER, None, is_joker=True))
    
    def shuffle(self):
        """Shuffle the deck"""
        random.shuffle(self.cards)
    
    def deal(self, num_cards: int) -> List[Card]:
        """Deal specified number of cards"""
        if len(self.cards) < num_cards:
            raise ValueError("Not enough cards in deck")
        dealt = self.cards[:num_cards]
        self.cards = self.cards[num_cards:]
        return dealt
    
    def draw(self) -> Optional[Card]:
        """Draw one card from deck"""
        if not self.cards:
            return None
        return self.cards.pop(0)
    
    def peek(self) -> Optional[Card]:
        """Peek at top card without removing it"""
        if not self.cards:
            return None
        return self.cards[0]
    
    def __len__(self):
        return len(self.cards)
