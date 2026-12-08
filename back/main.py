
import random


size = 8

apple_eaten = 0
is_killed = False
victory = False

game_map = []
snake_body = []


def init_game_map():
    return [
        {
            "coordinate": {
                "x": index % size,
                "y": index // size
            },
            "cell_type": "EMPTY"
        }
        for index in range(size ** 2)
    ]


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
        return False

    random_index = random.choice(available)
    game_map[random_index]["cell_type"] = "APPLE"

    return True


def get_initial_direction(head):
    available = []

    if head["y"] > 0:
        available.append("TOP")

    if head["y"] < size - 1:
        available.append("DOWN")

    if head["x"] > 0:
        available.append("LEFT")

    if head["x"] < size - 1:
        available.append("RIGHT")

    return random.choice(available)


def init_game():
    global apple_eaten, is_killed, victory

    apple_eaten = 0
    is_killed = False
    victory = False

    game_map = init_game_map()

    snake_body = [spawn_snake_head(game_map)]

    spawn_apple(game_map)

    current_direction = get_initial_direction(snake_body[0])

    return game_map, snake_body, current_direction



def get_position_item(game_map, item):

    allowed_item = ["HEAD", "SNAKE", "APPLE", "EMPTY"]

    if item not in allowed_item:
        raise ValueError(
            f"Item invalide. Valeurs autorisées : {allowed_item}"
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

    if not (
        0 <= new_head["x"] < size
        and 0 <= new_head["y"] < size
    ):
        return "WALL_COLLISION"

    body_to_check = snake_body if eating else snake_body[:-1]

    if new_head in body_to_check:
        return "BODY_COLLISION"

    return None




def sync_game_map(game_map, snake_body):

    # Vider toutes les cellules sauf les pommes
    for cell in game_map:
        if cell["cell_type"] != "APPLE":
            cell["cell_type"] = "EMPTY"

    # Replacer le serpent
    for index, segment in enumerate(snake_body):

        x = segment["x"]
        y = segment["y"]

        cell_index = y * size + x

        if index == 0:
            game_map[cell_index]["cell_type"] = "HEAD"
        else:
            game_map[cell_index]["cell_type"] = "SNAKE"




def move_snake(direction, game_map, snake_body):
    global apple_eaten, is_killed, victory

    old_head = snake_body[0]
    new_head = old_head.copy()

    # Calcul de la nouvelle position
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

    # Détection de la pomme
    eating = is_eating(new_head, game_map)

    # Détection des collisions
    collision = detect_collision(new_head, snake_body, eating)

    if collision:
        is_killed = True
        return collision

    # Ajouter la nouvelle tête
    snake_body.insert(0, new_head)

    # Retirer la queue si aucune pomme mangée
    if not eating:
        snake_body.pop()

    # Synchroniser la grille
    sync_game_map(game_map, snake_body)

    # Gestion de la pomme
    if eating:
        apple_eaten += 1

        # Vérifier la victoire avant de générer une pomme
        if len(snake_body) == size ** 2:
            victory = True
            return "WIN"

        spawn_apple(game_map)

        return "EAT"

    return "MOVE"




def game_start():
    from .state import calculate_reward

    global game_map, snake_body

    game_map, snake_body, current_direction = init_game()

    while not is_killed and not victory:

        event = move_snake(
            current_direction,
            game_map,
            snake_body
        )

        reward = calculate_reward(event)

        print({
            "event": event,
            "reward": reward,
            "score": apple_eaten
        })

        if event in ["DEATH", "WIN"]:
            break



if __name__ == "__main__":
    game_start()
