import torch

def lstm_forward(X: torch.Tensor, W_f: torch.Tensor, W_i: torch.Tensor,
                 W_c: torch.Tensor, W_o: torch.Tensor, b_f: torch.Tensor,
                 b_i: torch.Tensor, b_c: torch.Tensor, b_o: torch.Tensor,
                 W_y: torch.Tensor, b_y: torch.Tensor) -> dict:
    """
    Returns a dictionary with outputs of shape (N, T, O), final_hidden_state of shape (N, H) and final_cell_state of shape (N, H), all with the dtype of X.
    """
    h_x = torch.zeros((X.shape[0], b_f.shape[0]))
    C_t = torch.zeros_like(h_x)

    T = X.shape[1]

    def LSTMCell(X, h_x, C_t):
        h_x = torch.cat((h_x, X), dim = -1)
        print(h_x.shape)
        f_t = torch.sigmoid(h_x @ W_f.T + b_f)
        i_t = torch.sigmoid(h_x @ W_i.T + b_i)
        C_t_tilda = torch.tanh(h_x @ W_c.T + b_c)
        C_t = f_t * C_t + i_t * C_t_tilda
        o_t = torch.sigmoid(h_x @ W_o.T + b_o)
        h_t = o_t * torch.tanh(C_t)

        return h_t, C_t

    output = []

    h_t = h_x
    for t in range(T):
        h_t, C_t = LSTMCell(X[: , t ,:], h_t, C_t)
        y = h_t @ W_y.T + b_y
        output.append(y)

    outputs = torch.stack(output, dim=1)

    return {"outputs": outputs, "final_hidden_state": h_t, "final_cell_state": C_t}
