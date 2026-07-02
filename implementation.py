import numpy as np
import torch

class ModularBeliefUpdate:
    def __init__(self, prior_belief):
        """
        Initialize the modular belief update system with a prior belief.
        :param prior_belief: A tensor representing the prior belief distribution.
        """
        if not torch.is_tensor(prior_belief):
            raise ValueError("Prior belief must be a PyTorch tensor.")
        if not torch.isclose(prior_belief.sum(), torch.tensor(1.0)):
            raise ValueError("Prior belief must sum to 1.")
        self.prior_belief = prior_belief

    def modular_update(self, likelihood):
        """
        Perform a modular belief update given a likelihood tensor.
        :param likelihood: A tensor representing the likelihood of evidence given each hypothesis.
        :return: A tensor representing the updated belief distribution.
        """
        if not torch.is_tensor(likelihood):
            raise ValueError("Likelihood must be a PyTorch tensor.")
        if likelihood.shape != self.prior_belief.shape:
            raise ValueError("Likelihood must have the same shape as prior belief.")
        
        # Compute the unnormalized posterior
        unnormalized_posterior = self.prior_belief * likelihood
        
        # Normalize to ensure the posterior sums to 1
        posterior = unnormalized_posterior / unnormalized_posterior.sum()
        
        return posterior

if __name__ == '__main__':
    # Example usage with dummy data
    # Define a prior belief distribution over 3 hypotheses
    prior_belief = torch.tensor([0.2, 0.5, 0.3], dtype=torch.float32)
    
    # Define a likelihood of evidence given each hypothesis
    likelihood = torch.tensor([0.8, 0.1, 0.6], dtype=torch.float32)
    
    # Initialize the ModularBeliefUpdate system
    belief_updater = ModularBeliefUpdate(prior_belief)
    
    # Perform the modular belief update
    updated_belief = belief_updater.modular_update(likelihood)
    
    # Print the results
    print("Prior Belief:", prior_belief.numpy())
    print("Likelihood:", likelihood.numpy())
    print("Updated Belief:", updated_belief.numpy())