import numpy as np

def calculate_extinction_prob(frequencies: list) -> float:
    # frequencies: list of floats over time intervals
    if not frequencies:
        return 1.0
    # Simple linear survival model
    gradient = np.gradient(frequencies)
    mean_gradient = np.mean(gradient)
    if mean_gradient >= 0:
        return 0.0
    return min(1.0, abs(mean_gradient) / (frequencies[-1] + 1e-5))
