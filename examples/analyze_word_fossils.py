from src.fossil_analysis import calculate_extinction_prob

# Frequency history of terms
thee_freq = [0.1, 0.05, 0.01, 0.001, 0.0001]
ai_freq = [0.0001, 0.001, 0.05, 0.2, 0.8]

thee_extinction = calculate_extinction_prob(thee_freq)
ai_extinction = calculate_extinction_prob(ai_freq)

print("Extinction Probability of 'thee':", round(thee_extinction, 4))
print("Extinction Probability of 'AI':", round(ai_extinction, 4))
