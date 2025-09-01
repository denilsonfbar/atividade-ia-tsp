import math
import matplotlib.pyplot as plt



def plot_tsp(instancia, solucao=False, titulo="TSP"):
    """
    Plota os pontos de uma instância do TSP e, opcionalmente, a rota da solução.

    Args:
        coordenadas (list[tuple]): Uma lista de tuplas com as coordenadas (x, y) 
                                   dos pontos.
        plotar_solucao (bool): Se True, desenha as arestas conectando os pontos
                               na ordem da lista para visualizar a rota. 
                               O padrão é False.
        titulo (str): O título do gráfico.
    """
    if not instancia:
        print("A lista de coordenadas está vazia. Nada para plotar.")
        return

    # Criar a figura e os eixos para o gráfico
    fig, ax = plt.subplots(figsize=(8, 8))
    
    # --- Plotar os Pontos e os Números (comum a ambos os modos) ---

    # Descompacta a lista de tuplas em duas listas separadas para x e y
    x_coords, y_coords = zip(*instancia)

    # Plota os pontos como círculos azuis
    ax.scatter(x_coords, y_coords, color='skyblue', s=100, zorder=5, 
               edgecolors='black', label='Cidades')

    # Adiciona o número (a partir de 1) a cada ponto
    # O zorder garante que o texto fique visível
    for i, (x, y) in enumerate(instancia):
        ax.text(x, y, str(i + 1), color='black', fontsize=5, 
                ha='center', va='center', zorder=10)

    # --- Plotar a Rota da Solução (se solicitado) ---

    if solucao:

        x_coords, y_coords = zip(*solucao)

        # Para fechar o ciclo, adicionamos o primeiro ponto ao final da lista de rota
        rota_x = list(x_coords) + [x_coords[0]]
        rota_y = list(y_coords) + [y_coords[0]]
        
        # Desenha as arestas da rota em verde
        ax.plot(rota_x, rota_y, color='limegreen', linestyle='-', 
                linewidth=1.5, zorder=1, label='Rota')
        
        # Destaca o ponto inicial
        ax.scatter(x_coords[0], y_coords[0], color='red', s=120, 
                   zorder=6, edgecolors='black', label='Ponto de Partida')


    # --- Configurações Finais do Gráfico ---

    ax.set_title(titulo, fontsize=16)
    ax.set_xlabel("Coordenada X")
    ax.set_ylabel("Coordenada Y")
    ax.grid(True, linestyle='--', alpha=0.6)
    
    # Garante que a escala dos eixos X e Y seja a mesma para não distorcer as distâncias
    ax.set_aspect('equal', adjustable='box')
    
    ax.legend()
    plt.tight_layout()
    plt.show()



def parse_tsplib_to_list(file_path):
    """
    Analisa um arquivo de instância do TSP no formato TSPLIB e retorna
    uma lista de tuplas com as coordenadas.

    Args:
        file_path (str): O caminho para o arquivo .tsp.

    Returns:
        list[tuple]: Uma lista de tuplas, onde cada tupla contém as 
                     coordenadas (x, y) de um ponto, ou None se ocorrer um erro.
    """
    coords_list = []
    in_coord_section = False

    try:
        with open(file_path, 'r') as f:
            for line in f:
                line = line.strip()

                # Para de ler ao encontrar o fim do arquivo ou da seção
                if line == 'EOF' or line == 'DISPLAY_DATA_SECTION':
                    break
                
                # Detecta o início da seção de coordenadas
                if line == 'NODE_COORD_SECTION':
                    in_coord_section = True
                    continue

                # Processa a seção de coordenadas
                if in_coord_section:
                    parts = line.split()
                    if len(parts) >= 3:
                        # Usamos float para ser compatível com coordenadas não inteiras
                        x = float(parts[1])
                        y = float(parts[2])
                        coords_list.append((x, y))
            
        return coords_list

    except FileNotFoundError:
        print(f"Erro: O arquivo '{file_path}' não foi encontrado.")
        return None
    except Exception as e:
        print(f"Ocorreu um erro ao processar o arquivo: {e}")
        return None



def calcular_distancia_total(tour):
    """
    Calcula a distância euclidiana total de um percurso do caixeiro viajante.

    A função soma as distâncias entre cada ponto consecutivo na lista
    e, ao final, adiciona a distância do último ponto de volta ao primeiro.

    Args:
        tour (list[tuple]): Uma lista de tuplas, onde cada tupla representa 
                            as coordenadas (x, y) de um ponto na ordem da 
                            visita.

    Returns:
        float: A distância euclidiana total do percurso. Retorna 0.0 se
               o percurso tiver menos de dois pontos.
    """
    # Se não houver pontos suficientes para formar um percurso, a distância é 0.
    if not tour or len(tour) < 2:
        return 0.0

    total_distance = 0.0
    num_points = len(tour)

    # Itera por todos os pontos, calculando a distância de um ponto ao próximo.
    # O range vai até num_points - 1 para evitar um erro de índice.
    for i in range(num_points - 1):
        ponto_atual = tour[i]
        proximo_ponto = tour[i+1]
        
        # Fórmula da distância euclidiana: sqrt((x2-x1)^2 + (y2-y1)^2)
        # math.hypot(dx, dy) é uma forma eficiente e precisa de calcular isso.
        distancia = math.hypot(proximo_ponto[0] - ponto_atual[0], 
                               proximo_ponto[1] - ponto_atual[1])
        total_distance += distancia

    # Adiciona a distância do último ponto de volta ao primeiro para fechar o ciclo.
    ultimo_ponto = tour[-1]  # O último ponto da lista
    primeiro_ponto = tour[0] # O primeiro ponto da lista
    
    distancia_final = math.hypot(primeiro_ponto[0] - ultimo_ponto[0], 
                                primeiro_ponto[1] - ultimo_ponto[1])
    total_distance += distancia_final

    return total_distance


# --- Exemplo de Uso ---

# Usando a lista de coordenadas da resposta anterior como nossa "solução" ou "tour".
# A ordem em que os pontos aparecem na lista define o caminho.
# rota_exemplo = [(10.0, 20.0), (35.0, 15.0), (50.0, 50.0), (5.0, 40.0)]

# Detalhamento do cálculo para verificação:
# 1. (10, 20) -> (35, 15) = sqrt(25^2 + (-5)^2) = sqrt(650)  ≈ 25.4951
# 2. (35, 15) -> (50, 50) = sqrt(15^2 + 35^2) = sqrt(1450) ≈ 38.0789
# 3. (50, 50) -> (5, 40)  = sqrt((-45)^2 + (-10)^2) = sqrt(2125) ≈ 46.0977
# 4. (5, 40) -> (10, 20)  = sqrt(5^2 + (-20)^2) = sqrt(425)  ≈ 20.6155
# Soma total ≈ 130.2872





# Rota seguindo a ordem das cidades da instância random-tsp-100.tsp: 100 cidades, 6933.2458
# rota_exemplo = parse_tsplib_to_list('random-tsp-100.tsp')

# Gemini: 94 cidades, 1647.7613
#rota_exemplo = [(23, 87), (8, 88), (1, 83), (4, 99), (11, 93), (21, 97), (45, 97), (100, 41), (43, 95), (50, 90), (56, 89), (51, 84), (55, 98), (77, 94), (71, 96), (32, 82), (34, 81), (28, 91), (16, 77), (30, 74), (18, 73), (20, 64), (29, 61), (31, 66), (36, 72), (15, 58), (13, 53), (33, 47), (22, 43), (14, 45), (2, 28), (3, 16), (10, 20), (17, 9), (24, 12), (27, 14), (25, 25), (26, 32), (38, 21), (35, 15), (39, 10), (48, 8), (44, 6), (42, 38), (53, 26), (52, 35), (57, 34), (58, 22), (63, 25), (68, 13), (61, 4), (65, 1), (84, 3), (89, 5), (86, 9), (96, 18), (19, 2), (67, 7), (72, 19), (70, 31), (76, 29), (83, 24), (87, 27), (94, 30), (98, 42), (74, 59), (91, 33), (90, 48), (99, 58), (97, 56), (93, 67), (92, 75), (88, 71), (80, 76), (79, 85), (82, 86), (95, 80), (78, 92), (75, 68), (85, 62), (62, 52), (60, 60), (49, 70), (47, 79), (40, 50), (41, 41), (69, 46), (73, 44), (81, 51), (5, 63), (6, 69), (99, 11), (37, 54), (12, 80)]

# DeepSeek: 98 cidades, 1776.1943
#rota_exemplo = [(23, 87), (8, 88), (11, 93), (4, 99), (1, 83), (18, 73), (16, 77), (30, 74), (34, 81), (32, 82), (28, 91), (21, 97), (55, 98), (56, 89), (51, 84), (95, 80), (99, 58), (46, 100), (45, 97), (43, 95), (71, 96), (77, 94), (79, 85), (80, 76), (82, 86), (78, 92), (64, 78), (88, 71), (92, 75), (93, 67), (73, 44), (85, 62), (90, 48), (91, 33), (94, 30), (98, 42), (100, 41), (41, 41), (40, 50), (37, 54), (33, 47), (52, 35), (57, 34), (53, 26), (63, 25), (58, 22), (59, 17), (68, 13), (65, 1), (67, 7), (84, 3), (89, 5), (86, 9), (87, 27), (83, 24), (35, 15), (39, 10), (38, 21), (48, 8), (44, 6), (99, 11), (96, 18), (72, 19), (76, 29), (69, 46), (66, 39), (62, 52), (60, 60), (29, 61), (31, 66), (36, 72), (6, 69), (5, 63), (7, 49), (9, 36), (10, 20), (19, 2), (17, 9), (24, 12), (27, 14), (25, 25), (22, 43), (14, 45), (2, 28), (3, 16), (81, 51), (26, 32), (75, 68), (74, 59), (97, 56), (49, 70), (47, 79), (50, 90), (70, 31), (12, 80), (15, 58), (13, 53), (42, 38)]
