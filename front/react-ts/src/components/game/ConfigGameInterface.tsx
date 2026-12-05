


interface GameConfigInterfaceProps{
    setMapSize : React.Dispatch<React.SetStateAction<number>>
    setSpeedGame : React.Dispatch<React.SetStateAction<number>>
    mapSize : number;
    speedGame:number
}

export const ConfigGameInterface = ({
    setMapSize,
    setSpeedGame,
    mapSize,
    speedGame
}:GameConfigInterfaceProps)=>{



    return (
        <div className="flex flex-col bg-slate-700 p-4 border border-slate-600 rounded-lg gap-4">

            <div>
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
            </div>

            <div className="flex align-center gap-2">
                <span>Vitesse</span>
                <input type="range" value={speedGame} min="100"  max="800" onChange={(e)=>setSpeedGame(e.target.valueAsNumber)} />
            </div>

        </div>
    )
}