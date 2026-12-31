import torch

def rnn_forward(X: torch.Tensor, h_0: torch.Tensor, W_xh: torch.Tensor,
                W_hh: torch.Tensor, b_h: torch.Tensor) -> dict:
    """
    Returns a dictionary with hidden_states of shape (N, T, H) and final_hidden_state of shape (N, H), both with the dtype of X.
    """
    N, T, D = X.shape
    H = h_0.shape[1]

    hidden_state = torch.empty((N,T,H), dtype = X.dtype)
    
    h = torch.tanh(X[:, 0, :] @ W_xh.T + h_0 @ W_hh.T + b_h)
    hidden_state[:,0,:] = h
    
    for t in range(1, X.shape[1]):
        h = torch.tanh(X[:, t, :] @ W_xh.T + h @ W_hh.T + b_h)
        hidden_state[:,t,:] = h
    
    final_hidden_state = hidden_state[:, -1, :]
    
    
    return {"hidden_states": hidden_state, "final_hidden_state": final_hidden_state}

    
        
    

    
    
