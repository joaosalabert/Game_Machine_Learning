# Snake AI with Q-Learning
A Snake game made with pygame and an AI that learns to play it by itself. Nobody tells the snake how to reach the food: it learns by trial and error, using Q-learning.


<img width="400" height="400" alt="snake_demo" src="https://github.com/user-attachments/assets/7f87dab7-9b08-48e4-bf9c-e804d5aec984" />


## How it works
At each move, the agent looks at the game, chooses an action and receives a reward. It keeps a table (Q-table) with a grade for each action in each situation, and updates these grades after every move.

- **State:** 11 true/false values: danger (straight, left, right), current direction and food position
- **Actions:** go straight, turn left or turn right
- **Rewards:** +1 for eating, -1 for dying

During training, 10% of the moves are random, so the snake can discover new strategies.

## Results
Average snake size during 1000 training matches:

| Matches | Average size |
|---|---|
| 1-100 | 1.04 |
| 101-200 | 4.54 |
| 401-500 | 7.99 |
| 901-1000 | 10.45 |

After training, with no random moves, it reached sizes 42, 41, 15, 10 and 48 in 5 matches.

## Project structure
- `snake.py`: the game, playable by a person
- `snake_env.py`: the game adapted for the AI
- `agent.py`: the Q-learning agent
- `train.py`: trains the agent and shows 5 matches

## How to run
```
pip install pygame-ce numpy
python train.py
```

To play it yourself, run `python snake.py`.

## Limitations 
The snake only sees danger one step ahead, so it can get trapped by its own body or go around in circles.
