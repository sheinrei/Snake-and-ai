from .game import init_game, move_snake
from .q_learning import choose_action, load_q_table
from .training import get_encoded_state, convert_action




def play_one(version, training=False):


    load_q_table()

    game_map, snake_body, direction = init_game()

    apple_eaten = 0
    total_reward = 0
    steps = 0



    state = get_encoded_state(
        game_map,
        snake_body,
        direction,
        apple_eaten,
        version
    )

    collection_game_map = []

    done = False
    event = None

    while not done and steps < 5000:

        decision = choose_action(
            state,
            training,
            return_details=True
        )

        action = decision["action"]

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


        if event == "EAT":
            apple_eaten += 1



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

        # Mise à jours de la collection de la map
        collection_game_map.append(game_map)

        # 9. Préparation du tour suivant

        state = next_state
        direction = new_direction

        steps += 1

    # =====================================================
    # FIN DE PARTIE : CALCUL DES STATISTIQUES
    # =====================================================




    if event not in ("WALL_COLLISION", "BODY_COLLISION", "WIN"):
        result = "TIMEOUT"
    else:
        result = event

    print(f" Résultats de la partie : \n Steps : {steps} \n Pommes : {apple_eaten} \n Issus : {result}")

    return {
        "steps": steps,
        "apples": apple_eaten,
        "result": result,
        "data" : collection_game_map
    }




if __name__ == "__main__":
    play_one("v1", False)
