
import random
import json
import os


# =========================
# CONFIGURATION
# =========================

ACTIONS = ("STRAIGHT", "LEFT", "RIGHT")

ALPHA = 0.1          # Vitesse d'apprentissage
GAMMA = 0.9          # Importance des récompenses futures

EPSILON = 1      # Probabilité initiale d'exploration
EPSILON_MIN = 0.05   # Exploration minimale
EPSILON_DECAY = 0.99995  # Diminution progressive

Q_TABLE_FILE = "q_table.json"


# =========================
# Q-TABLE
# =========================

q_table = {}


def get_q_values(state):
    """
    Récupère les valeurs Q d'un état.
    Si l'état n'existe pas, initialise ses actions à 0.
    """

    if state not in q_table:
        q_table[state] = {
            action: 0.0 for action in ACTIONS
        }

    return q_table[state]


# =========================
# CHOIX D'UNE ACTION
# =========================

def choose_action(state):
    """
    Choisit une action avec la stratégie epsilon-greedy.

    Exploration :
        Choisit une action aléatoire.

    Exploitation :
        Choisit l'action avec la meilleure valeur Q.
    """

    values = get_q_values(state)

    # Exploration
    if random.random() < EPSILON:
        return random.choice(ACTIONS)

    # Exploitation
    best_value = max(values.values())

    # Plusieurs actions peuvent avoir la même valeur.
    # On en choisit une aléatoirement pour éviter les biais.
    best_actions = [
        action
        for action, value in values.items()
        if value == best_value
    ]

    return random.choice(best_actions)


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

    current_values = get_q_values(state)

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
    Sauvegarde la Q-table dans un fichier JSON.

    Les états étant des tuples, on les convertit
    en chaînes JSON pour pouvoir les stocker.
    """

    data = []

    for state, actions in q_table.items():

        data.append({
            "state": state,
            "actions": actions
        })

    with open(Q_TABLE_FILE, "w", encoding="utf-8") as file:
        json.dump(data, file, indent=4)


# =========================
# CHARGEMENT
# =========================

def load_q_table():
    """
    Charge une Q-table existante.
    Si aucun fichier n'existe, conserve une table vide.
    """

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
        state = tuple(item["state"])

        q_table[state] = item["actions"]
