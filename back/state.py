
from .main import get_position_item


def get_barrier(map_game, position_head, size):
    """
    Recherche les positions autour de head, si elles correspondent à "SNAKE" ou "HEAD" ainsi que 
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

        # Case juste au-dessus
        if cell_x == x and cell_y == y - 1:
            barriers["top"] = cell["cell_type"] in ["SNAKE", "HEAD"]

        # Case juste en-dessous
        elif cell_x == x and cell_y == y + 1:
            barriers["down"] = cell["cell_type"] in ["SNAKE", "HEAD"]

        # Case à gauche
        elif cell_x == x - 1 and cell_y == y:
            barriers["left"] = cell["cell_type"] in ["SNAKE", "HEAD"]

        # Case à droite
        elif cell_x == x + 1 and cell_y == y:
            barriers["right"] = cell["cell_type"] in ["SNAKE", "HEAD"]

    # Détection des murs
    barriers["top"] = barriers["top"] or y == 0
    barriers["down"] = barriers["down"] or y == size - 1
    barriers["left"] = barriers["left"] or x == 0
    barriers["right"] = barriers["right"] or x == size - 1

    return barriers





def get_state(map_game, snake_body, last_direction, total_apple_eaten, size):

    position_head = snake_body[0].copy()
    is_win = len(snake_body) >= size ** 2

    apples = get_position_item(map_game, "APPLE")
    position_apple = apples[0].copy() if apples else None

    barrier_ahead = get_barrier(map_game, position_head, size)

    return {
        "position_apple": position_apple,
        "position_head": position_head,
        "snake_body": tuple(
            (part["x"], part["y"])
            for part in snake_body
        ),
        "last_direction": last_direction,
        "total_apple_eaten": total_apple_eaten,
        "barrier_ahead": barrier_ahead,
        "map_size": size,
        "is_win": is_win,
    }




def encode_state(state):
    if state["is_win"]:
        return ("WIN",)
    if state["position_apple"] is None:
        raise ValueError("État invalide : aucune pomme disponible.")
    
    head = state["position_head"]
    apple = state["position_apple"]
    direction = state["last_direction"]
    barriers = state["barrier_ahead"]
    snake_body_length = len(state["snake_body"])
    
    match direction:
        case "TOP":
            danger_front = barriers["top"]
            danger_left = barriers["left"]
            danger_right = barriers["right"]

        case "DOWN":
            danger_front = barriers["down"]
            danger_left = barriers["right"]
            danger_right = barriers["left"]

        case "LEFT":
            danger_front = barriers["left"]
            danger_left = barriers["down"]
            danger_right = barriers["top"]

        case "RIGHT":
            danger_front = barriers["right"]
            danger_left = barriers["top"]
            danger_right = barriers["down"]

        case _:
            raise ValueError("Direction inconnue")

    distance_x = abs(apple["x"] - head["x"])
    distance_y = abs(apple["y"] - head["y"])
    distance_apple = (
        "NEAR" if distance_x + distance_y <= 2
        else "MEDIUM" if distance_x + distance_y <= 5
        else "FAR"
        )

    apple_top = apple["y"] < head["y"]
    apple_down = apple["y"] > head["y"]
    apple_left = apple["x"] < head["x"]
    apple_right = apple["x"] > head["x"]

    return (
        int(danger_front),
        int(danger_left),
        int(danger_right),
        direction,
        int(apple_top),
        int(apple_down),
        int(apple_left),
        int(apple_right),
        int(snake_body_length),
        str(distance_apple)
    )


def calculate_reward(event, old_distance=None, new_distance=None):

    match event:
        case "MOVE":
            return -0.01

        case "EAT":
            return 10

        case "DEATH":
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
            raise ValueError("Événement inconnu")


def get_apple_distance(head, apple):
    return (
        abs(head["x"] - apple["x"])
        + abs(head["y"] - apple["y"])
    )