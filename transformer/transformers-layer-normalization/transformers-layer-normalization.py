import torch

def layer_norm(x: torch.Tensor, gamma: torch.Tensor, beta: torch.Tensor, eps: float = 1e-6) -> torch.Tensor:
    """
    Returns x normalized over the last dimension, then scaled by gamma and shifted by beta, with the shape and dtype of x.
    """
    mean = torch.mean(x, dim = -1,keepdim=True)
    variance = torch.var(x, dim = -1,keepdim=True, correction = 0)
    return (x - mean) / (variance + eps)**0.5 * gamma + beta
