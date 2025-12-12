import random
import pandas as pd
# Simulations
initial_bankroll = 100   #starting money
initial_bet = 1          #starting bet amount of money
table_limit = 500        #maximum bet allowed at the table
rounds_per_session = 1000
num_sessions = 5         #independent simulation sessions
results = []
for session in range(num_sessions):
    bankroll = initial_bankroll
    current_bet = initial_bet
    max_bet_reached = current_bet
    total_wins = 0
    total_losses = 0
    
    for _ in range(rounds_per_session):
        # Simulate European Roulette spin (0-36)
        spin = random.randint(0, 36)
        win = spin != 0 and spin % 2 == 0  #picking red = even numbers (except 0)
        if win:
            bankroll += current_bet
            total_wins += 1
            current_bet = initial_bet  #reset bet after win
        else:
            bankroll -= current_bet
            total_losses += 1
            current_bet *= 2  #double the bet if lose
            if current_bet > table_limit:
                current_bet = table_limit
        
        if current_bet > max_bet_reached:
            max_bet_reached = current_bet
    #record session results
    results.append({
        "Session": session + 1,
        "Starting Bankroll (€)": initial_bankroll,
        "Ending Bankroll (€)": bankroll,
        "Max Bet Reached (€)": max_bet_reached,
        "Total Wins": total_wins,
        "Total Losses": total_losses
    })
#convert to dataframe using pandas
df = pd.DataFrame(results)
print(df)
