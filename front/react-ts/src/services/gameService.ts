
import type { Position, MapData, CellType } from "../types/game";



// Initialisation de la map
export const initSnakeMap = (mapSize: number): MapData[] => {
  return Array.from({ length: mapSize * mapSize }, (_, index) => ({
    cellType: "EMPTY",
    coordinate: {
      x: index % mapSize,
      y: Math.floor(index / mapSize),
    }
  }));
};



// Génération d'une position aléatoire pour le snake
export const randomSpawnSnake = (size: number): Position => {
  return {
    x: Math.floor(Math.random() * size),
    y: Math.floor(Math.random() * size)
  };
};



// Génération d'une position aléatoire pour la pomme
export const randomSpawnApple = (
  snakePosition: Position[],
  mapSize: number
): Position | null => {

  const availablePositions = Array.from(
    { length: mapSize * mapSize },
    (_, index): Position => ({
      x: index % mapSize,
      y: Math.floor(index / mapSize),
    })
  ).filter(position =>
    !snakePosition.some(snake =>
      snake.x === position.x &&
      snake.y === position.y
    )
  );

  if (availablePositions.length === 0) return null;

  const randomIndex = Math.floor(
    Math.random() * availablePositions.length
  );

  return availablePositions[randomIndex];
};





// Mise à jour des types de cellules sur la map
export const updateSnakeMap = (
  map: MapData[],
  snakePosition: Position[],
  applePosition: Position | null
): MapData[] => {

  return map.map(cell => {
    const isSnake = snakePosition.some(
      position =>
        position.x === cell.coordinate.x &&
        position.y === cell.coordinate.y
    );

    const isApple =
      applePosition?.x === cell.coordinate.x &&
      applePosition?.y === cell.coordinate.y;

    let cellType: CellType = "EMPTY";

    if (isApple) {
      cellType = "APPLE";
    } else if (isSnake) {
      const isHead =
        snakePosition[0].x === cell.coordinate.x &&
        snakePosition[0].y === cell.coordinate.y;

      cellType = isHead ? "HEAD" : "SNAKE";
    }

    return {
      ...cell,
      cellType
    };
  });
};




export const detectSnakeKilled = (
  gameMap:MapData[],
) : boolean=>{

  console.log(gameMap)
  
  const snakeHead = gameMap.filter((item)=>item.cellType == "HEAD")
  if(!snakeHead.length) return true 

  return false

/*
  gameMap.forEach((item)=>{

    const x = item.coordinate.x;
    const y = item.coordinate.y;    

  })
    */

}