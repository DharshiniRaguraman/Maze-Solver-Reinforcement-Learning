# 🧩Maze-Solver-Reinforcement-Learning

## 📌 Project Overview
This project demonstrates how Q-Learning, a Reinforcement Learning algorithm, can be used to train an intelligent agent to solve a maze. The agent learns the optimal path from the starting position to the destination through trial and error by maximizing cumulative rewards while avoiding obstacles.

## 🚀 Features
#### ✅ Maze navigation using Q-Learning
#### ✅ Interactive visualization using Pygame
#### ✅ Reward and punishment mechanism
#### ✅ Epsilon-Greedy action selection
#### ✅ Q-Table learning and updates
#### ✅ Real-time agent movement
#### ✅ Episode-based training


## 🛠️ Technologies Used
#### • Python 3.13
#### • Pygame
#### • NumPy

## 📂 Project Structure

    Maze-Solver-Reinforcement-Learning/
    │
    ├── mazesolverreinforcementlearning.py
    ├── README.md
    └── requirements.txt (optional)

## ⚙️ How It Works
#### 1.The maze environment is initialized.
#### 2.The agent starts from the predefined start position.
#### 3.The agent selects actions using the Epsilon-Greedy strategy.
#### 4.Rewards are assigned based on the action:
      • Moving to a valid cell → Small negative reward (-1)
      • Hitting a wall → Penalty (-10)
#### 5.The Q-table is updated using the Q-Learning equation.
#### 6.The process repeats until the agent reaches the goal or exceeds the iteration limit

## 🧠 Q-Learning Formula
Q(s,a)=Q(s,a)+α[R+γmaxQ(s′,a′)−Q(s,a)]

Where:

#### α (Alpha) = Learning Rate
#### γ (Gamma) = Discount Factor
#### ε (Epsilon) = Exploration Rate

## 🎯 Reward System
    Action	                      Reward
    
    Valid Move	                   -1
    Hits Wall	                   -10
    Reaches Goal	               Episode Ends

## ▶️ Installation

#### Clone the repository:
#### git clone https://github.com/yourusername/Maze-Solver-Reinforcement-Learning.git

#### Move into the project folder:
    #### cd Maze-Solver-Reinforcement-Learning

Install dependencies:

    pip install pygame 
    pip install numpy

Run the project:

    python mazesolverreinforcementlearning.py

## 📸 Output
#### The application displays:
#### • Maze Environment
#### • Agent Movement
#### • Start Position
#### • Goal Position
#### • The agent gradually learns the optimal path after multiple episodes.


## 📖 Learning Outcomes
#### Through this project, I gained practical experience in:
#### • Reinforcement Learning concepts
#### • Q-Learning Algorithm
#### • Markov Decision Process (MDP)
#### • Exploration vs Exploitation
#### • Reward-based learning
#### • Python Game Development using Pygame
#### • NumPy for Q-Table implementation


## 👩‍💻 Author
### Dharshini
#### If you found this project helpful, feel free to ⭐ the repository and share your feedback!
