
from . import q_learning

from .main import init_game, move_snake
from .state import get_state, encode_state, calculate_reward

SIZE = 8
MAX_STEPS = 5000


# Directions dans le sens horaire
DIRECTIONS = ["TOP", "RIGHT", "DOWN", "LEFT"]


def convert_action(action, current_direction):
    """
    Convertit une action relative en direction absolue.
    """

    index = DIRECTIONS.index(current_direction)

    match action:
        case "STRAIGHT":
            new_index = index

        case "LEFT":
            new_index = (index - 1) % 4

        case "RIGHT":
            new_index = (index + 1) % 4

        case _:
            raise ValueError(f"Action inconnue : {action}")

    return DIRECTIONS[new_index]


def get_encoded_state(game_map, snake_body, direction, apple_eaten):
    """
    Récupère et encode l'état actuel du jeu.
    """

    state = get_state(
        game_map,
        snake_body,
        direction,
        apple_eaten,
        SIZE
    )

    return encode_state(state)


def train_episode():
    """
    Lance une partie complète d'entraînement.
    """

    # Initialisation du jeu
    game_map, snake_body, direction = init_game()

    apple_eaten = 0
    total_reward = 0
    steps = 0

    # État initial
    state = get_encoded_state(
        game_map,
        snake_body,
        direction,
        apple_eaten
    )
    current_state = get_state(
        game_map,
        snake_body,
        direction,
        apple_eaten,
        SIZE
    )

    done = False

    while not done and steps < MAX_STEPS:

        # 1. L'IA choisit une action relative
        action = q_learning.choose_action(state)

        # 2. Conversion en direction absolue
        new_direction = convert_action(action, direction)

        # 3. Déplacement du serpent
        event = move_snake(
            new_direction,
            game_map,
            snake_body
        )

        # 4. Mise à jour du compteur de pommes
        if event == "EAT":
            apple_eaten += 1

        # 5. Calcul de la récompense
        reward = calculate_reward(event)

        total_reward += reward

        # 6. Détection de fin de partie
        done = event in ("DEATH", "WIN")

        # 7. Récupération du nouvel état
        if done:
            next_state = None
        else:
            next_state = get_encoded_state(
                game_map,
                snake_body,
                new_direction,
                apple_eaten
            )

        # 8. Apprentissage
        q_learning.update_q_table(
            state,
            action,
            reward,
            next_state,
            done
        )

        # 9. Préparation du prochain tour
        state = next_state
        direction = new_direction

        steps += 1

    return {
        "steps": steps,
        "apples": apple_eaten,
        "reward": total_reward,
        "result": (
            "WIN" if event == "WIN"
            else "DEATH" if event == "DEATH"
            else "TIMEOUT"
        )
    }


def train(number_episodes):

    # Chargement d'une éventuelle ancienne Q-table
    q_learning.load_q_table()

    for episode in range(1, number_episodes + 1):

        result = train_episode()

        # Diminution de l'exploration
        q_learning.decay_epsilon()

        if episode % 100 == 0:
            print(
                f"Episode {episode} | "
                f"Pommes : {result['apples']} | "
                f"Étapes : {result['steps']} | "
                f"Récompense : {result['reward']:.2f} | "
                f"Epsilon : {q_learning.EPSILON:.3f}"
            )

        # Sauvegarde périodique
        if episode % 100 == 0:
            q_learning.save_q_table()

    # Sauvegarde finale
    q_learning.save_q_table()
    total_apples = 0

    for episode in range(number_episodes):
        result = train_episode()

        total_apples += result["apples"]

        if (episode + 1) % 100 == 0:
            average_apples = total_apples / (episode + 1)
            print(f"Moyenne de pommes : {average_apples:.2f}")

    print('Entrainement finit')


if __name__ == "__main__":
    train(300000)