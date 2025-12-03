# F1 Championship Monte Carlo Simulator

This project simulates the outcome of the current Formula 1 Drivers' Championship
using Monte Carlo methods with driver performance ratings as probability weights.

The simulator:

- Pulls real-time standings from the public API at https://f1api.dev
- Uses weighted random sampling to generate race results
- Models FIA Grand Prix and Sprint points systems
- Runs thousands (or millions) of season simulations
- Estimates the probability of each driver winning the championship

---

## Features

- **Real-world data** — pulls latest standings automatically  
- **Driver strength ratings** — based on EA F1 25 driver stats  
- **Weighted race simulation** — better drivers are more likely to win  
- **Monte Carlo engine** — configurable iteration count 

---

## Installation

```bash
git clone https://github.com/csmeby/f1-monte-carlo.git
cd f1-monte-carlo
python f1.py
```

## Variables to Modify
```bash
Line 181: n_races_left      ### Number of Grands Prix remaining
Line 182: n_sprints_left    ### Number of Sprint Races remaining
Line 183: n_sims            ### Number of Monte Carlo simulations to run
```

## Example Output (following the Qatar 2025 Grand Prix)
```python
Over 10000 simulations, here are the odds of each driver winning the championship:

Norris: 82.06% (8206 wins)
Verstappen: 14.24% (1424 wins)
Piastri: 6.62% (662 wins)
Russell: 0.00% (0 wins)
Leclerc: 0.00% (0 wins)
Hamilton: 0.00% (0 wins)
Kimi Antonelli: 0.00% (0 wins)
Albon: 0.00% (0 wins)
Sainz: 0.00% (0 wins)
Hadjar: 0.00% (0 wins)
Hulkenberg: 0.00% (0 wins)
Alonso: 0.00% (0 wins)
Bearman: 0.00% (0 wins)
Lawson: 0.00% (0 wins)
Tsunoda: 0.00% (0 wins)
Ocon: 0.00% (0 wins)
Stroll: 0.00% (0 wins)
Gasly: 0.00% (0 wins)
Bortoleto: 0.00% (0 wins)
Colapinto: 0.00% (0 wins)
Doohan: 0.00% (0 wins)
```