
from . import q_learning

from .game import init_game, move_snake
from .state import (
    get_state,
    encode_state,
    calculate_reward,
    get_state_v2,
    encode_state_v2
)

from .logger import MarkdownLogger

import time
import statistics

from time import perf_counter
from collections import Counter, defaultdict


SIZE = 8
MAX_STEPS = 3000

DIRECTIONS = ["TOP", "RIGHT", "DOWN", "LEFT"]


# =========================================================
# STATISTIQUES D'UNE PARTIE
# =========================================================

def create_run_stats():

    return {
        "actions": Counter(),
        "events": Counter(),

        "action_rewards": defaultdict(float),
        "action_reward_counts": Counter(),

        "known_states": 0,
        "unknown_states": 0,

        "direction_changes": 0,

        "positive_rewards": 0,
        "negative_rewards": 0,
        "zero_rewards": 0,

        "explorations": 0,
        "exploitations": 0,

        "q_gaps": [],
        "q_values_sum": defaultdict(float),
        "q_values_count": Counter(),

        "apples_eaten": 0,
        "snake_length": 0,

        "last_action": None,
        "last_reward": 0,
        "last_event": None,
        "last_q_values": None,
    }


# =========================================================
# AFFICHAGE DES DÉTAILS D'UNE PARTIE
# =========================================================

def print_run_details(rank, game, category):

    stats = game["stats"]

    print("\n" + "=" * 70)
    print(f"{category} #{rank} | EPISODE {game['episode']}")
    print("=" * 70)

    print("\n--- PERFORMANCE ---")

    print(f"Pommes                 : {game['apples']}")
    print(f"Reward                 : {game['reward']:.2f}")
    print(f"Étapes                 : {game['steps']}")
    print(f"Durée                  : {stats['duration']:.4f} sec")
    print(f"Résultat               : {game['result']}")
    print(f"Longueur du serpent    : {stats['snake_length']}")

    print("\n--- RÉPARTITION DES ACTIONS ---")

    total_actions = sum(stats["actions"].values())

    for action in ("STRAIGHT", "LEFT", "RIGHT"):

        count = stats["actions"][action]

        percentage = (
            count / total_actions * 100
            if total_actions else 0
        )

        average_reward = (
            stats["action_rewards"][action]
            / stats["action_reward_counts"][action]
            if stats["action_reward_counts"][action]
            else 0
        )

        print(
            f"{action:<12}: {count:>4} "
            f"({percentage:5.1f} %) | "
            f"Reward moyenne : {average_reward:8.2f}"
        )

    print(f"Changements direction  : {stats['direction_changes']}")

    print("\n--- ÉVÉNEMENTS ---")

    for event, count in stats["events"].most_common():
        print(f"{event:<20}: {count}")

    print("\n--- APPRENTISSAGE ---")

    print(f"États connus           : {stats['known_states']}")
    print(f"États inconnus         : {stats['unknown_states']}")

    print(
        f"Taux états connus      : "
        f"{stats['known_state_rate'] * 100:.2f} %"
    )

    print(
        f"Taux états inconnus    : "
        f"{stats['unknown_state_rate'] * 100:.2f} %"
    )

    print(f"Explorations           : {stats['explorations']}")
    print(f"Exploitations          : {stats['exploitations']}")

    print("\n--- Q-VALUES ---")

    for action in ("STRAIGHT", "LEFT", "RIGHT"):

        count = stats["q_values_count"][action]

        average = (
            stats["q_values_sum"][action] / count
            if count else 0
        )

        print(f"{action:<12}: {average:.4f}")

    average_gap = (
        sum(stats["q_gaps"]) / len(stats["q_gaps"])
        if stats["q_gaps"] else 0
    )

    print(f"Écart Q moyen          : {average_gap:.4f}")

    print("\n--- RÉCOMPENSES ---")

    print(f"Récompenses positives  : {stats['positive_rewards']}")
    print(f"Récompenses négatives  : {stats['negative_rewards']}")
    print(f"Récompenses nulles     : {stats['zero_rewards']}")

    print("\n--- FIN DE PARTIE ---")

    print(f"Dernière action        : {stats['last_action']}")
    print(f"Dernière récompense    : {stats['last_reward']}")
    print(f"Dernier événement      : {stats['last_event']}")

    print(f"Dernières Q-values     : {stats['last_q_values']}")

    print("=" * 70)


# =========================================================
# CONVERSION DES ACTIONS
# =========================================================

def convert_action(action, current_direction):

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


# =========================================================
# ENCODAGE DE L'ÉTAT
# =========================================================




def get_encoded_state(
    game_map,
    snake_body,
    direction,
    apple_eaten,
    version
):

    match version:

        case "v1":

            state = get_state(
                game_map,
                snake_body,
                direction,
                apple_eaten,
                SIZE
            )

            return encode_state(state)

        case "v2":

            state = get_state_v2(
                game_map,
                snake_body,
                direction,
                SIZE
            )

            return encode_state_v2(state)

        case _:

            raise ValueError(
                f"Version inconnue dans get_encoded_state : {version}"
            )


# =========================================================
# PARTIE COMPLÈTE
# =========================================================

def train_episode(version, training=True):

    game_map, snake_body, direction = init_game()
    print(game_map)

    apple_eaten = 0
    total_reward = 0
    steps = 0

    history_direction = []

    run_stats = create_run_stats()

    start_time = perf_counter()

    state = get_encoded_state(
        game_map,
        snake_body,
        direction,
        apple_eaten,
        version
    )

    done = False
    event = None

    while not done and steps < MAX_STEPS:

        # 1. Connaissance de l'état avant la décision

        if state in q_learning.q_table:
            run_stats["known_states"] += 1
        else:
            run_stats["unknown_states"] += 1

        # 2. Choix de l'action et récupération des Q-values

        decision = q_learning.choose_action(
            state,
            training,
            return_details=True
        )

        action = decision["action"]
        q_values = decision["q_values"]

        run_stats["actions"][action] += 1

        if decision["explored"]:
            run_stats["explorations"] += 1
        else:
            run_stats["exploitations"] += 1

        for q_action, value in q_values.items():

            run_stats["q_values_sum"][q_action] += value
            run_stats["q_values_count"][q_action] += 1

        run_stats["q_gaps"].append(decision["q_gap"])

        run_stats["last_q_values"] = q_values

        if action in ("LEFT", "RIGHT"):
            run_stats["direction_changes"] += 1

        # 3. Conversion de la direction

        new_direction = convert_action(
            action,
            direction
        )

        # 4. Déplacement

        event = move_snake(
            new_direction,
            game_map,
            snake_body
        )

        run_stats["events"][event] += 1
        run_stats["last_event"] = event

        if event == "EAT":
            apple_eaten += 1
            run_stats["apples_eaten"] += 1

        # 5. Récompense

        reward = calculate_reward(event)

        total_reward += reward

        run_stats["action_rewards"][action] += reward
        run_stats["action_reward_counts"][action] += 1

        if reward > 0:
            run_stats["positive_rewards"] += 1

        elif reward < 0:
            run_stats["negative_rewards"] += 1

        else:
            run_stats["zero_rewards"] += 1

        run_stats["last_action"] = action
        run_stats["last_reward"] = reward

        # 6. Fin de partie

        done = event in (
            "WALL_COLLISION",
            "BODY_COLLISION",
            "WIN"
        )

        # 7. Nouvel état

        if done:
            next_state = None

        else:

            next_state = get_encoded_state(
                game_map,
                snake_body,
                new_direction,
                apple_eaten,
                version
            )

        # 8. Apprentissage

        if training:

            q_learning.update_q_table(
                state,
                action,
                reward,
                next_state,
                done
            )

        # 9. Préparation du tour suivant

        state = next_state
        direction = new_direction
        history_direction.append(new_direction)
        steps += 1

    # =====================================================
    # FIN DE PARTIE : CALCUL DES STATISTIQUES
    # =====================================================

    run_stats["snake_length"] = len(snake_body)
    run_stats["duration"] = perf_counter() - start_time

    total_states = (
        run_stats["known_states"]
        + run_stats["unknown_states"]
    )

    run_stats["known_state_rate"] = (
        run_stats["known_states"] / total_states
        if total_states else 0
    )

    run_stats["unknown_state_rate"] = (
        run_stats["unknown_states"] / total_states
        if total_states else 0
    )

    if event not in ("WALL_COLLISION", "BODY_COLLISION", "WIN"):
        result = "TIMEOUT"
    else:
        result = event

    
    print(history_direction)
    return {
        "game_map" : game_map,
        "steps": steps,
        "apples": apple_eaten,
        "reward": total_reward,
        "result": result,
        "stats": run_stats
    }


# =========================================================
# ÉVALUATION
# =========================================================

def evaluate(version, number_episodes):

    q_learning.EPSILON = 0

    q_learning.load_q_table()

    print(
        "Nombre d'états dans la Q_table:",
        len(q_learning.q_table)
    )

    apples_list = []
    rewards_list = []
    steps_list = []

    results_counter = Counter()

    episodes_details = []

    total_apples = 0
    total_reward = 0
    total_steps = 0

    max_apple = 0
    max_reward = float("-inf")
    longest_game = 0

    for i in range(number_episodes):

        result = train_episode(
            version,
            training=False
        )

        apples = result["apples"]
        reward = result["reward"]
        steps = result["steps"]
        end_result = result["result"]

        apples_list.append(apples)
        rewards_list.append(reward)
        steps_list.append(steps)

        # Une seule entrée complète par partie

        episodes_details.append({
            "episode": i + 1,
            "apples": apples,
            "reward": reward,
            "steps": steps,
            "result": end_result,
            "stats": result["stats"]
        })

        total_apples += apples
        total_reward += reward
        total_steps += steps

        results_counter[end_result] += 1

        max_apple = max(max_apple, apples)
        max_reward = max(max_reward, reward)
        longest_game = max(longest_game, steps)

        if (i + 1) % 100 == 0:

            print(
                f"Episode {i + 1}/{number_episodes} | "
                f"Pommes moyennes : {total_apples / (i + 1):.2f} | "
                f"Reward moyenne : {total_reward / (i + 1):.2f}"
            )

    # =====================================================
    # STATISTIQUES GLOBALES
    # =====================================================

    average_apples = total_apples / number_episodes
    average_reward = total_reward / number_episodes
    average_steps = total_steps / number_episodes

    median_apples = statistics.median(apples_list)
    std_apples = statistics.pstdev(apples_list)

    wall_deaths = results_counter["WALL_COLLISION"]
    body_deaths = results_counter["BODY_COLLISION"]
    wins = results_counter["WIN"]

    print("\n" + "=" * 45)
    print("          RAPPORT D'ÉVALUATION")
    print("=" * 45)

    print(f"Parties jouées             : {number_episodes}")
    print(f"États dans la Q-table      : {len(q_learning.q_table)}")

    print("\n--- PERFORMANCE ---")

    print(f"Pommes moyennes            : {average_apples:.2f}")
    print(f"Médiane des pommes         : {median_apples:.2f}")
    print(f"Écart-type des pommes      : {std_apples:.2f}")
    print(f"Record de pommes           : {max_apple}")
    print(f"Reward moyenne             : {average_reward:.2f}")
    print(f"Meilleure reward           : {max_reward:.2f}")

    print("\n--- SURVIE ---")

    print(f"Étapes moyennes            : {average_steps:.2f}")
    print(f"Partie la plus longue      : {longest_game}")

    print(
        f"Pommes par étape           : "
        f"{total_apples / total_steps if total_steps else 0:.4f}"
    )

    print("\n--- FIN DES PARTIES ---")

    for result_name, count in results_counter.most_common():

        percentage = count / number_episodes * 100

        print(
            f"{result_name:<20} : "
            f"{count:>5} ({percentage:5.1f} %)"
        )

    print("\n--- TAUX DE COLLISION ---")

    print(
        f"Collision mur              : "
        f"{wall_deaths / number_episodes * 100:.2f} %"
    )

    print(
        f"Collision corps            : "
        f"{body_deaths / number_episodes * 100:.2f} %"
    )

    print(
        f"Victoires                  : "
        f"{wins / number_episodes * 100:.2f} %"
    )

    # =====================================================
    # CLASSEMENT TOP 10 / FLOP 10
    # =====================================================

    ranking = sorted(
        episodes_details,
        key=lambda game: (
            game["apples"],
            game["reward"],
            game["steps"]
        )
    )

    best_games = ranking[-1:][::-1]
    worst_games = ranking[:1]

    print("\n" + "=" * 70)
    print("                 MEILLEURE PARTIE")
    print("=" * 70)

    for rank, game in enumerate(best_games, 1):

        print_run_details(
            rank,
            game,
            "MEILLEURE PARTIE"
        )

    print("\n" + "=" * 70)
    print("                   PIRES PARTIE")
    print("=" * 70)

    for rank, game in enumerate(worst_games, 1):
        
        print_run_details(
            rank,
            game,
            "PIRE PARTIE"
        )

    return {
        "episodes": number_episodes,
        "states": len(q_learning.q_table),

        "average_apples": average_apples,
        "median_apples": median_apples,
        "std_apples": std_apples,
        "max_apples": max_apple,

        "average_reward": average_reward,
        "average_steps": average_steps,

        "apples_per_step": (
            total_apples / total_steps
            if total_steps else 0
        ),

        "wall_death_rate": wall_deaths / number_episodes,
        "body_death_rate": body_deaths / number_episodes,
        "win_rate": wins / number_episodes,

        "best_games": best_games,
        "worst_games": worst_games
    }


# =========================================================
# ENTRAÎNEMENT
# =========================================================

def train(version: str, number_episodes: int) -> None:

    q_learning.load_q_table()
    number_state_pre = len(q_learning.q_table)
    total_apples = 0

    for episode in range(1, number_episodes + 1):

        result = train_episode(
            version,
            training=True
        )

        total_apples += result["apples"]

        q_learning.decay_epsilon()

        iterator = 5000

        if episode % iterator == 0:

            q_learning.save_q_table()

            average = total_apples / iterator

            print(
                f"Episode {episode} | "
                f"Moyenne pommes : {average:.2f} | "
                f"Epsilon : {q_learning.EPSILON:.4f}"
            )

            total_apples = 0

    q_learning.save_q_table()

    print("Nombre d'états appris dans la session de ", number_episodes," : ",  len(q_learning.q_table) - number_state_pre)
    print("=" * 130)
    print("Entraînement terminé")
    print("=" * 130 )

# =========================================================
# MAIN
# =========================================================

if __name__ == "__main__":

    start = time.perf_counter()

    with MarkdownLogger(
        "logs/training_log.md",
        title="Snake AI - V1"
    ):

        for i in range(1): #Boucle pour lancer plusieurs session d'entrainements 

            #train("v1", 100_000)

            evaluate("v1", 1)

            duration = time.perf_counter() - start

            minutes = int(duration // 60)
            seconds = duration % 60

            q_learning.EPSILON = 1

            print(
                f"\nDurée : {minutes} min {seconds:.2f} sec"
            )
