


//Hook pour remettre le jeu à 0

import type React from "react";


interface HookProps{
    setIsRunning : React.Dispatch<React.SetStateAction<boolean>>;
    setIsKilled : React.Dispatch<React.SetStateAction<boolean>>
}

export const useGameReset = ()=>{

    const reset = ({
        setIsRunning,
        setIsKilled
    }:HookProps)=>{
        setIsRunning(false)
        setIsKilled(false);
    }

    return {
        reset
    }
}