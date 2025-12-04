import gym
from gym import spaces as spaces
import numpy as np
import pandas as pd

class BeamDesignEnv(gym.Env):
    def __init__(self):
        super(BeamDesignEnv, self).__init__()
        #Define action and observation space
        self.action_space = spaces.Discrete(3) #Actions: 0 0 - add-bar 1= removebar, 2= adjust spacing
        self.observation_space = spaces.Box(
            low = np.array([200, 400, 2, 20]), #Min values of beam widh, beam depth , number of bars , spacing
            high = np.array([500, 800, 8, 200]), #Max values
            dtype=np.float32
        )
        #initialize state
        self.state = np.array([300, 500, 4, 50], dtype=np.float32)
        self.target_spacing = 60
    def step(self, action):
        beam_width, beam_depth, number_of_bars, spacing = self.state

        #Apply action
        if action == 0: #Add bar
            number_of_bars += 1
        elif action == 1:
            number_of_bars -= 1 #remve bar
        elif action == 2:
            spacing += 10 #Adjust spacing increase by 10mm

        #Ensure values stay wthin bounds
        number_of_bars = np.clip(number_of_bars,2, 8)
        spacing = np.clip(spacing, 20, 200)

        #Update state
        self.state = np.array([beam_width, beam_depth, number_of_bars, spacing], dtype=np.float32)
    def reset(self):
        #Reset to initial state
        self.state = np.array([300, 500, 4, 50], dtype =np.float32) 
        return self.state
    def render(self, mode='human'):
        print(f'State : Beam width = {self.state[0]}, Beam Depth={self.state[1]}, Bars ={self.state[2]}, spacing={self.state[3]}')

#Now we train a RL algorithm
from stable_baselines3 import PPO
from stable_baselines3.common.env_util import make_vec_env

#Create the environment
env = BeamDesignEnv

#Wrap it for vectorized environments (optional)
env = make_vec_env(lambda: env, n_envs=1)

#Initialize the ppo agent
model = PPO('MlpPolicy', env, verbose=1)
#Train the agent
model.learn(total_timesteps=10000)
#Save the model
model.save('beam_design_ppo')

#Test the trained model
obs = env.reset()
for _ in range(100):
    action, _states = model.predict(obs)
    obs.rewards, dones, info = env.step(action)
    env.render()
    if dones:
        print("Design complete")
        break

