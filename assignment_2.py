import numpy as np
import pandas as pd
import matplotlib.pyplot as plt

# Bond Pricing Function
def bond_price(face, coupon_rate, years, yield_rate, frequency=1):
    coupon = face * coupon_rate / frequency
    periods = int(years * frequency)
    pv_coupons = sum([coupon / (1 + yield_rate / frequency) ** (t+1) for t in range(periods)])
    pv_face = face / (1 + yield_rate / frequency) ** periods
    return pv_coupons + pv_face

# Macaulay Duration Function
def macaulay_duration(face, coupon_rate, years, yield_rate, frequency=1):
    coupon = face * coupon_rate / frequency
    periods = int(years * frequency)
    discounted_times = [(t+1) * coupon / (1 + yield_rate / frequency) ** (t+1) for t in range(periods)]
    discounted_face = periods * face / (1 + yield_rate / frequency) ** periods
    pv_total = sum([coupon / (1 + yield_rate / frequency) ** (t+1) for t in range(periods)]) + face / (1 + yield_rate / frequency) ** periods
    return (sum(discounted_times) + discounted_face) / pv_total / frequency

# Convexity Function
def bond_convexity(face, coupon_rate, years, yield_rate, frequency=1):
    coupon = face * coupon_rate / frequency
    periods = int(years * frequency)
    convexity_sum = sum([coupon * (t+1) * (t+2) / (1 + yield_rate / frequency) ** (t+2) for t in range(periods)])
    convexity_face = face * periods * (periods + 1) / (1 + yield_rate / frequency) ** (periods + 2)
    pv_total = sum([coupon / (1 + yield_rate / frequency) ** (t+1) for t in range(periods)]) + face / (1 + yield_rate / frequency) ** periods
    return (convexity_sum + convexity_face) / (pv_total * frequency**2)

# Parameters
face = 1000
years = 5
coupon_structures = [(0.05, 1), (0.06, 2), (0.0, 1)]  # (coupon_rate, frequency)
yields = np.linspace(0.01, 0.10, 30)

results = []
for coupon_rate, frequency in coupon_structures:
    prices = [bond_price(face, coupon_rate, years, y, frequency) for y in yields]
    durations = [macaulay_duration(face, coupon_rate, years, y, frequency) for y in yields]
    convexities = [bond_convexity(face, coupon_rate, years, y, frequency) for y in yields]
    label = f'Coupon={coupon_rate*100:.0f}%, Freq={frequency}'
    plt.plot(yields, prices, label=label)
    # Store results for further analysis if needed
    for y, price, dur, conv in zip(yields, prices, durations, convexities):
        results.append({'coupon_rate': coupon_rate, 'frequency': frequency,
                        'yield': y, 'price': price, 'duration': dur, 'convexity': conv})

plt.xlabel('Yield')
plt.ylabel('Bond Price')
plt.title('Bond Price vs. Yield (with Duration-Convexity Impact)')
plt.legend()
plt.show()

# Save results to CSV for additional analysis
bond_df = pd.DataFrame(results)
bond_df.to_csv('bond_analysis2.csv', index=False)
