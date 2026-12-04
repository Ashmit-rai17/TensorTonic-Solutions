import numpy as np

def bag_of_words_vector(tokens: list, vocab: list) -> np.ndarray:
    """
    Returns a NumPy array with length len(vocab).
    """
    # Write code here
    bow = {}
    for i in vocab:
        bow[i] = 0
    for j in tokens:
        if j not in bow:
            bow[j] =0
        bow[j] += 1
    for i in range(len(vocab)):
        vocab[i] = bow[vocab[i]]
    vocab = np.array(vocab)
    return vocab
    pass