import pandas as pd 
import numpy as np
import matplotlib.pyplot as plt
import matplotlib.axes as ax 
from matplotlib.animation import FuncAnimation
import math

url = 'https://media.geeksforgeeks.org/wp-content/uploads/20240320114716/data_for_lr.csv'
data = pd.read_csv(url)

#dropping the missing values
data = data.dropna()

#training datasets and labels 
train_input = np.array(data.x[0:500]).reshape(500, 1)
train_output = np.array(data.y[0:500]).reshape(500, 1)

#valid datasets and labels 
test_input = np.array(data.x[500:700]).reshape(199, 1)
test_output = np.array(data.y[500:700]).reshape(199, 1)

#Building the linear regression model
class Linear_Regression:
    def __init__(self):
        self.parameters = {}
    
    def forward_propagation(self, train_input):
        m = self.parameters['m']
        c = self.parameters['c']
        predictions = np.multiply(m, train_input) + c
        return predictions
    def cost_function(self, predictions, train_output):
        cost = np.mean((train_output - predictions) ** 2)
        return cost
    def backward_propagation(self, train_input, train_output, predictions):
        derivatives = {}
        df = (predictions - train_output)
        dm = 2 * np.mean(np.multiply(train_input, df))
        dc = 2 * np.mean(df)
        derivatives['dm'] = dm
        derivatives['dc'] = dc
        return derivatives 
    
    def update_parameters(self, derivatives, learning_rate):
        self.parameters['m'] = self.parameters['m'] - learning_rate * derivatives['dm']
        self.parameters['c'] = self.parameters['c'] - learning_rate * derivatives['dc']

    def train(self, train_input, train_output, learning_rate, iters):

        #initialise random parameters 
        self.parameters['m'] = np.random.uniform(0, 1) * -1
        self.parameters['c'] = np.random.uniform(0, 1) * -1 

        #initialise loss 
        self.loss = []

        #initialise figure and axis for animation 
        fig, ax = plt.subplots()
        x_vals = np.linspace(min(train_input),max(train_input), 100)  
        line = ax.plot(x_vals, self.parameters['m'] * x_vals + self.parameters['c'], 
                       color ='red', label = 'Regression Line')
        ax.scatter(train_input, train_output, marker='o',color ='green', 
                   label = "Training Data" )
        #set Y-axis limits to exclude negative values 
        ax.set_ylim(0, max(train_output) + 1)

        def update(frame):
            #Forward propagation
            predictions = self.forward_propagation(train_input)

            #cost function
            cost = self.cost_function(predictions, train_output)

            #Back propagation
            derivatives = self.backward_propagation(train_input, train_output, predictions)

            #update parameters 
            self.update_parameters(derivatives, learning_rate)
            #update the regression line 
            line.set_ydata(self.parameters['m']* x_vals + self.parameters['c'])

            #Append loss and print 
            self.loss.append(cost)
            print("iteration = {}, Loss = {}". format(frame + 1, cost))
            return line
        #create animation
        ani = FuncAnimation(fig, update, frames = iters, interval = 200, 
                            blit = True)
        #save the animaton as a video file i.e MP4
        ani.save('linear_regression_A.gif', writer = 'ffmpeg')
        plt.xlabel('input')
        plt.ylabel('output')
        plt.legend()
        plt.show()

        return self.parameters, self.loss

linear_reg = Linear_Regression()
parameters, loss = linear_reg.train(train_input, train_output, 0.0001, 20)