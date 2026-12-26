from snake_env import SnakeEnv
from agent import Agent
from numpy import mean

env = SnakeEnv()
agent = Agent()
#Keeps the snake size after each match:
sizes = []

#Runs 1000 matches:
for i in range(1000):
    #Start a new match:
    env.reset()
    alive = True
    #Every loop is one move:
    while alive:
        #What it sees before acting:
        state = env.get_state()
        #What it decides to do:
        action = agent.choose_action(state)
        #Make a move and returns if it's alive and the reward:
        alive, reward = env.step(action)
        #What it sees after making a move:
        next_state = env.get_state()
        #Updates this action's grade based on what happened:
        agent.learn(state, action, reward, next_state, alive)
    #Adds the snake size after the match:
    sizes.append(len(env.body))
    #Mean of 100 matches ("+ 1"  because it starts at 0):
    if (i + 1) % 100 == 0:
        print(f'Mean {(i + 1) // 100}: ', mean(sizes))
        #Clear the list so it calculates only the last 100 matches mean:
        sizes.clear()

#Demonstration part:
#AI uses only what it learned, no random actions:
agent.epsilon = 0
#Shows 5 matches:
for i in range(5):
    env.reset()
    alive = True
    #Steps counter to avoid infinite loops:
    steps = 0
    while alive:
        steps += 1
        #Show the frame:
        env.render()
        state = env.get_state()
        action = agent.choose_action(state)
        alive, reward = env.step(action)
        #Stops if the AI takes 1000 actions:
        if steps == 1000:
            break
    sizes.append(len(env.body))
    print(len(env.body))
