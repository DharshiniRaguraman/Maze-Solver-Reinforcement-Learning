import pygame 
import random
import numpy as np

WIDTH, HEIGHT = 600,600
CELL_SIZE = 60
GRID_WIDTH, GRID_HEIGHT = 10,10
FPS = 60
ITERATION_LIMIT = 500
WHITE = (255,255,255)
BLACK = (0,0,0)
GREEN = (0,255,0)
RED = (255,0,0)
BLUE = (0,0,255)
YELLOW = (255,255,0)
ACTIONS = [(0,-1), (0,1), (-1,0), (1,0)]
ALPHA = 0.1
GAMA = 0.9
EPSILON = 0.1
maze_structure = [
    (1, 1, 1, 1, 1, 1, 1, 1, 1, 1),
    (1, 0, 0, 0, 1, 0, 0, 0, 0, 1),
    (1, 0, 1, 0, 1, 0, 1, 1, 0, 1),
    (1, 0, 1, 0, 1, 0, 1, 0, 0, 1),
    (1, 0, 1, 0, 0, 0, 1, 1, 0, 1),
    (1, 0, 1, 1, 1, 0, 0, 0, 0, 1),
    (1, 0, 0, 0, 1, 1, 1, 0, 1, 1),
    (1, 1, 1, 0, 0, 0, 0, 0, 1, 1),
    (1, 0, 0, 0, 1, 1, 1, 0, 0, 1),
    (1, 1, 1, 1, 1, 1, 1, 1, 2, 1)    
]
pygame.init()
screen = pygame.display.set_mode((WIDTH, HEIGHT))
pygame.display.set_caption("Maze with Q-Learning")
clock = pygame.time.Clock()
class Maze:
    def __init__(self,structure):
        self.structure = structure
        self.start = (1,1)
        self.finish = (8,9)
    def draw(self):
        for y in range(GRID_HEIGHT):
            for x in range(GRID_WIDTH):
                color = WHITE if self.structure[y][x] == 1 else BLACK
                if self.structure[y][x] == 2:
                    color = RED
                pygame.draw.rect(screen, color, (x * CELL_SIZE, y * CELL_SIZE, CELL_SIZE, CELL_SIZE))
            pygame.draw.rect(screen, GREEN, (self.start[0] * CELL_SIZE, self.start[1] * CELL_SIZE, CELL_SIZE, CELL_SIZE))

class Agent:
    def __init__(self,maze):
        self.maze = maze
        self.position = maze.start
        self.q_table = np.zeros((GRID_HEIGHT, GRID_WIDTH, len(ACTIONS)))
        self.episode_count = 0
        self.reward = 0
        self.punishment = 0
    def reset(self):
        self.position = self.maze.start
        self.reward = 0
        self.punishment = 0
        self.episode_count += 1
    def move(self, action):
        x,y = self.position
        dx, dy = ACTIONS[action]
        nx, ny = x + dx, y + dy
        if 0 <= nx < GRID_WIDTH and 0 <= ny < GRID_HEIGHT and self.maze.structure[ny][nx] != 1:
            self.position = (nx,ny)
            self.reward -= 1
            return self.reward
        else: 
           self.punishment -= 10
           return self.punishment
    def get_state(self):
        return self.position
    def choose_action(self, epsilon):
        if random.random() < epsilon:
            return random.choice(range(len(ACTIONS)))
        state = self.get_state()
        return np.argmax(self.q_table[state[1], state[0]])
    def learn(self, old_state, action, reward, new_state):
        old_q_value = self.q_table[old_state[1], old_state[0], action]
        future_q_value = np.max(self.q_table[new_state[1], new_state[0]])
        self.q_table[old_state[1], old_state[0], action] = old_q_value + ALPHA *(reward + GAMA * future_q_value - old_q_value)

def game_loop():
    maze = Maze(maze_structure)
    agent = Agent(maze)
    running = True
    while running:
        screen.fill(BLACK)
        maze.draw()
        reward = 0
        agent.reset()
        episode_iterations = 0
        while agent.position != maze.finish and episode_iterations < ITERATION_LIMIT:
            old_state = agent.get_state()
            action = agent.choose_action(EPSILON)
            reward = agent.move(action)
            new_state = agent.get_state()
            agent.learn(old_state, action, reward, new_state)
            pygame.draw.circle(screen, YELLOW, (agent.position[0] * CELL_SIZE + CELL_SIZE // 2,
                                                agent.position[1] * CELL_SIZE + CELL_SIZE // 2), CELL_SIZE//4)
            font = pygame.font.SysFont("Arial", 18)
            reward_text = font.render(f"Reward: {agent.reward}", True, WHITE)
            punishment_text = font.render(f"Punishment: {agent.punishment}", True, WHITE)
            screen.blit(reward_text, (10, HEIGHT-40))
            screen.blit(punishment_text, (10, HEIGHT-20))
            pygame.display.update()
            clock.tick(FPS)
            episode_iterations += 1
            if reward == -100:
                break
        if agent.position == maze.finish:
            print(f"Episode {agent.episode_count}: Agent reached the finish line!")
            pygame.time.wait(1000)
            for event in pygame.event.get():
                if event.type == pygame.QUIT:
                    running = False
    pygame.quit()

if __name__ == "__main__":
    game_loop()
                