#Sources: (Examples have been looked at. No code has been taken.)
#https://www.geeksforgeeks.org/war-card-game-in-python/
#https://www.mustafaaferin.com/python-ile-basit-bir-kart-oyunu-gelistirme-rehberi-adim-adim-kodlama.html
#https://www.geeksforgeeks.org/python-tkinter-tutorial/
#https://www.geeksforgeeks.org/python-tkinter-optionmenu-widget/
#https://www.geeksforgeeks.org/python-tkinter-messagebox/

# Go Fish - First to Empty Hand Wins
# This is a simple implementation of the Go Fish card game using Python and Tkinter.
# The game is played between two players, where the goal is to collect pairs of cards.  

import tkinter as tk
from tkinter import messagebox
import random
from time import sleep

RANKS = ['2', '3', '4', '5', '6', '7', '8', '9', '10', 'J', 'Q', 'K', 'A']
SUITS = ['♠', '♣', '♡', '♢']

RANK_EMOJIS = {(rank, suit): f"{rank}{suit}" for rank in RANKS for suit in SUITS}
HIDDEN_CARD = "🂠"

class GoFishGame:
    def __init__(self, root):
        self.root = root
        self.root.title("Go Fish - First to Empty Hand Wins")
        self.deck = [(rank, suit) for rank in RANKS for suit in SUITS]
        random.shuffle(self.deck)
        self.player1_hand = self.deck[:7]
        self.player2_hand = self.deck[7:14]
        self.deck = self.deck[14:]
        self.player1_pairs = 0
        self.player2_pairs = 0
        self.current_player = 1
        self.game_over = False
        self.setup_gui()
        self.check_pairs(self.player1_hand, 1)
        self.check_pairs(self.player2_hand, 2)
        
    def check_pairs(self, hand, player):
        rank_count = {}
        for card in hand:
            rank = card[0]
            rank_count[rank] = rank_count.get(rank, 0) + 1
        pairs_found = False
        for rank, count in rank_count.items():
            while count >= 2:
                cards_to_remove = [card for card in hand if card[0] == rank][:2]
                for card in cards_to_remove:
                    hand.remove(card)
                if player == 1:
                    self.player1_pairs += 1
                else:
                    self.player2_pairs += 1
                pairs_found = True
                rank_count[rank] -= 2
                count -= 2
        self.update_display()
        if not hand and not self.game_over:
            self.game_over = True
            winner_message = f"Player {player} has no cards left!\n\nPlayer 1 pairs: {self.player1_pairs}\nPlayer 2 pairs: {self.player2_pairs}\n\nPlayer {player} WINS!"
            messagebox.showinfo("Game Over", winner_message)
            self.root.quit()
        return pairs_found
    
    def setup_gui(self):
        self.p1_frame = tk.Frame(self.root)
        self.p1_frame.pack(pady=10)
        self.p1_label = tk.Label(self.p1_frame, text="Player 1's Hand:", font=("Arial", 12, "bold"), fg="blue")
        self.p1_label.pack()
        self.p1_cards_frame = tk.Frame(self.p1_frame)
        self.p1_cards_frame.pack()
        self.p1_pairs_label = tk.Label(self.p1_frame, text=f"Player 1's Pairs: {self.player1_pairs}", font=("Arial", 10))
        self.p1_pairs_label.pack()
        self.p2_frame = tk.Frame(self.root)
        self.p2_frame.pack(pady=10)
        self.p2_label = tk.Label(self.p2_frame, text="Player 2's Hand:", font=("Arial", 12, "bold"), fg="gray")
        self.p2_label.pack()
        self.p2_cards_frame = tk.Frame(self.p2_frame)
        self.p2_cards_frame.pack()
        self.p2_pairs_label = tk.Label(self.p2_frame, text=f"Player 2's Pairs: {self.player2_pairs}", font=("Arial", 10))
        self.p2_pairs_label.pack()
        self.status_frame = tk.Frame(self.root)
        self.status_frame.pack(pady=10)
        self.status_label = tk.Label(self.status_frame, text=f"Player {self.current_player}'s turn - select a rank to ask for", font=("Arial", 12, "bold"), fg="blue")
        self.status_label.pack()
        self.ask_frame = tk.Frame(self.root)
        self.ask_frame.pack(pady=5)
        tk.Label(self.ask_frame, text="Ask for:", font=("Arial", 10)).pack(side=tk.LEFT)
        self.available_ranks = list(set(card[0] for card in (self.player1_hand if self.current_player == 1 else self.player2_hand)))
        self.rank_var = tk.StringVar(self.root)
        if self.available_ranks:
            self.rank_var.set(self.available_ranks[0])
        self.rank_menu = tk.OptionMenu(self.ask_frame, self.rank_var, *self.available_ranks)
        self.rank_menu.pack(side=tk.LEFT, padx=5)
        self.ask_button = tk.Button(self.ask_frame, text="Ask", command=self.ask_for_card)
        self.ask_button.pack(side=tk.LEFT, padx=5)
        self.show_opponent_button = tk.Button(self.root, text="Show Opponent's Cards", command=self.show_opponent_cards)
        self.show_opponent_button.pack(pady=5)
        self.update_display()
    
    def update_display(self):
        if self.current_player == 1:
            self.p1_label.config(fg="blue")
            self.p2_label.config(fg="gray")
        else:
            self.p1_label.config(fg="gray")
            self.p2_label.config(fg="blue")
        for widget in self.p1_cards_frame.winfo_children():
            widget.destroy()
        hand = self.player1_hand if self.current_player == 1 else [HIDDEN_CARD] * len(self.player1_hand)
        for card in hand:
            display_text = RANK_EMOJIS[card] if isinstance(card, tuple) and card in RANK_EMOJIS else card
            btn = tk.Button(self.p1_cards_frame, text=display_text, font=("Arial", 12), command=lambda c=card: self.set_rank(c))
            btn.pack(side=tk.LEFT, padx=2)
        self.p1_pairs_label.config(text=f"Player 1's Pairs: {self.player1_pairs}")
        for widget in self.p2_cards_frame.winfo_children():
            widget.destroy()
        hand = self.player2_hand if self.current_player == 2 else [HIDDEN_CARD] * len(self.player2_hand)
        for card in hand:
            display_text = RANK_EMOJIS[card] if isinstance(card, tuple) and card in RANK_EMOJIS else card
            btn = tk.Button(self.p2_cards_frame, text=display_text, font=("Arial", 12), command=lambda c=card: self.set_rank(c))
            btn.pack(side=tk.LEFT, padx=2)
        self.p2_pairs_label.config(text=f"Player 2's Pairs: {self.player2_pairs}")
        self.available_ranks = list(set(card[0] for card in (self.player1_hand if self.current_player == 1 else self.player2_hand)))
        if not self.available_ranks and not self.game_over:
            self.game_over = True
            winner_message = f"Player {self.current_player} has no cards left!\n\nPlayer 1 pairs: {self.player1_pairs}\nPlayer 2 pairs: {self.player2_pairs}\n\nPlayer {self.current_player} WINS!"
            messagebox.showinfo("Game Over", winner_message)
            self.root.quit()
            return
        for widget in self.ask_frame.winfo_children():
            if isinstance(widget, tk.OptionMenu):
                widget.destroy()
        self.rank_var = tk.StringVar(self.root)
        self.rank_var.set(self.available_ranks[0])
        self.rank_menu = tk.OptionMenu(self.ask_frame, self.rank_var, *self.available_ranks)
        self.rank_menu.pack(side=tk.LEFT, padx=5, before=self.ask_button)
        if not self.game_over:
            self.status_label.config(text=f"Player {self.current_player}'s turn - select a rank to ask for")
    
    def set_rank(self, card):
        rank = card[0] if isinstance(card, tuple) else card
        if (self.current_player == 1 and rank in [c[0] for c in self.player1_hand]) or (self.current_player == 2 and rank in [c[0] for c in self.player2_hand]):
            self.rank_var.set(rank)
    
    def ask_for_card(self):
        if self.game_over:
            return
        requested_rank = self.rank_var.get()
        opponent_hand = self.player2_hand if self.current_player == 1 else self.player1_hand
        current_hand = self.player1_hand if self.current_player == 1 else self.player2_hand
        matching_cards = [card for card in opponent_hand if card[0] == requested_rank]
        if matching_cards:
            for card in matching_cards:
                opponent_hand.remove(card)
                current_hand.append(card)
            got_another_turn = self.check_pairs(current_hand, self.current_player)
            if not got_another_turn:
                self.switch_turn()
        else:
            if self.deck:
                drawn_card = self.deck.pop(0)
                current_hand.append(drawn_card)
                got_another_turn = False
                if drawn_card[0] == requested_rank:
                    got_another_turn = self.check_pairs(current_hand, self.current_player)
                else:
                    got_another_turn = self.check_pairs(current_hand, self.current_player)
                if not got_another_turn:
                    self.switch_turn()
            else:
                self.switch_turn()
        self.update_display()
    
    def switch_turn(self):
        self.current_player = 2 if self.current_player == 1 else 1
    
    def show_opponent_cards(self):
        if self.game_over:
            return
        self.update_display()
        opponent_hand = self.player2_hand if self.current_player == 1 else self.player1_hand
        temp_frame = self.p2_cards_frame if self.current_player == 1 else self.p1_cards_frame
        for widget in temp_frame.winfo_children():
            widget.destroy()
        for card in opponent_hand:
            btn = tk.Button(temp_frame, text=RANK_EMOJIS[card], font=("Arial", 12))
            btn.pack(side=tk.LEFT, padx=2)
        self.root.update()
        self.root.after(3000, self.update_display)

if __name__ == "__main__":
    root = tk.Tk()
    game = GoFishGame(root)
    root.mainloop()