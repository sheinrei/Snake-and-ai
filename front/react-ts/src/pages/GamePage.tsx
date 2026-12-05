
import { useState, useCallback, useEffect } from "react";
import { useKeyboard } from "../hooks/useKeyboard";
import {
  randomSpawnSnake,
  randomSpawnApple,
  initSnakeMap,
  updateSnakeMap,
} from "../services/gameService";
import { useGameLoop } from "../hooks/useGameLoop";
import type { Direction, Position, CellType } from "../types/game";
import { useSnake } from "../hooks/useSnake";

const CONFIG = {
  gameSpeed: 500,
};

export const GamePage = () => {

  // === CONFIGURATION ===
  const [mapSize, setMapSize] = useState<number>(5);

  // === ÉTAT DU JEU ===
  const [isRunning, setIsRunning] = useState<boolean>(false);
  const [direction, setDirection] = useState<Direction>(null);
  const [victory, setVictory] = useState<boolean>(false);
  const [numberAppleEating, setNumberAppleEating] = useState<number>(0);

  // === INIT DU SNAKE ===
  const [positionSpawnSnake, setPositionSpawnSnake] =
    useState<Position>(() => randomSpawnSnake(mapSize));

  // === INITIALISATION DE LA POMME ===
  const [appleSpawnPosition, setAppleSpawnPosition] =
    useState<Position | null>(() =>
      randomSpawnApple([positionSpawnSnake], mapSize)
    );

  // === ACTION EAT APPLE ===
  const onAppleEaten = useCallback((newSnakePosition: Position[]) => {
    setNumberAppleEating(prev => prev + 1);

    setAppleSpawnPosition(
      randomSpawnApple(newSnakePosition, mapSize)
    );
  }, [mapSize]);

  // === GESTION DU SNAKE ===
  const { snakePosition, moveSnake } = useSnake(
    positionSpawnSnake,
    onAppleEaten
  );

  // === GESTION DU CLAVIER ===
  const handleDirection = useCallback((newDirection: Direction) => {
    setDirection(newDirection);
  }, []);

  useKeyboard(handleDirection);

  // === RÉINITIALISATION LORS DU CHANGEMENT DE MAP ===
  useEffect(() => {
    setIsRunning(false);
    setVictory(false);
    setNumberAppleEating(0);
    setDirection(null);

    const newSnakePosition = randomSpawnSnake(mapSize);

    setPositionSpawnSnake(newSnakePosition);
    setAppleSpawnPosition(
      randomSpawnApple([newSnakePosition], mapSize)
    );

  }, [mapSize]);

  // === DÉTECTION DE LA VICTOIRE ===
  useEffect(() => {
    if (appleSpawnPosition === null) {
      setIsRunning(false);
      setVictory(true);
      setDirection(null);
    }
  }, [appleSpawnPosition]);

  // === ACTUALISATION DE LA MAP ===
  const mapGame = updateSnakeMap(
    initSnakeMap(mapSize),
    snakePosition,
    appleSpawnPosition
  );

  // === GAME LOOP ===
  useGameLoop(() => {
    moveSnake(direction, appleSpawnPosition);
  }, CONFIG.gameSpeed, isRunning);

  // === COULEURS DES CELLULES ===
  const cellColors: Record<CellType, string> = {
    EMPTY: "bg-slate-700",
    SNAKE: "bg-purple-500",
    HEAD: "bg-green-300",
    APPLE: "bg-red-400",
  };

  return (
    <div className="flex flex-col justify-center items-center gap-4">

      <span>Bonjour</span>

      {/* CONFIGURATION */}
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

        <button
          className="bg-white text-black rounded-lg px-2"
          onClick={() => setIsRunning(prev => !prev)}
          disabled={victory}
        >
          {isRunning ? "Pause" : "Démarrer"}
        </button>

        <div>
          Nombre de pommes mangées : {numberAppleEating}
        </div>
      </div>

      {/* VICTOIRE */}
      {victory && (
        <div>
          VICTOIRE
        </div>
      )}

      {/* MAP */}
      <section
        className="grid gap-1 border border-slate-600 p-1 w-fit"
        style={{
          gridTemplateColumns: `repeat(${mapSize}, 40px)`,
        }}
      >
        {mapGame.map((item, index) => (
          <div
            key={index}
            className={`h-[40px] w-[40px] rounded flex items-center justify-center ${cellColors[item.cellType]}`}
          >
            {item.cellType === "EMPTY" ? "." : ""}
          </div>
        ))}
      </section>

    </div>
  );
};
