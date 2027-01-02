import torch

def positional_encoding(seq_length: int, d_model: int) -> torch.Tensor:
    """
    Returns the sinusoidal position matrix as a tensor with shape (seq_length, d_model) and dtype float32 or float64.
    """
    pos = torch.arange(0, seq_length, dtype = torch.float32)
    i = torch.arange(0 , d_model / 2, dtype = torch.float32)
    i = i.repeat_interleave(2)
    pos = torch.unsqueeze(pos, 1)
    i = torch.unsqueeze(i, 0)
    pe = pos @ (1/(10000**(2*i/d_model)))
    print(pe)

    even_index = list(range(0 , d_model, 2))
    odd_index = list(range(1 , d_model, 2))
    pe[: , even_index] = torch.sin(pe[: , even_index])
    pe[: , odd_index] = torch.cos(pe[:, odd_index])
    print(pe.shape)

    return pe
    

    