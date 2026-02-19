import numpy as np
import matplotlib.pyplot as plt


def main():
    pass


def create_matrix_graph(matriz):
    import matplotlib.colors as mcolors

    cores = {0: '#AEC6E8', 1: '#FFE99A', 2: '#F4A7A7'}
    cmap = mcolors.ListedColormap([cores[0], cores[1], cores[2]])
    bounds = [-0.5, 0.5, 1.5, 2.5]
    norm = mcolors.BoundaryNorm(bounds, cmap.N)

    fig, ax = plt.subplots(figsize=(7, 7))

    im = ax.imshow(matriz, cmap=cmap, norm=norm)

    for i in range(matriz.shape[0]):
        for j in range(matriz.shape[1]):
            valor = matriz[i, j]
            cor_texto = 'black'
            ax.text(j, i, str(valor), ha='center', va='center',
                    fontsize=18, fontweight='bold', color=cor_texto)

    ax.set_xticks(np.arange(-0.5, matriz.shape[1], 1), minor=True)
    ax.set_yticks(np.arange(-0.5, matriz.shape[0], 1), minor=True)
    ax.grid(which='minor', color='white', linewidth=2)
    ax.tick_params(which='minor', bottom=False, left=False)
    ax.set_title('Matriz Colorida', fontsize=16, fontweight='bold', pad=15)
    plt.tight_layout()
    plt.show()


if __name__ == "__main__":
    matrix_size = 20
    matrix_sand = np.random.randint(0, 2, size=(matrix_size, matrix_size))
    zc = 2
    interactions = 1000

    # Registra a quantidade de células com valor >= zc ao final de cada iteração
    unstable_history = []

    for _ in range(interactions):
        x_add, y_add = np.random.randint(0, matrix_size), np.random.randint(0, matrix_size)
        matrix_sand[x_add, y_add] += 1
        unstable_sand = np.argwhere(matrix_sand >= zc)
        sand_distribution = zc
        while len(unstable_sand) > 0:
            xu, yu = unstable_sand[0]
            neighbors = [[xu - 1, yu], [xu, yu - 1], [xu + 1, yu], [xu, yu + 1]]
            sand_distribution = zc
            matrix_sand[xu][yu] -= sand_distribution
            for _ in range(2):
                neighbor = neighbors[np.random.randint(0, len(neighbors))]
                nx, ny = neighbor
                if 0 <= nx < matrix_size and 0 <= ny < matrix_size:
                    matrix_sand[nx, ny] += 1
                    unstable_history.append(int(np.sum(matrix_sand >= zc)))

            unstable_sand = np.argwhere(matrix_sand >= zc)

        # Registra contagem de sítios instáveis ao fim de cada iteração


    # --- Gráfico de linha: evolução dos sítios instáveis por iteração ---
    fig, ax = plt.subplots(figsize=(12, 5))


    # Média móvel para visualizar tendência
    window = 30
    if len(unstable_history) >= window:
        moving_avg = np.convolve(unstable_history, np.ones(window) / window, mode='valid')
        ax.plot(range(window - 1, len(unstable_history)), moving_avg,
                color='#1F3864', linewidth=2.2, label=f'Média móvel ({window} iterações)')

    ax.set_title('Evolução dos Sítios Instáveis (z ≥ 2) por Iteração', fontsize=14, fontweight='bold', pad=12)
    ax.set_xlabel('Iteração', fontsize=12)
    ax.set_ylabel('Quantidade de células com z ≥ 2', fontsize=12)
    ax.legend(fontsize=10)
    ax.grid(True, alpha=0.3)
    ax.set_facecolor('#FAFAFA')
    fig.patch.set_facecolor('#FAFAFA')

    plt.tight_layout()
    plt.show()


