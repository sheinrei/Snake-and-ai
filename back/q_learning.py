
import random
import json
import os
from time import perf_counter


# =========================
# CONFIGURATION
# =========================

ACTIONS = ("STRAIGHT", "LEFT", "RIGHT")

ALPHA = 0.1          # Vitesse d'apprentissage
GAMMA = 0.9          # Importance des récompenses futures

EPSILON = 1   # Probabilité initiale d'exploration
EPSILON_MIN = 0.04 # Exploration minimale
EPSILON_DECAY = 0.99995  # Diminution progressive 

Q_TABLE_FILE = "q_table.json"


# =========================
# Q-TABLE
# =========================

q_table = {}



def make_hashable(value):
    """
    Convertit récursivement les listes en tuples
    pour rendre un état utilisable comme clé de dictionnaire.
    """
    if isinstance(value, list):
        return tuple(make_hashable(item) for item in value)

    return value



def get_q_values(state, create=True):

    if state not in q_table:
        if not create:
            return {
                action: 0.0 for action in ACTIONS
            }

        q_table[state] = {
            action: 0.0 for action in ACTIONS
        }

    return q_table[state]

# =========================
# CHOIX D'UNE ACTION
# =========================

def choose_action(state, training=True, return_details=False):
    """
    Choisit une action avec la stratégie epsilon-greedy.

    return_details permet de récupérer les Q-values
    et les informations sur la décision.
    """

    values = get_q_values(state, create=training)
    # Exploration
    explored = random.random() < EPSILON if training else False

    if explored:
        action = random.choice(ACTIONS)
    else:
        best_value = max(values.values())

        best_actions = [
            action
            for action, value in values.items()
            if value == best_value
        ]

        action = random.choice(best_actions)

    if not return_details:
        return action

    return {
        "action": action,
        "q_values": dict(values),
        "explored": explored,
        "best_value": max(values.values()),
        "q_gap": (
            sorted(values.values(), reverse=True)[0]
            - sorted(values.values(), reverse=True)[1]
            if len(values) > 1 else 0
        )
    }

# =========================
# APPRENTISSAGE
# =========================

def update_q_table(state, action, reward, next_state, done):
    """
    Met à jour la valeur Q d'une action après une transition.

    state      : état avant l'action
    action     : action effectuée
    reward     : récompense obtenue
    next_state : état après l'action
    done       : indique si la partie est terminée
    """

    current_values = get_q_values(state, )

    current_q = current_values[action]

    # Si la partie est terminée, aucune récompense future.
    if done:
        target = reward

    else:
        next_values = get_q_values(next_state)

        best_future_q = max(next_values.values())

        target = reward + GAMMA * best_future_q

    # Formule Q-learning
    current_values[action] += ALPHA * (target - current_q)


# =========================
# DIMINUTION D'EPSILON
# =========================

def decay_epsilon():
    """
    Diminue progressivement le taux d'exploration.
    """

    global EPSILON

    EPSILON = max(
        EPSILON_MIN,
        EPSILON * EPSILON_DECAY
    )


# =========================
# SAUVEGARDE
# =========================



def save_q_table():
    """
    Sauvegarde directement la Q-table dans le JSON.
    Écriture progressive pour limiter la consommation mémoire.
    """

    encoder = json.JSONEncoder(
        separators=(",", ":"),
        ensure_ascii=False
    )

    with open(
        Q_TABLE_FILE,
        "w",
        encoding="utf-8",
        buffering=1024 * 1024
    ) as file:

        file.write("[")

        for index, (state, actions) in enumerate(q_table.items()):

            if index > 0:
                file.write(",")

            item = {
                "state": state,
                "actions": actions
            }

            for chunk in encoder.iterencode(item):
                file.write(chunk)

        file.write("]")

    print(f"Q-table sauvegardée : {len(q_table)} états.")




# =========================
# CHARGEMENT
# =========================

def load_q_table():
    """
    Charge une Q-table existante.
    Si aucun fichier n'existe, conserve une table vide.
    """
    start_time = perf_counter()
    global q_table

    if not os.path.exists(Q_TABLE_FILE):
        q_table = {}
        return
    

    with open(Q_TABLE_FILE, "r", encoding="utf-8") as file:
        data = json.load(file)

    q_table = {}

    for item in data:

        # JSON transforme les tuples en listes.
        # On reconstruit donc un tuple pour retrouver
        # des clés utilisables dans notre dictionnaire.
        state = make_hashable(item["state"])

        q_table[state] = item["actions"]

    end_time = perf_counter();
    total_time = end_time - start_time

    print(f"Chargement de la Q table : {total_time:.2f} secondes")
