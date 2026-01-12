"""
GUI for 5 Crowns game using tkinter
"""
import tkinter as tk
from tkinter import ttk, messagebox
from typing import List, Optional
from cards import Card, Suit
from game import FiveCrownsGame, GameState


class CardButton(tk.Button):
    """Custom button for displaying cards"""
    
    def __init__(self, parent, card: Card, **kwargs):
        self.card = card
        text = str(card)
        if card.is_joker:
            bg_color = "purple"
            fg_color = "white"
        else:
            # Color based on suit
            suit_colors = {
                Suit.HEARTS: "#ff6b6b",
                Suit.DIAMONDS: "#4ecdc4",
                Suit.CLUBS: "#45b7d1",
                Suit.SPADES: "#96ceb4",
                Suit.STARS: "#ffeaa7"
            }
            bg_color = suit_colors.get(card.suit, "white")
            fg_color = "black"
        
        super().__init__(
            parent,
            text=text,
            bg=bg_color,
            fg=fg_color,
            font=("Arial", 12, "bold"),
            width=6,
            height=3,
            relief=tk.RAISED,
            borderwidth=2,
            **kwargs
        )


class FiveCrownsGUI:
    """Main GUI window for 5 Crowns"""
    
    def __init__(self, root: tk.Tk):
        self.root = root
        self.root.title("5 Crowns Card Game")
        self.root.geometry("1000x700")
        self.root.configure(bg="#2c3e50")
        
        self.game = FiveCrownsGame(num_players=1)
        self.selected_card_index: Optional[int] = None
        self.card_buttons: List[CardButton] = []
        
        self.setup_ui()
        self.start_new_game()
    
    def setup_ui(self):
        """Setup the user interface"""
        # Top frame for game info
        info_frame = tk.Frame(self.root, bg="#34495e", pady=10)
        info_frame.pack(fill=tk.X)
        
        self.round_label = tk.Label(
            info_frame,
            text="Round: 1",
            font=("Arial", 16, "bold"),
            bg="#34495e",
            fg="white"
        )
        self.round_label.pack(side=tk.LEFT, padx=20)
        
        self.wild_label = tk.Label(
            info_frame,
            text="Wild: 3s",
            font=("Arial", 16, "bold"),
            bg="#34495e",
            fg="yellow"
        )
        self.wild_label.pack(side=tk.LEFT, padx=20)
        
        self.score_label = tk.Label(
            info_frame,
            text="Score: 0",
            font=("Arial", 16, "bold"),
            bg="#34495e",
            fg="white"
        )
        self.score_label.pack(side=tk.LEFT, padx=20)
        
        self.status_label = tk.Label(
            info_frame,
            text="Game Ready",
            font=("Arial", 14),
            bg="#34495e",
            fg="#2ecc71"
        )
        self.status_label.pack(side=tk.RIGHT, padx=20)
        
        # Main game area
        game_frame = tk.Frame(self.root, bg="#2c3e50")
        game_frame.pack(fill=tk.BOTH, expand=True, padx=20, pady=10)
        
        # Discard pile area (left)
        discard_frame = tk.LabelFrame(
            game_frame,
            text="Discard Pile",
            font=("Arial", 12, "bold"),
            bg="#34495e",
            fg="white",
            padx=10,
            pady=10
        )
        discard_frame.pack(side=tk.LEFT, fill=tk.BOTH, padx=10)
        
        self.discard_label = tk.Label(
            discard_frame,
            text="No cards",
            font=("Arial", 14),
            bg="#34495e",
            fg="white",
            width=15,
            height=5
        )
        self.discard_label.pack()
        
        # Player hand area (center)
        hand_frame = tk.LabelFrame(
            game_frame,
            text="Your Hand",
            font=("Arial", 12, "bold"),
            bg="#34495e",
            fg="white",
            padx=10,
            pady=10
        )
        hand_frame.pack(side=tk.LEFT, fill=tk.BOTH, expand=True, padx=10)
        
        self.hand_canvas = tk.Canvas(
            hand_frame,
            bg="#34495e",
            height=200
        )
        self.hand_canvas.pack(fill=tk.BOTH, expand=True)
        
        hand_scroll = tk.Scrollbar(hand_frame, orient=tk.HORIZONTAL, command=self.hand_canvas.xview)
        hand_scroll.pack(side=tk.BOTTOM, fill=tk.X)
        self.hand_canvas.configure(xscrollcommand=hand_scroll.set)
        
        self.hand_frame_inner = tk.Frame(self.hand_canvas, bg="#34495e")
        self.hand_canvas.create_window((0, 0), window=self.hand_frame_inner, anchor=tk.NW)
        
        # Draw pile area (right)
        draw_frame = tk.LabelFrame(
            game_frame,
            text="Draw Pile",
            font=("Arial", 12, "bold"),
            bg="#34495e",
            fg="white",
            padx=10,
            pady=10
        )
        draw_frame.pack(side=tk.LEFT, fill=tk.BOTH, padx=10)
        
        self.draw_count_label = tk.Label(
            draw_frame,
            text="Cards: 0",
            font=("Arial", 14),
            bg="#34495e",
            fg="white"
        )
        self.draw_count_label.pack()
        
        # Control buttons frame
        control_frame = tk.Frame(self.root, bg="#2c3e50", pady=10)
        control_frame.pack(fill=tk.X)
        
        self.draw_deck_btn = tk.Button(
            control_frame,
            text="Draw from Deck",
            font=("Arial", 12, "bold"),
            bg="#3498db",
            fg="white",
            padx=20,
            pady=10,
            command=self.draw_from_deck,
            state=tk.NORMAL
        )
        self.draw_deck_btn.pack(side=tk.LEFT, padx=10)
        
        self.draw_discard_btn = tk.Button(
            control_frame,
            text="Draw from Discard",
            font=("Arial", 12, "bold"),
            bg="#e74c3c",
            fg="white",
            padx=20,
            pady=10,
            command=self.draw_from_discard,
            state=tk.NORMAL
        )
        self.draw_discard_btn.pack(side=tk.LEFT, padx=10)
        
        self.discard_btn = tk.Button(
            control_frame,
            text="Discard Selected Card",
            font=("Arial", 12, "bold"),
            bg="#27ae60",
            fg="white",
            padx=20,
            pady=10,
            command=self.discard_card,
            state=tk.DISABLED
        )
        self.discard_btn.pack(side=tk.LEFT, padx=10)
        
        self.go_out_btn = tk.Button(
            control_frame,
            text="Go Out!",
            font=("Arial", 12, "bold"),
            bg="#f39c12",
            fg="white",
            padx=20,
            pady=10,
            command=self.go_out,
            state=tk.DISABLED
        )
        self.go_out_btn.pack(side=tk.LEFT, padx=10)
        
        self.new_round_btn = tk.Button(
            control_frame,
            text="Next Round",
            font=("Arial", 12, "bold"),
            bg="#9b59b6",
            fg="white",
            padx=20,
            pady=10,
            command=self.next_round,
            state=tk.DISABLED
        )
        self.new_round_btn.pack(side=tk.LEFT, padx=10)
    
    def start_new_game(self):
        """Start a new game"""
        self.game = FiveCrownsGame(num_players=1)
        self.game.start_round()
        self.update_display()
    
    def update_display(self):
        """Update the entire display"""
        # Update round and wild card info
        self.round_label.config(text=f"Round: {self.game.current_round}")
        wild_rank = self.game.get_wild_rank()
        rank_name = str(wild_rank) if wild_rank <= 10 else ["Jack", "Queen", "King"][wild_rank - 11]
        self.wild_label.config(text=f"Wild: {rank_name}s (Jokers always wild)")
        
        # Update score
        self.score_label.config(text=f"Score: {self.game.scores[0]}")
        
        # Update status
        if self.game.state == GameState.PLAYING:
            if self.game.has_drawn:
                self.status_label.config(text="Select a card to discard", fg="#2ecc71")
            else:
                self.status_label.config(text="Draw a card", fg="#3498db")
        elif self.game.state == GameState.GOING_OUT:
            self.status_label.config(text="You went out! Round ending...", fg="#f39c12")
        elif self.game.state == GameState.ROUND_OVER:
            self.status_label.config(text="Round over! Click Next Round", fg="#e74c3c")
        elif self.game.state == GameState.GAME_OVER:
            winner_score = self.game.scores[0]
            self.status_label.config(text=f"Game Over! Final Score: {winner_score}", fg="#9b59b6")
        
        # Update discard pile
        if self.game.discard_pile:
            top_card = self.game.discard_pile[-1]
            self.discard_label.config(text=str(top_card))
        else:
            self.discard_label.config(text="No cards")
        
        # Update draw pile count
        self.draw_count_label.config(text=f"Cards: {len(self.game.deck)}")
        
        # Update hand display
        self.update_hand_display()
        
        # Update button states
        self.update_button_states()
    
    def update_hand_display(self):
        """Update the player's hand display"""
        # Clear existing buttons
        for widget in self.hand_frame_inner.winfo_children():
            widget.destroy()
        self.card_buttons.clear()
        
        # Get player hand
        hand = self.game.hands.get(0, [])
        
        # Create card buttons
        for i, card in enumerate(hand):
            btn = CardButton(
                self.hand_frame_inner,
                card,
                command=lambda idx=i: self.select_card(idx)
            )
            btn.pack(side=tk.LEFT, padx=5, pady=5)
            self.card_buttons.append(btn)
            
            # Highlight if selected
            if i == self.selected_card_index:
                btn.config(relief=tk.SUNKEN, borderwidth=4)
        
        # Update canvas scroll region
        self.hand_frame_inner.update_idletasks()
        self.hand_canvas.config(scrollregion=self.hand_canvas.bbox("all"))
    
    def update_button_states(self):
        """Update button enabled/disabled states"""
        if self.game.state == GameState.PLAYING:
            self.draw_deck_btn.config(state=tk.NORMAL if not self.game.has_drawn else tk.DISABLED)
            self.draw_discard_btn.config(state=tk.NORMAL if not self.game.has_drawn and self.game.discard_pile else tk.DISABLED)
            self.discard_btn.config(state=tk.NORMAL if self.game.has_drawn and self.selected_card_index is not None else tk.DISABLED)
            self.go_out_btn.config(state=tk.NORMAL if self.game.can_go_out else tk.DISABLED)
            self.new_round_btn.config(state=tk.DISABLED)
        elif self.game.state == GameState.ROUND_OVER:
            self.draw_deck_btn.config(state=tk.DISABLED)
            self.draw_discard_btn.config(state=tk.DISABLED)
            self.discard_btn.config(state=tk.DISABLED)
            self.go_out_btn.config(state=tk.DISABLED)
            self.new_round_btn.config(state=tk.NORMAL)
        elif self.game.state == GameState.GAME_OVER:
            self.draw_deck_btn.config(state=tk.DISABLED)
            self.draw_discard_btn.config(state=tk.DISABLED)
            self.discard_btn.config(state=tk.DISABLED)
            self.go_out_btn.config(state=tk.DISABLED)
            self.new_round_btn.config(state=tk.DISABLED)
        else:
            self.draw_deck_btn.config(state=tk.DISABLED)
            self.draw_discard_btn.config(state=tk.DISABLED)
            self.discard_btn.config(state=tk.DISABLED)
            self.go_out_btn.config(state=tk.DISABLED)
            self.new_round_btn.config(state=tk.DISABLED)
    
    def select_card(self, index: int):
        """Select a card from hand"""
        if self.game.has_drawn and self.game.state == GameState.PLAYING:
            self.selected_card_index = index
            self.update_hand_display()
            self.update_button_states()
    
    def draw_from_deck(self):
        """Draw card from deck"""
        if self.game.draw_from_deck(0):
            self.selected_card_index = None
            self.update_display()
        else:
            messagebox.showwarning("Invalid Move", "Cannot draw from deck right now.")
    
    def draw_from_discard(self):
        """Draw card from discard pile"""
        if self.game.draw_from_discard(0):
            self.selected_card_index = None
            self.update_display()
        else:
            messagebox.showwarning("Invalid Move", "Cannot draw from discard pile right now.")
    
    def discard_card(self):
        """Discard selected card"""
        if self.selected_card_index is None:
            messagebox.showwarning("No Selection", "Please select a card to discard.")
            return
        
        if self.game.discard(0, self.selected_card_index):
            self.selected_card_index = None
            self.update_display()
        else:
            messagebox.showwarning("Invalid Move", "Cannot discard this card right now.")
    
    def go_out(self):
        """Player goes out"""
        if self.game.go_out(0):
            messagebox.showinfo("Going Out!", "You went out! Round ending...")
            # End round after going out
            self.game.end_round()
            self.update_display()
            
            if self.game.state == GameState.GAME_OVER:
                messagebox.showinfo("Game Over!", 
                                   f"Game Complete!\nYour Final Score: {self.game.scores[0]}\n"
                                   f"Lower is better!")
        else:
            messagebox.showwarning("Cannot Go Out", "You cannot go out with your current hand.")
    
    def next_round(self):
        """Start next round"""
        if self.game.state == GameState.ROUND_OVER:
            self.game.start_round()
            self.selected_card_index = None
            self.update_display()
        elif self.game.state == GameState.GAME_OVER:
            # Start new game
            response = messagebox.askyesno("New Game", "Start a new game?")
            if response:
                self.start_new_game()


def main():
    """Main entry point for GUI"""
    root = tk.Tk()
    app = FiveCrownsGUI(root)
    root.mainloop()


if __name__ == "__main__":
    main()
