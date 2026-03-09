def calculate_risk(open_ports):

    score = 100

    if 21 in open_ports:
        score -= 20

    if 23 in open_ports:
        score -= 30

    if 3389 in open_ports:
        score -= 25

    if len(open_ports) > 5:
        score -= 10

    return max(score, 0)
