import {useEffect} from "react"


export const useKeyboard = (
    onDirectionChange : (direction : string)=>void
)=>{
    useEffect(
        ()=>{
            console.log("Déclanhement du hook")
            const handleKeyDown = (event : KeyboardEvent)=>{
                console.log("Changement de direction : ", event.key)
                const keys : Record<string,string> =  {
                    ArrowUp : "UP",
                    ArrowDown : "DOWN",
                    ArrowLeft : "LEFT",
                    ArrowRight : "RIGHT",
                    z : "UP",
                    s : "DOWN",
                    q : "LEFT",
                    d : "RIGHT",
                }
                const direction = keys[event.key]
                if(direction){
                    event.preventDefault();
                    onDirectionChange(direction)
                }
            };


            window.addEventListener("keydown", handleKeyDown)

            return ()=>window.removeEventListener("keydown", handleKeyDown)
        }, [onDirectionChange])
}