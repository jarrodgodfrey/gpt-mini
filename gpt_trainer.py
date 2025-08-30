import torch
import torch.nn as nn
from torch.nn import functional as F
import numpy as np
import matplotlib.pyplot as plt
from tqdm import tqdm
import os

# ============================================================================
# HYPERPARAMETERS - You can modify these to experiment
# ============================================================================
batch_size = 16  # how many independent sequences will we process in parallel?
block_size = 32  # what is the maximum context length for predictions?
max_iters = 5000
eval_interval = 100
learning_rate = 1e-3
device = 'cuda' if torch.cuda.is_available() else 'cpu'
eval_iters = 200
n_embd = 64
n_head = 4
n_layer = 4
dropout = 0.0

# ============================================================================
# DATA PREPARATION - Implement these functions
# ============================================================================

def download_sample_data():
    """Download sample Shakespeare text if it doesn't exist"""
    # TODO: Implement this function
    # Download the Shakespeare text from:
    # https://raw.githubusercontent.com/karpathy/char-rnn/master/data/tinyshakespeare/input.txt
    # Save it as 'input.txt' in the current directory
    pass

def prepare_data():
    """Prepare the training data and create character mappings"""
    # TODO: Implement this function
    # 1. Load the text from 'input.txt'
    # 2. Create character vocabulary (unique characters)
    # 3. Create character to integer mappings (stoi, itos)
    # 4. Create encode/decode functions
    # 5. Convert text to tensor and split into train/val (90/10 split)
    # 6. Return: train_data, val_data, vocab_size, encode, decode
    
    # Placeholder return - replace with your implementation
    return None, None, None, None, None

def get_batch(split, train_data, val_data):
    """Generate a small batch of data of inputs x and targets y"""
    # TODO: Implement this function
    # 1. Select data based on split ('train' or 'val')
    # 2. Generate random starting indices
    # 3. Create input sequences (x) and target sequences (y)
    # 4. Move to device and return x, y
    
    # Placeholder return - replace with your implementation
    return None, None

# ============================================================================
# MODEL ARCHITECTURE - Implement these classes
# ============================================================================

class Head(nn.Module):
    """One head of self-attention"""
    
    def __init__(self, head_size):
        super().__init__()
        # TODO: Implement the attention head
        # You need:
        # - key, query, value linear layers
        # - dropout layer
        # - causal mask (lower triangular)
        pass
    
    def forward(self, x):
        # TODO: Implement the forward pass
        # 1. Compute key, query, value
        # 2. Compute attention scores
        # 3. Apply causal mask
        # 4. Apply softmax and dropout
        # 5. Compute weighted sum of values
        pass

class MultiHeadAttention(nn.Module):
    """Multiple heads of self-attention in parallel"""
    
    def __init__(self, num_heads, head_size):
        super().__init__()
        # TODO: Implement multi-head attention
        # You need:
        # - Multiple attention heads
        # - Output projection layer
        # - Dropout
        pass
    
    def forward(self, x):
        # TODO: Implement forward pass
        # 1. Apply all attention heads
        # 2. Concatenate results
        # 3. Apply output projection and dropout
        pass

class FeedForward(nn.Module):
    """A simple linear layer followed by a non-linearity"""
    
    def __init__(self, n_embd):
        super().__init__()
        # TODO: Implement feed-forward network
        # You need:
        # - Linear layer that expands to 4*n_embd
        # - ReLU activation
        # - Linear layer that contracts back to n_embd
        # - Dropout
        pass
    
    def forward(self, x):
        # TODO: Implement forward pass
        pass

class Block(nn.Module):
    """Transformer block: communication followed by computation"""
    
    def __init__(self, n_embd, n_head):
        super().__init__()
        # TODO: Implement transformer block
        # You need:
        # - Multi-head attention
        # - Feed-forward network
        # - Layer normalization layers
        # - Residual connections
        pass
    
    def forward(self, x):
        # TODO: Implement forward pass with residual connections
        # 1. Apply attention with residual connection
        # 2. Apply feed-forward with residual connection
        pass

class BigramLanguageModel(nn.Module):
    """GPT-style language model"""
    
    def __init__(self, vocab_size):
        super().__init__()
        # TODO: Implement the complete model
        # You need:
        # - Token embedding table
        # - Position embedding table
        # - Transformer blocks
        # - Final layer norm
        # - Language model head
        pass
    
    def forward(self, idx, targets=None):
        # TODO: Implement forward pass
        # 1. Get token and position embeddings
        # 2. Apply transformer blocks
        # 3. Apply final layer norm
        # 4. Get logits from language model head
        # 5. Calculate loss if targets provided
        pass
    
    def generate(self, idx, max_new_tokens):
        """Generate new tokens given a context"""
        # TODO: Implement text generation
        # 1. For each new token:
        #    - Get predictions from model
        #    - Sample next token from probabilities
        #    - Append to sequence
        # 2. Return generated sequence
        pass

# ============================================================================
# TRAINING FUNCTIONS - Implement these functions
# ============================================================================

@torch.no_grad()
def estimate_loss(model, train_data, val_data):
    """Estimate loss on training and validation sets"""
    # TODO: Implement loss estimation
    # 1. Set model to eval mode
    # 2. For each split (train/val):
    #    - Sample multiple batches
    #    - Compute average loss
    # 3. Set model back to train mode
    # 4. Return loss dictionary
    pass

def train_model(model, train_data, val_data, optimizer):
    """Main training loop"""
    # TODO: Implement training loop
    # 1. For each iteration:
    #    - Sample batch
    #    - Forward pass
    #    - Backward pass
    #    - Update parameters
    #    - Evaluate periodically
    # 2. Return training history
    pass

def plot_training_curves(train_losses, val_losses):
    """Plot training and validation loss curves"""
    # TODO: Implement plotting
    # 1. Create matplotlib figure
    # 2. Plot training and validation losses
    # 3. Add labels and title
    # 4. Save and show plot
    pass

# ============================================================================
# MAIN EXECUTION - Implement the main function
# ============================================================================

def main():
    """Main function to run the complete training pipeline"""
    # TODO: Implement main function
    # 1. Set random seed
    # 2. Download and prepare data
    # 3. Create model
    # 4. Create optimizer
    # 5. Train model
    # 6. Plot results
    # 7. Generate sample text
    # 8. Save model
    pass

if __name__ == "__main__":
    main()
