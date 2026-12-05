
import { useState } from "react";
import type { Direction, Position } from "../types/game";

export const useSnake = (
    initialPosition: Position,
    onAppleEaten: (newSnakePosition: Position[]) => void
) => {
    const [snakePosition, setSnakePosition] = useState<Position[]>([
        initialPosition
    ]);

    const moveSnake = (
        direction: Direction,
        applePosition: Position | null
    ) => {
        if (!direction) return;

        const head = snakePosition[0];
        const newHead = { ...head };

        switch (direction) {
            case "TOP": newHead.y -= 1; break;
            case "DOWN": newHead.y += 1; break;
            case "LEFT": newHead.x -= 1; break;
            case "RIGHT": newHead.x += 1; break;
        }

        const appleEaten =
            applePosition !== null &&
            newHead.x === applePosition.x &&
            newHead.y === applePosition.y;

        const newSnake = [
            newHead,
            ...snakePosition.slice(0, appleEaten ? undefined : -1)
        ];

        setSnakePosition(newSnake);

        if (appleEaten) {
            onAppleEaten(newSnake);
        }
    };

    return {
        snakePosition,
        moveSnake
    };
};

