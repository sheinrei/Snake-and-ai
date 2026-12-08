
from .main import get_position_item


# ============================================================
# MAP / ENVIRONMENT
# ============================================================

def get_barrier(map_game, position_head, size):
    """
    Détecte les obstacles autour de la tête.
    True = mur ou segment du serpent.
    """

    x = position_head["x"]
    y = position_head["y"]

    barriers = {
        "top": False,
        "down": False,
        "left": False,
        "right": False
    }

    for cell in map_game:
        cell_x = cell["coordinate"]["x"]
        cell_y = cell["coordinate"]["y"]

        if cell_x == x and cell_y == y - 1:
            barriers["top"] = cell["cell_type"] in ("SNAKE", "HEAD")

        elif cell_x == x and cell_y == y + 1:
            barriers["down"] = cell["cell_type"] in ("SNAKE", "HEAD")

        elif cell_x == x - 1 and cell_y == y:
            barriers["left"] = cell["cell_type"] in ("SNAKE", "HEAD")

        elif cell_x == x + 1 and cell_y == y:
            barriers["right"] = cell["cell_type"] in ("SNAKE", "HEAD")

    # Détection des murs
    barriers["top"] = barriers["top"] or y == 0
    barriers["down"] = barriers["down"] or y == size - 1
    barriers["left"] = barriers["left"] or x == 0
    barriers["right"] = barriers["right"] or x == size - 1

    return barriers


def get_local_map(map_game, position_head, direction, size, radius=2):
    """
    Retourne une matrice locale orientée selon le serpent.

    0 = vide
    1 = corps
    2 = tête
    3 = pomme
    4 = hors map

    La tête regarde toujours vers le haut de la matrice.
    """

    head_x = position_head["x"]
    head_y = position_head["y"]

    directions = {
        "TOP": (0, -1),
        "RIGHT": (1, 0),
        "DOWN": (0, 1),
        "LEFT": (-1, 0)
    }

    if direction not in directions:
        raise ValueError(f"Direction invalide : {direction}")

    forward_x, forward_y = directions[direction]

    right_x = -forward_y
    right_y = forward_x

    cells = {
        (
            cell["coordinate"]["x"],
            cell["coordinate"]["y"]
        ): cell["cell_type"]
        for cell in map_game
    }

    values = {
        "EMPTY": 0,
        "SNAKE": 1,
        "HEAD": 2,
        "APPLE": 3
    }

    local_map = []

    for row in range(radius * 2 + 1):
        line = []
        forward = radius - row

        for col in range(radius * 2 + 1):
            lateral = col - radius

            x = head_x + forward * forward_x + lateral * right_x
            y = head_y + forward * forward_y + lateral * right_y

            if x < 0 or x >= size or y < 0 or y >= size:
                line.append(4)
                continue

            cell_type = cells.get((x, y), "EMPTY")

            if cell_type not in values:
                raise ValueError(f"Type de cellule inconnu : {cell_type}")

            line.append(values[cell_type])

        local_map.append(tuple(line))

    return tuple(local_map)


def get_full_map(map_game, size):
    """
    Retourne la carte complète avec une bordure artificielle.

    0 = vide
    1 = corps
    2 = tête
    3 = pomme
    4 = mur
    """

    cells = {
        (
            cell["coordinate"]["x"],
            cell["coordinate"]["y"]
        ): cell["cell_type"]
        for cell in map_game
    }

    values = {
        "EMPTY": 0,
        "SNAKE": 1,
        "HEAD": 2,
        "APPLE": 3
    }

    full_map = []

    for y in range(-1, size + 1):
        line = []

        for x in range(-1, size + 1):

            # Bordure artificielle
            if x == -1 or x == size or y == -1 or y == size:
                line.append(4)
                continue

            cell_type = cells.get((x, y), "EMPTY")

            if cell_type not in values:
                raise ValueError(f"Type de cellule inconnu : {cell_type}")

            line.append(values[cell_type])

        full_map.append(tuple(line))

    return tuple(full_map)


# ============================================================
# STATE V1
# ============================================================

def get_state(
    map_game,
    snake_body,
    last_direction,
    total_apple_eaten,
    size
):
    position_head = snake_body[0].copy()
    is_win = len(snake_body) >= size ** 2

    apples = get_position_item(map_game, "APPLE")
    position_apple = apples[0].copy() if apples else None

    barrier_ahead = get_barrier(map_game, position_head, size)

    tail = snake_body[-1]

    tail_distance = (
        abs(position_head["x"] - tail["x"])
        + abs(position_head["y"] - tail["y"])
    )

    tail_direction = None

    if len(snake_body) >= 2:
        previous_tail = snake_body[-2]

        dx = tail["x"] - previous_tail["x"]
        dy = tail["y"] - previous_tail["y"]

        directions = {
            (0, -1): "TOP",
            (1, 0): "RIGHT",
            (0, 1): "DOWN",
            (-1, 0): "LEFT"
        }

        tail_direction = directions[(dx, dy)]

    return {
        "position_apple": position_apple,
        "position_head": position_head,

        "snake_body": tuple(
            (part["x"], part["y"])
            for part in snake_body
        ),

        "tail_direction": tail_direction,
        "tail_distance": tail_distance,
        "last_direction": last_direction,
        "total_apple_eaten": total_apple_eaten,
        "barrier_ahead": barrier_ahead,
        "map_size": size,
        "is_win": is_win,

        "local_map": get_local_map(
            map_game,
            position_head,
            last_direction,
            size
        )
    }


def encode_state(state):
    if state["is_win"]:
        return ("WIN",)

    if state["position_apple"] is None:
        raise ValueError("État invalide : aucune pomme disponible.")

    head = state["position_head"]
    apple = state["position_apple"]
    direction = state["last_direction"]

    directions = {
        "TOP": (0, -1),
        "RIGHT": (1, 0),
        "DOWN": (0, 1),
        "LEFT": (-1, 0)
    }

    forward_x, forward_y = directions[direction]

    right_x = -forward_y
    right_y = forward_x

    dx = apple["x"] - head["x"]
    dy = apple["y"] - head["y"]

    forward_distance = dx * forward_x + dy * forward_y
    lateral_distance = dx * right_x + dy * right_y

    apple_front = int(forward_distance > 0)
    apple_back = int(forward_distance < 0)
    apple_left = int(lateral_distance < 0)
    apple_right = int(lateral_distance > 0)

    distance = abs(dx) + abs(dy)

    distance_apple = (
        "NEAR" if distance <= 2
        else "MEDIUM" if distance <= 5
        else "FAR"
    )

    return (
        state["local_map"],
        apple_front,
        apple_back,
        apple_left,
        apple_right,
        len(state["snake_body"]),
        distance_apple
    )


# ====================================================
# STATE V2 - FULL MAP
# ====================================================

def get_state_v2(
    map_game,
    snake_body,
    last_direction,
    size
):
    """
    Construit l'état V2 avec la carte complète et le corps ordonné.
    """

    position_head = snake_body[0].copy()

    apples = get_position_item(map_game, "APPLE")
    position_apple = apples[0].copy() if apples else None

    return {
        "position_apple": position_apple, #Position de la pomme
        "position_head": position_head, # Position de la tête
        "snake_body": tuple(    # Position ordonnées des parties du corp
            (part["x"], part["y"])
            for part in snake_body
        ),
        "last_direction": last_direction, # Dernière direction
        "is_win": len(snake_body) >= size ** 2, 
        "full_map": get_full_map(   # Remplacement de la local map on lui donne la map complète
            map_game,
            size
        )
    }


def encode_state_v2(state):
    """
    Encode la carte complète, le corps ordonné et la direction.
    """

    if state["is_win"]:
        return ("WIN",)

    if state["position_apple"] is None:
        raise ValueError("État invalide : aucune pomme disponible.")

    return (
        state["full_map"],
        state["snake_body"],
        state["last_direction"]
    )


# ============================================================
# REWARD
# ============================================================

def calculate_reward(event, old_distance=None, new_distance=None):

    match event:
        case "MOVE":
            return -0.01

        case "EAT":
            return 10

        case "DEATH" | "WALL_COLLISION" | "BODY_COLLISION":
            return -10

        case "WIN":
            return 50

        case "MOVE_DISTANCE":
            if old_distance is None or new_distance is None:
                raise ValueError("Distances manquantes")

            reward = -0.01

            if new_distance < old_distance:
                reward += 0.1
            elif new_distance > old_distance:
                reward -= 0.1

            return reward

        case _:
            raise ValueError(f"Événement inconnu : {event}")



# ===================================================================
# UTILITAIRES
# ===================================================================
def get_apple_distance(head, apple):
    return (
        abs(head["x"] - apple["x"])
        + abs(head["y"] - apple["y"])
    )
