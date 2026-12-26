from random import randint, random

class Agent:
    def __init__(self):
        #Keep 3 grades for each state:
        self.q_table = {}
        #Acts by chance 10% of moves to discover new things:
        self.epsilon = 0.1
        #Learning speed:
        self.alpha = 0.1
        #How much the future matters:
        self.gamma = 0.9

    def choose_action(self, state):
        #If it's a new situation, starts with grades as 0:
        if state not in self.q_table:
            self.q_table[state] = [0, 0, 0]
        #Randomly choose a number between 0 and 1, 10% of the time, explores with a random action:
        if random() < self.epsilon:
            return randint(0, 2)
        else:
            q_values = self.q_table[state]
            #Greatest action grade:
            best = max(q_values)
            #Gets the greatest grade index:
            ind = q_values.index(best)
            return ind

    def learn(self, state, action, reward, next_state, alive):
        #Guarantees that the next state has grades too:
        if next_state not in self.q_table:
            self.q_table[next_state] = [0, 0, 0]
        if alive:
            q_values = self.q_table[next_state]
            best = max(q_values)
            #Target is the reward plus 90% of the next state's best grade:
            target = reward + self.gamma * best
        else:
            #If it's dead, there is no future, so the target is just the reward:
            target = reward
        #Moves the grade 10% towards the target:
        self.q_table[state][action] += self.alpha * (target - self.q_table[state][action])