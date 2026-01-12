"""
Game logic for 5 Crowns
"""
import random
from typing import List, Dict, Tuple, Optional
from cards import Card, Rank, Suit


class GameState:
    """Represents the current state of the game"""
    WAITING = "waiting"
    PLAYING = "playing"
    GOING_OUT = "going_out"
    ROUND_OVER = "round_over"
    GAME_OVER = "game_over"


class FiveCrownsGame:
    """Main game logic for 5 Crowns"""
    
    def __init__(self, num_players: int = 1):
        self.num_players = num_players
        self.current_round = 1
        self.max_rounds = 11
        self.scores: Dict[int, int] = {i: 0 for i in range(num_players)}
        self.current_player = 0
        self.state = GameState.WAITING
        self.deck = None
        self.discard_pile: List[Card] = []
        self.hands: Dict[int, List[Card]] = {}
        self.has_drawn = False
        self.can_go_out = False
        
    def start_round(self):
        """Start a new round"""
        from cards import Deck
        self.deck = Deck()
        self.discard_pile = []
        self.current_player = 0
        self.state = GameState.PLAYING
        self.has_drawn = False
        self.can_go_out = False
        
        # Deal cards based on round number
        cards_per_player = self.current_round + 2  # Round 1 = 3 cards, Round 11 = 13 cards
        self.hands = {}
        
        for player in range(self.num_players):
            self.hands[player] = self.deck.deal(cards_per_player)
        
        # Start discard pile
        if self.deck.cards:
            self.discard_pile.append(self.deck.draw())
    
    def get_wild_rank(self) -> int:
        """Get the wild card rank for current round"""
        return self.current_round + 2  # Round 1 = 3, Round 11 = 13 (King)
    
    def draw_from_deck(self, player: int) -> bool:
        """Player draws from deck"""
        if self.state != GameState.PLAYING or player != self.current_player:
            return False
        if self.has_drawn:
            return False
        
        # If deck is empty, shuffle discard pile (except top card) to make new deck
        if len(self.deck) == 0:
            if len(self.discard_pile) <= 1:
                return False  # Can't draw if no cards available
            # Keep top card, shuffle the rest
            top_card = self.discard_pile[-1]
            rest = self.discard_pile[:-1]
            random.shuffle(rest)
            self.deck.cards = rest
            self.discard_pile = [top_card]
        
        card = self.deck.draw()
        if card:
            self.hands[player].append(card)
            self.has_drawn = True
            return True
        return False
    
    def draw_from_discard(self, player: int) -> bool:
        """Player draws from discard pile"""
        if self.state != GameState.PLAYING or player != self.current_player:
            return False
        if self.has_drawn or not self.discard_pile:
            return False
        
        card = self.discard_pile.pop()
        self.hands[player].append(card)
        self.has_drawn = True
        return True
    
    def discard(self, player: int, card_index: int) -> bool:
        """Player discards a card"""
        if self.state != GameState.PLAYING or player != self.current_player:
            return False
        if not self.has_drawn:
            return False
        if card_index < 0 or card_index >= len(self.hands[player]):
            return False
        
        card = self.hands[player].pop(card_index)
        self.discard_pile.append(card)
        self.has_drawn = False
        
        # Check if player can go out
        self.can_go_out = self.can_go_out_check(player)
        
        # Move to next player
        self.next_player()
        return True
    
    def next_player(self):
        """Move to next player"""
        self.current_player = (self.current_player + 1) % self.num_players
        self.has_drawn = False
        self.can_go_out = False
    
    def can_go_out_check(self, player: int) -> bool:
        """Check if player can go out (all cards form valid books/runs)"""
        hand = self.hands[player].copy()
        if len(hand) < 2:  # Need at least 2 cards (one to keep, one to discard)
            return False
        
        # Try to arrange all cards into valid books and runs
        # We'll use a simplified check - try to find valid combinations
        return self._can_arrange_hand(hand)
    
    def _can_arrange_hand(self, hand: List[Card]) -> bool:
        """Check if hand can be arranged into valid books/runs"""
        if len(hand) < 3:
            return False
        
        # Try to find valid combinations
        # This is a simplified version - a full implementation would use backtracking
        wild_rank = self.get_wild_rank()
        used = [False] * len(hand)
        
        # Try to find books and runs
        return self._find_combinations(hand, used, wild_rank)
    
    def _find_combinations(self, hand: List[Card], used: List[bool], wild_rank: int) -> bool:
        """Recursively find valid combinations"""
        if all(used):
            return True
        
        # Try to find a book (3+ cards of same rank)
        for i in range(len(hand)):
            if used[i]:
                continue
            
            book = [hand[i]]
            book_indices = [i]
            
            for j in range(i + 1, len(hand)):
                if used[j]:
                    continue
                
                card = hand[j]
                if (card.rank == hand[i].rank or 
                    card.is_wild(wild_rank) or 
                    hand[i].is_wild(wild_rank)):
                    book.append(card)
                    book_indices.append(j)
            
            if len(book) >= 3:
                # Try using this book
                for idx in book_indices:
                    used[idx] = True
                if self._find_combinations(hand, used, wild_rank):
                    return True
                # Backtrack
                for idx in book_indices:
                    used[idx] = False
        
        # Try to find a run (3+ consecutive cards of same suit)
        for suit in Suit:
            suit_cards = [(hand[i], i) for i in range(len(hand)) 
                         if not used[i] and (hand[i].suit == suit or hand[i].is_wild(wild_rank))]
            
            if len(suit_cards) >= 3:
                # Sort by rank value
                suit_cards.sort(key=lambda x: x[0].rank.value if not x[0].is_wild(wild_rank) else 0)
                
                # Try to find consecutive sequence
                run = [suit_cards[0]]
                run_indices = [suit_cards[0][1]]
                
                for card, idx in suit_cards[1:]:
                    last_rank = run[-1][0].rank.value if not run[-1][0].is_wild(wild_rank) else 0
                    curr_rank = card.rank.value if not card.is_wild(wild_rank) else 0
                    
                    if curr_rank == last_rank + 1 or card.is_wild(wild_rank):
                        run.append((card, idx))
                        run_indices.append(idx)
                
                if len(run) >= 3:
                    for idx in run_indices:
                        used[idx] = True
                    if self._find_combinations(hand, used, wild_rank):
                        return True
                    for idx in run_indices:
                        used[idx] = False
        
        return False
    
    def go_out(self, player: int) -> bool:
        """Player goes out"""
        if self.state != GameState.PLAYING or player != self.current_player:
            return False
        if not self.can_go_out:
            return False
        
        self.state = GameState.GOING_OUT
        return True
    
    def calculate_score(self, player: int) -> int:
        """Calculate score for player's remaining cards"""
        hand = self.hands[player]
        wild_rank = self.get_wild_rank()
        return sum(card.wild_value(wild_rank) for card in hand)
    
    def end_round(self):
        """End current round and calculate scores"""
        for player in range(self.num_players):
            score = self.calculate_score(player)
            self.scores[player] += score
        
        self.current_round += 1
        if self.current_round > self.max_rounds:
            self.state = GameState.GAME_OVER
        else:
            self.state = GameState.ROUND_OVER
    
    def get_winner(self) -> Optional[int]:
        """Get player with lowest score"""
        if self.state != GameState.GAME_OVER:
            return None
        return min(self.scores, key=self.scores.get)
