
import { useState, useCallback, useEffect } from "react";
import { useKeyboard } from "../hooks/useKeyboard";
import {
  randomSpawnSnake,
  randomSpawnApple,
  initSnakeMap,
} from "../services/gameService";
import type { Direction, Position, CellType } from "../types/game";

export const GamePage = () => {
  // === PRÉPARATION DE LA MAP ===
  const [mapSize, setMapSize] = useState<number>(5);

  const mapTotalSize = mapSize ** 2;
  const mapGame: Position[] = initSnakeMap(mapSize);

  // === INITIALISATION DU JEU ===
  const [gameRunning, setGameRunning] = useState<boolean>(false);
  const [direction, setDirection] = useState<Direction>(null);
  const [victory, setVictory] = useState<boolean>(false);
  const [numberAppleEating, setNumberAppleEating] = useState<number>(0);

  useEffect(() => {
    console.log(gameRunning ? "Le jeu tourne" : "Le jeu s'arrête !");
  }, [gameRunning]);

  // === SPAWN DU SERPENT ===
  const [positionSpawnSnake, setPositionSpawnSnake] =
    useState<Position>(() => randomSpawnSnake(mapSize));

  useEffect(() => {
    setPositionSpawnSnake(randomSpawnSnake(mapSize));
    setAppleSpawnPosition(randomSpawnApple(snakePosition, mapSize))
  }, [mapSize]);

  // Pour le moment, le serpent ne possède qu'une seule case.
  const snakePosition: Position[] = [positionSpawnSnake];

  // === SPAWN DE LA POMME ===
  const [appleSpawnPosition, setAppleSpawnPosition] =
    useState<Position | null>(() =>
      randomSpawnApple(snakePosition, mapSize)
    );

  // === GESTION DU CLAVIER ===
  const handleDirection = useCallback((newDirection: string) => {
    console.log(newDirection);
  }, []);

  useKeyboard(handleDirection);

  // === DÉTECTION DES CELLULES ===
  const getCellType = (cellPosition: Position): CellType => {
    // Détection de la pomme
    if (
      appleSpawnPosition &&
      cellPosition.x === appleSpawnPosition.x &&
      cellPosition.y === appleSpawnPosition.y
    ) {
      return "apple";
    }

    // Détection du serpent
    const snakeIndex = snakePosition.findIndex(
      (snake) =>
        snake.x === cellPosition.x &&
        snake.y === cellPosition.y
    );

    if (snakeIndex === 0) return "head";
    if (snakeIndex !== -1) return "snake";

    return "empty";
  };

  // === COULEURS DES CELLULES ===
  const cellColors: Record<CellType, string> = {
    empty: "bg-slate-700",
    snake: "bg-green-500",
    head: "bg-green-300",
    apple: "bg-red-400",
  };


  // === DÉTECTION DE LA VICTOIRE ===
  useEffect(() => {
    if (appleSpawnPosition === null) {
      setGameRunning(false);
      setVictory(true);
      setDirection(null);
    }
  }, [appleSpawnPosition]);

  console.log(direction)
  return (
    <div className="flex flex-col justify-center items-center gap-4">
      <span>Bonjour</span>

      {/* Configuration */}
      <div>
        <span>Configuration</span>
        <br />

        <label htmlFor="mapSize">Taille de la map </label>

        <input
          value={mapSize}
          min={5}
          max={20}
          onChange={(e) => setMapSize(Number(e.target.value))}
          type="number"
          id="mapSize"
          className="bg-white text-black w-12 text-center"
        />

        <br />

        <button onClick={() => setGameRunning(!gameRunning)}>
          {gameRunning ? "Pause" : "Démarrer"}
        </button>

        <div>
          Nombre de pommes mangées : {numberAppleEating}
        </div>
      </div>

      {/* Victoire */}
      {victory && (
        <div>
          VICTOIRE
        </div>
      )}

      {/* Rendu de la map */}
      <section
        className="grid gap-1 border border-slate-600 p-1 w-fit"
        style={{
          gridTemplateColumns: `repeat(${mapSize}, 40px)`,
        }}
      >
        {mapGame.map((item, index) => {
          const cellType = getCellType(item);

          return (
            <div
              key={index}
              className={`h-[40px] w-[40px] rounded flex items-center justify-center ${cellColors[cellType]}`}
            >
              {
              /* cellType === "empty"
                ? `${item.x}/${item.y}`
                : "" 
                */
                }
            </div>
          );
        })}
      </section>
    </div>
  );
};
