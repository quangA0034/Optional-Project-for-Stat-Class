import matplotlib.pyplot as plt

#datasets taken from simulations.py results
sessions = [1, 2, 3, 4, 5]
ending_bankroll = [583, -573, -446, -3462, -2461]
max_bet = [500, 500, 500, 500, 500]
plt.figure(figsize=(10,6))
plt.bar(sessions, ending_bankroll, width=0.4, label='Ending Bankroll (€)', color='skyblue', align='center')
plt.plot(sessions, max_bet, marker='o', color='red', linewidth=2, label='Max Bet Reached (€)')
plt.title('Martingale Strategy: Short-term Gains vs Long-term Risk')
plt.xlabel('Simulation Session')
plt.ylabel('Amount (€)')
plt.xticks(sessions)
plt.legend()
plt.grid(axis='y', linestyle='--', alpha=0.7)
plt.tight_layout()

plt.show()
