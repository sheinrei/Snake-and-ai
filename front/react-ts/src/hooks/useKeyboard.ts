import { useEffect } from "react"
import type { Direction } from "../types/game";

export const useKeyboard = (
    onDirectionChange: (direction: Direction) => void
) => {
    useEffect(
        () => {
            const handleKeyDown = (event: KeyboardEvent) => {
                const keys: Record<string, Direction> = {
                    ArrowUp: "TOP",
                    ArrowDown: "DOWN",
                    ArrowLeft: "LEFT",
                    ArrowRight: "RIGHT",
                    z: "TOP",
                    s: "DOWN",
                    q: "LEFT",
                    d: "RIGHT",
                }
                const direction = keys[event.key]
                if (direction) {
                    event.preventDefault();
                    onDirectionChange(direction)
                }
            };


            window.addEventListener("keydown", handleKeyDown)

            return () => window.removeEventListener("keydown", handleKeyDown)
        }, [onDirectionChange])
}