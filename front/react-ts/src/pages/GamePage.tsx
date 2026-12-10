import { useState, useCallback, useEffect } from "react";
//Services
import {
  randomSpawnSnake,
  randomSpawnApple,
  initSnakeMap,
  updateSnakeMap,
} from "../services/gameService";
//hooks
import { useKeyboard } from "../hooks/useKeyboard";
import { useGameLoop } from "../hooks/useGameLoop";
import { useSnake } from "../hooks/useSnake";
//components
import { MapGame } from "../components/game/MapGame";
//types
import type { Direction, Position } from "../types/game";
import { ScoringTab } from "../components/game/ScoringTab";
import { ConfigGameInterface } from "../components/game/ConfigGameInterface";

import { map_init, run_directions } from "../data/run";

const CONFIG = {
  gameSpeed: 200,
  mapSize: 8,
};

export const GamePage = () => {
  // === CONFIGURATION ===
  const [mapSize, setMapSize] = useState<number>(CONFIG.mapSize);

  // === ÉTAT DU JEU ===
  const [isRunning, setIsRunning] = useState<boolean>(true);
  const [direction, setDirection] = useState<Direction>(null);
  const [victory, setVictory] = useState<boolean>(false);
  const [numberAppleEating, setNumberAppleEating] = useState<number>(0);
  const [isKilled, setIsKilled] = useState<boolean>(false);
  const [numberMove, setNumberMove] = useState<number>(0);
  const [gameSpeed, setGameSpeed] = useState<number>(CONFIG.gameSpeed);

  // === INIT DU SNAKE ===
  const [positionSpawnSnake, setPositionSpawnSnake] = useState<Position>(() =>
    randomSpawnSnake(mapSize),
  );

  // === INITIALISATION DE LA POMME ===
  const [appleSpawnPosition, setAppleSpawnPosition] = useState<Position | null>(
    () => randomSpawnApple([positionSpawnSnake], mapSize),
  );

  const [runIa, setRunIa] = useState<boolean>(true);

  // === ACTION EAT APPLE ===
  const onAppleEaten = useCallback(
    (newSnakePosition: Position[]) => {
      setNumberAppleEating((prev) => prev + 1);
      setAppleSpawnPosition(randomSpawnApple(newSnakePosition, mapSize));
    },
    [mapSize],
  );

  // === GESTION DU SNAKE ===
  const { snakePosition, moveSnake, resetSnake } = useSnake(
    positionSpawnSnake,
    onAppleEaten,
  );

  // === GESTION DU CLAVIER ===
  const handleDirection = useCallback((newDirection: Direction) => {
    setDirection(newDirection);
  }, []);

  if (!runIa) {
    useKeyboard(handleDirection);
  } else {
  }

  // === RÉINITIALISATION LORS DU CHANGEMENT DE MAP ===
  const handleReset = useCallback(() => {
    setIsRunning(true);
    setVictory(false);
    setNumberAppleEating(0);
    setDirection(null);
    setIsKilled(false);
    setNumberMove(0);

    const newSnakePosition = randomSpawnSnake(mapSize);
    setPositionSpawnSnake(newSnakePosition);
    resetSnake(newSnakePosition);
    setAppleSpawnPosition(randomSpawnApple([newSnakePosition], mapSize));
  }, [mapSize]);
  useEffect(() => handleReset(), [handleReset]);

  // === DÉTECTION DE LA VICTOIRE ===
  useEffect(() => {
    if (appleSpawnPosition === null) {
      //setIsRunning(false);
      setVictory(true);
      setDirection(null);
    }
  }, [appleSpawnPosition]);

  // === ACTUALISATION DE LA MAP ===
  const mapGame = !runIa
    ? updateSnakeMap(initSnakeMap(mapSize), snakePosition, appleSpawnPosition)
    : map_init;

  // ============ IA ============

  // === GAME LOOP ===
  if (!runIa) {
    useGameLoop(
      () => {
        const result = moveSnake(
          direction,
          appleSpawnPosition,
          mapSize,
          setNumberMove,
        );
        if (result.killed) {
          setIsKilled(true);
          setIsRunning(false);
          setDirection(null);
        }
      },
      gameSpeed,
      isRunning,
    );
  } else {
    useEffect(() => {
      setInterval(() => {
        for (let i = 0; i < run_directions.length; i++) {
          moveSnake(run_directions[i]);
        }
      }, 1000);
    });
  }

  // === COULEURS DES CELLULES ===

  return (
    <div className="flex flex-col justify-center items-center gap-4">
      {/* CONFIGURATION */}
      <div>
        <ScoringTab numberApple={numberAppleEating} numberMove={numberMove} />
      </div>

      {/* VICTOIRE */}
      {victory && <div>VICTOIRE</div>}

      <button onClick={() => setRunIa((prev) => !prev)}>
        {runIa ? "Manuel" : "IA"}
      </button>

      {/* MAP DU JEU*/}
      <div className="flex gap-8">
        <MapGame
          mapData={mapGame}
          mapSize={mapSize}
          isKilled={isKilled}
          appleEaten={numberAppleEating}
          handleReset={handleReset}
          direction={direction}
        />

        <ConfigGameInterface
          setMapSize={setMapSize}
          setSpeedGame={setGameSpeed}
          mapSize={mapSize}
          speedGame={gameSpeed}
        />
      </div>
    </div>
  );
};
