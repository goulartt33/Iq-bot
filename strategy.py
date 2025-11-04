def compute_signal(price):
    # Simplified demo signal: buy if price tick positive, else sell
    # In real: use candles, EMA, RSI, etc.
    signal = "call" if price>1.0 else "put"
    reason = "price tick rule (demo)"
    return signal, reason
