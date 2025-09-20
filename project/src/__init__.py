def greedy_bin_packing(stock_length, required_pieces):
    all_pieces = []
    for length, count in required_pieces:
        all_pieces.extend([length] * count)
    all_pieces.sort(reverse=True)

    bins = []

    for piece in all_pieces:
        placed = False
        for b in bins:
            if b["remaining"] >= piece:
                b["cuts"].append(piece)
                b["remaining"] -= piece
                placed = True
                break
        if not placed:
            bins.append({
                "cuts": [piece],
                "remaining": stock_length - piece
            })

    return bins
