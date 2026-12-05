import { useState } from "react";
import type { Direction, Position } from "../types/game";





interface ReturnMove {
    snakePosition: Position[];
    killed: boolean;
}




export const useSnake = (
    initialPosition: Position,
    onAppleEaten: (newSnakePosition: Position[]) => void
    ) => {
    const [snakePosition, setSnakePosition] = useState<Position[]>([
        initialPosition
    ]);

    const moveSnake = (
        direction: Direction,
        applePosition: Position | null,
        mapSize : number,
        setNumberHit : React.Dispatch<React.SetStateAction<number>>
    ): ReturnMove => {
        if (!direction)return { snakePosition, killed: false };

        const head = snakePosition[0];
        const newHead = { ...head };
        
        
        
        switch (direction) {
            case "TOP": newHead.y -= 1; break;
            case "DOWN": newHead.y += 1; break;
            case "LEFT": newHead.x -= 1; break;
            case "RIGHT": newHead.x += 1; break;
        }
        
        //detection hors de la map
        const detectOutMap =
        newHead.x < 0 ||
        newHead.y < 0 ||
        newHead.x >= mapSize ||
        newHead.y >= mapSize;
        if (detectOutMap)return { snakePosition, killed: true };
        
        if(newHead !== head)setNumberHit((prev)=> prev + 1 )

        
        const appleEaten =
            applePosition !== null &&
            newHead.x === applePosition.x &&
            newHead.y === applePosition.y;

        const newSnake = [
            newHead,
            ...snakePosition.slice(0, appleEaten ? undefined : -1)
        ];

        // Détection collision avec son corp
        const detectKilledItSelf = newSnake
            .slice(1)
            .some(segment =>
                segment.x === newHead.x &&
                segment.y === newHead.y
            );

        if (detectKilledItSelf)return { snakePosition, killed: true };
        setSnakePosition(newSnake);
        if (appleEaten)onAppleEaten(newSnake);

        return {
            snakePosition: newSnake,
            killed: false
        };
    };

    const resetSnake = (newPosition:Position)=>{
        setSnakePosition([newPosition])
    }

    return {
        snakePosition,
        moveSnake,
        resetSnake
    };
};