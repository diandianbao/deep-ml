def build_vocab(tokens):
    """
    Build a vocabulary dictionary from a list of tokens.

    Args:
        tokens: list of string tokens

    Returns:
        Dict mapping each unique token (sorted) to a unique integer ID starting from 0.
    """
    sorted_list = sorted(tokens)
    index = 0
    dict = {}
    for token in sorted_list:
        if token not in dict:
            dict[token] = index
            index +=1
    return dict
