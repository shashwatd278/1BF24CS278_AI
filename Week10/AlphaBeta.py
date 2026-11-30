
def alpha_beta(depth, node, is_max, values, alpha, beta):

    player = "MAX" if is_max else "MIN"

    if depth == 3:
        return values[node], [(node, "LEAF", values[node])]

    if is_max:
        best = float('-inf')
        best_path = []

        for i in range(2):
            val, path = alpha_beta(
                depth + 1, node * 2 + i,
                False, values, alpha, beta
            )

            if val > best:
                best = val
                best_path = path

            alpha = max(alpha, best)

            if beta <= alpha:
                break

        return best, [(node, player, best)] + best_path

    else:
        best = float('inf')
        best_path = []

        for i in range(2):
            val, path = alpha_beta(
                depth + 1, node * 2 + i,
                True, values, alpha, beta
            )

            if val < best:
                best = val
                best_path = path

            beta = min(beta, best)

            if beta <= alpha:
                break

        return best, [(node, player, best)] + best_path


values = [10, 9, 14, 8, 5, 4, 50, 3]

result, path = alpha_beta(
    0, 0, True, values,
    float('-inf'), float('inf')
)


def alpha_beta(depth, node, is_max, values, alpha, beta):

    player = "MAX" if is_max else "MIN"

    if depth == 3:
        return values[node], [(node, "LEAF", values[node])]

    if is_max:
        best = float('-inf')
        best_path = []

        for i in range(2):
            val, path = alpha_beta(
                depth + 1, node * 2 + i,
                False, values, alpha, beta
            )

            if val > best:
                best = val
                best_path = path

            alpha = max(alpha, best)

            if beta <= alpha:
                break

        return best, [(node, player, best)] + best_path

    else:
        best = float('inf')
        best_path = []

        for i in range(2):
            val, path = alpha_beta(
                depth + 1, node * 2 + i,
                True, values, alpha, beta
            )

            if val < best:
                best = val
                best_path = path

            beta = min(beta, best)

            if beta <= alpha:
                break

        return best, [(node, player, best)] + best_path


values = [10, 9, 14, 8, 5, 4, 50, 3]

result, path = alpha_beta(
    0, 0, True, values,
    float('-inf'), float('inf')
)

print("Optimal Value:", result)

print("Optimal Path:", end=" ")
print(" -> ".join(
    f"Node {node} ({player}: {value})"
    for node, player, value in path
))

