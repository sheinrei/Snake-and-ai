
import random

size = 8
apple_eaten = 0
is_killed = False


def init_game_map():
    game_map = [
        {
            "coordinate": {"x": index % size, "y": index // size},
            "cell_type": "EMPTY"
        }
        for index in range(size ** 2)
    ]
    return game_map


def spawn_snake_head(game_map):
    random_index = random.randrange(len(game_map))
    game_map[random_index]["cell_type"] = "HEAD"

    return game_map[random_index]["coordinate"].copy()


def spawn_apple(game_map):
    available = [
        index
        for index, cell in enumerate(game_map)
        if cell["cell_type"] == "EMPTY"
    ]

    if not available:
        return game_map

    random_index = random.choice(available)
    game_map[random_index]["cell_type"] = "APPLE"

    return game_map


def init_game():
    global apple_eaten, is_killed

    apple_eaten = 0
    is_killed = False

    game_map = init_game_map()

    # La liste conserve l'ordre des segments
    snake_body = [spawn_snake_head(game_map)]

    spawn_apple(game_map)

    return game_map, snake_body


def get_position_item(game_map, item):
    """
    Retourne les coordonnées de toutes les cellules
    correspondant au type demandé.
    """

    allowed_item = ["HEAD", "SNAKE", "APPLE", "EMPTY"]

    if item not in allowed_item:
        raise ValueError(
            f"Item invalid. Valeurs autorisées : {allowed_item}"
        )

    return [
        cell["coordinate"]
        for cell in game_map
        if cell["cell_type"] == item
    ]


def is_eating(new_head, game_map):
    apples = get_position_item(game_map, "APPLE")

    return bool(apples and new_head == apples[0])


def detect_collision(new_head, snake_body, eating):
    # Collision avec les limites
    if not (
        0 <= new_head["x"] < size
        and 0 <= new_head["y"] < size
    ):
        return True

    # Si on ne mange pas, la queue va libérer sa case
    body_to_check = snake_body if eating else snake_body[:-1]

    # Collision avec le corps
    return new_head in body_to_check


def sync_game_map(game_map, snake_body):
    """
    Synchronise la grille avec les coordonnées du serpent.
    snake_body reste la source de vérité.
    """

    # Vider toutes les cellules sauf les pommes
    for cell in game_map:
        if cell["cell_type"] != "APPLE":
            cell["cell_type"] = "EMPTY"

    # Replacer le serpent sur la grille
    for index, segment in enumerate(snake_body):

        x = segment["x"]
        y = segment["y"]

        cell_index = y * size + x

        if index == 0:
            game_map[cell_index]["cell_type"] = "HEAD"
        else:
            game_map[cell_index]["cell_type"] = "SNAKE"


def move_snake(direction, game_map, snake_body):
    global apple_eaten, is_killed

    # 1. Récupérer l'ancienne position de la tête
    old_head = snake_body[0]

    new_head = old_head.copy()

    # 2. Calculer la nouvelle position
    match direction:
        case "TOP":
            new_head["y"] -= 1
        case "DOWN":
            new_head["y"] += 1
        case "LEFT":
            new_head["x"] -= 1
        case "RIGHT":
            new_head["x"] += 1
        case _:
            raise ValueError("Direction inconnue")

    # 3. Détecter si le serpent mange
    eating = is_eating(new_head, game_map)

    # 4. Vérifier les collisions
    if detect_collision(new_head, snake_body, eating):
        is_killed = True
        return False

    # 5. Ajouter la nouvelle tête
    snake_body.insert(0, new_head)

    # 6. Retirer la queue si le serpent ne mange pas
    if not eating:
        snake_body.pop()

    # 7. Mettre à jour la grille
    sync_game_map(game_map, snake_body)

    # 8. Gérer la pomme et le score
    if eating:
        apple_eaten += 1
        spawn_apple(game_map)

    return True


# Initialisation de la partie
game_map, snake_body = init_game()

def game_start():
    while not is_killed :
        direction = "TOP" #iaaaaa
        print("runing")
        move_snake(direction,game_map,  snake_body)

game_start()