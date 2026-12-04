import type { Position } from "../types/game";




export const initSnakeMap = (mapSize: number): Position[] => {
    return Array.from({ length: mapSize * mapSize }, (_, index) => ({
      x: index % mapSize,
      y: Math.floor(index / mapSize),
    }));
  };




export const randomSpawnSnake = (size:number) : Position=>{
    return {
        x : Math.floor(Math.random() * size),
        y : Math.floor(Math.random() * size)
    }
}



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
    ).filter(
      position =>
        !snakePosition.some(
          snake =>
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
