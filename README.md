# GPT Mini - A Learning Playground for GPT Models

This project provides a **skeleton structure** for learning about GPT (Generative Pre-trained Transformer) models, their architecture, and training process. It's designed as an educational playground where you can implement the code yourself and experiment with different model configurations and hyperparameters.

## 🚀 What You'll Learn

- **Transformer Architecture**: Understand how attention mechanisms work
- **GPT Model Design**: Learn the building blocks of GPT-style models
- **Training Process**: See how language models are trained from scratch
- **Hyperparameter Tuning**: Experiment with different model configurations
- **Text Generation**: Generate text using your trained model

## 📁 Project Structure

```
gpt-mini/
├── gpt_trainer.py      # Main training script skeleton (implement the TODOs!)
├── experiment.py        # Experiment runner skeleton (implement the TODOs!)
├── utils.py            # Utility functions skeleton (implement the TODOs!)
├── demo.py             # Interactive demo skeleton (implement the TODOs!)
├── requirements.txt     # Python dependencies
├── README.md           # This file
├── models/             # Directory for saved models (created automatically)
└── input.txt           # Sample Shakespeare text (downloaded automatically)
```

## 🛠️ Installation

1. **Clone or create the directory** (you already have this!)
2. **Install dependencies**:
   ```bash
   pip install -r requirements.txt
   ```

## 🎯 Learning Path

### Step 1: Start with the Core Implementation
Begin by implementing the functions in `gpt_trainer.py`:

```python
# Start with these functions:
def download_sample_data():
    # TODO: Download Shakespeare text
    
def prepare_data():
    # TODO: Create character mappings and data splits
    
def get_batch():
    # TODO: Generate training batches
```

### Step 2: Implement the Model Architecture
Build the transformer components:

```python
class Head(nn.Module):
    # TODO: Implement single attention head
    
class MultiHeadAttention(nn.Module):
    # TODO: Implement multi-head attention
    
class FeedForward(nn.Module):
    # TODO: Implement feed-forward network
    
class Block(nn.Module):
    # TODO: Implement transformer block
    
class BigramLanguageModel(nn.Module):
    # TODO: Implement complete GPT model
```

### Step 3: Implement Training Functions
Add the training logic:

```python
def estimate_loss():
    # TODO: Evaluate model performance
    
def train_model():
    # TODO: Main training loop
    
def plot_training_curves():
    # TODO: Visualize training progress
```

### Step 4: Run Your Implementation
Once you've implemented the core functions:

```bash
python gpt_trainer.py
```

### Step 5: Add Utilities and Experiments
Implement functions in `utils.py` and `experiment.py` for advanced features.

## 🔧 Key Components to Implement

### 1. Data Preparation
- **Character-level tokenization**: Convert text to integer sequences
- **Train/validation split**: 90% training, 10% validation
- **Batch generation**: Create input-target pairs for training

### 2. Model Architecture
- **Token embeddings**: Convert token IDs to vectors
- **Position embeddings**: Add positional information
- **Self-attention**: Compute attention weights between tokens
- **Multi-head attention**: Multiple attention patterns
- **Feed-forward networks**: Position-wise transformations
- **Layer normalization**: Stabilize training
- **Residual connections**: Help with gradient flow

### 3. Training Process
- **Loss calculation**: Cross-entropy loss for next-token prediction
- **Optimization**: AdamW optimizer with gradient descent
- **Evaluation**: Regular loss monitoring on validation set
- **Text generation**: Autoregressive sampling

## 🧪 Experimentation Guide

### Running Custom Experiments
Modify the experiments in `experiment.py`:

```python
experiments = {
    "my_experiment": {
        'batch_size': 32,
        'n_embd': 128,
        'n_head': 8,
        'n_layer': 6,
        'learning_rate': 2e-3,
        # ... other parameters
    }
}
```

### Understanding the Results
The experiment runner will provide:
- Training and validation loss curves
- Model size comparisons
- Final performance metrics
- Generated text samples

## 📊 What to Expect

### Training Progress
- Loss decreases over time (good!)
- Validation loss should track training loss (no overfitting)
- Model learns character-level patterns in Shakespeare text

### Generated Text
Initially random, but should become more coherent as training progresses:
- Early: "asdfjkl;"
- Later: "First, let me speak to the senators..."

### Model Performance
- **Small models** (64 embeddings, 4 layers): Fast training, basic text generation
- **Larger models** (128+ embeddings, 6+ layers): Better quality, slower training

## 🎓 Learning Resources

### Key Concepts to Understand
- **Attention Mechanism**: Query, Key, Value relationships
- **Self-Attention**: How tokens relate to each other
- **Multi-Head**: Multiple attention patterns learned simultaneously
- **Position Embeddings**: Adding sequence order information
- **Causal Masking**: Ensuring autoregressive generation

### Implementation Tips
1. **Start small**: Begin with a minimal working model
2. **Test incrementally**: Verify each component works before moving on
3. **Use print statements**: Debug your implementation step by step
4. **Check tensor shapes**: Ensure dimensions match throughout the network
5. **Monitor gradients**: Watch for vanishing/exploding gradients

## 🚨 Common Implementation Challenges

### Memory Issues
- Reduce `batch_size` or `block_size`
- Use smaller `n_embd` or fewer layers
- Train on CPU if GPU memory is limited

### Training Problems
- **Loss not decreasing**: Check learning rate, model initialization
- **Overfitting**: Add dropout, reduce model size
- **Poor text quality**: Train longer, increase model capacity

### Debugging Tips
- Print tensor shapes at each step
- Check that attention masks are correct
- Verify loss calculation matches expected format
- Ensure data types are consistent (long for indices, float for embeddings)

## 🔬 Advanced Experiments

### Try These Variations:
1. **Different Datasets**: Replace Shakespeare with your own text
2. **Tokenization**: Implement word-level instead of character-level
3. **Architecture**: Add residual connections, different activation functions
4. **Training**: Implement learning rate scheduling, gradient clipping
5. **Evaluation**: Add perplexity, BLEU score, or other metrics

## 📚 Further Reading

- [Attention Is All You Need](https://arxiv.org/abs/1706.03762) - Original transformer paper
- [Language Models are Unsupervised Multitask Learners](https://cdn.openai.com/better-language-models/language_models_are_unsupervised_multitask_learners.pdf) - GPT-2 paper
- [The Illustrated Transformer](http://jalammar.github.io/illustrated-transformer/) - Visual explanation
- [Andrej Karpathy's GPT from scratch](https://www.youtube.com/watch?v=kCc8FmEb1nY) - Video tutorial

## 🤝 Getting Help

When you get stuck:
1. **Check the TODO comments** in the code
2. **Review the reference implementation** you provided
3. **Use print statements** to debug step by step
4. **Start with minimal examples** and build up complexity
5. **Compare tensor shapes** at each layer

## 📄 License

This project is for educational purposes. Feel free to use, modify, and learn from it!

---

**Happy Learning! 🚀**

Start by implementing the functions in `gpt_trainer.py` and build your understanding step by step!
