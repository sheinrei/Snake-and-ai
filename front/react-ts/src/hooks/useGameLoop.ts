
import { useCallback, useEffect, useRef } from "react"

export const useGameLoop = (
    (
        callback: () => void,
        speed: number,
        isRunning : boolean
    ) => {

        const callbackRef = useRef(callback)
        callbackRef.current = callback

        useEffect(()=>{
            
            if(!isRunning) return
            const interval = setInterval(callback, speed);
            return ()=> clearInterval(interval)


        }, [callback, speed, isRunning])
    })