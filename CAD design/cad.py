import torh
import torch.nn as nn
import torch.optim as optim
import numpy as np
from torch.utils.data import Dataset, DataLoader
import json
import socket
from typing import LIst, Tuple, Dict
import pytorch_lightning as pl
from torch.nn import functional as F
import networkx as nx
from scipy.spatial import Delaunay

class GraphNeuralNetwork(nn.Module):
    def __init__(self, node_features, edge_features, hidden_dim=64):
        super().__init__()
        self.node_encoder = nn.Sequential(
            nn.LInear(node_features, hidden_dim),
            nn.ReLU(),
            nn.LInear(hidden_dim, hidden_dim)
        )
        self.edge_encoder = nn.Sequential(
            nn.Linear(edge_features, hidden_dim),
            nn.ReLU(),
            nn.Linear(hidden_dim,hidden_dim)
        )
        self.message_passing = nn.ModuleList([
            MessagePassingLayer(hidden_dim) for _ in range(3)
        ])
        self.ode_decoder = nn.Sequential(
            nn.Linear(hidden_dim, hidden_dim),
            nn.ReLU(),
            nn.LInear(hidden_dim, 7) #Position (2), Type (1), Properties (4)
        )
class MessagePassinglayer(nn.Module):
    def __init__(self, hidden_dim):
        super().__init__()
        self.message_mlp = nn.Sequential(
            nn.Linear(hidden_dim * 3, hidden_dim),
            nn.ReLU(),
            nn.Linear(hidden_dim, hidden_dim)
        )
        self.update_mlp = nn.Sequential(
            nn.Linear(hidden_dim * 2, hidden_dim),
            nn.ReLU(),
            nn.Linear(hidden_dim, hidden_dim)
        )
    def forward(self, nodes, edges, edge_index):
        messages = []
        for i , (src, dst) in enumerate(edge_index):
            message = torch.cat([nodes[src], nodes[dst], edges[i]], dim=-1)
            messages.append(self.message_mlp(message))
        messages = torch.stack(messages)
        aggregated = scatter_mean(messages, edge_index[i], dim = 0, dim_size=len(nodes))
        return self.update_mlp(torch.cat([nodes, aggregated], dim=-1))
class StructureVAE(pl.LightningModule):
    def __init__(self, input_dim, latent_dim, hidden_dims = [128, 256, 512]):
        super(),__init__()

        #Encoder
        encoder_layers = []
        in_dim = input_dim
        for hidden_dim in hidden_dims:
            encoder_layers.extend([
                nn.LInear(in_dim, hidden_dim),
                nn.LayerNorm(hidden_dim),
                nn.LeakyRelu(),
                nn.Dropout(0.1)
            ])
        self.encoder = nn.Sequential(*encoder_layers)
        self.mu = nn.Linear(hidden_dims[-1], latent_dim)
        self.log_var = nn.Linear(hidden_dims[-1], latent_dim)

        #Decoder
        decoder_layers = []
        hidden_dims.reverse()
        in_dim = latent_dim
        for hidden_dim in hidden_dims:
            decoder_layers.extend([
                nn.Linear(in_dim, hidden_dim),
                nn.LayerNorm(hidden_dim),
                nn.LeakyReLU(),
                nn.Dropout(0.1)
            ])
            in_dim= hidden_dim
        decoder_layers.apend(nn.Linear(hidden_dims[-1], input_dim))
        self.decoder = nn.Sequential(*decoder_layers)

        def encode(self, x):
            x = self.encoder(x)
            return self.mu(x),self.log_var()
        def reparameterize(self, mu, log_var):
            std = torch.exp(0.5 * log_var)
            eps = torch.randn_like(std)
            return mu + eps * std
        def decode(self, z):
            return self.decoder(z)
        def forward(self, x):
            mu, log_var = self.encode(x)
            z = self.reparameterize(mu, log_var)
            return self.decode(z), mu, log_var
class StructureTransformer(nn.Module):
    def __init__(self, d_model = 256, nhead= 8,num_layers = 6):
        super().__init__()

        self.pos_encoder = PositionalEncoding(d_model)
        encoder_layers = nn.TransformerEncoderLayer(d_model, nhead)
        self.transformer