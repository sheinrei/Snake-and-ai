
import type { CellType, MapData, Direction } from "../../types/game";
import { KilledBanner } from "./KilledBanner";

interface MapGameProps {
    mapData: MapData[];
    mapSize: number;
    isKilled: boolean;
    appleEaten: number;
    handleReset: () => void;
    direction : Direction
}

export const MapGame = ({
    mapData,
    mapSize,
    isKilled,
    appleEaten,
    handleReset,
    direction
}: MapGameProps) => {

    const cellColors: Record<CellType, string> = {
        EMPTY: "bg-slate-700",
        SNAKE: "bg-purple-500",
        HEAD: "bg-green-300",
        APPLE: "bg-slate-700",
    };

    const rotateHead = (direction:Direction)=>{
        switch(direction){
            case "DOWN" : return "rotate-180"
            case "LEFT" : return "rotate-270"
            case "RIGHT" : return "rotate-90"
            case "TOP" : return "rotate-0"
            default : return "rotate-0"
        }
    }

    return (
        <section className="relative">

            {/* GRILLE */}
            <div
                className="grid gap-1 rounded-xl border border-slate-600
                           bg-slate-800 p-2 shadow-xl"
                style={{
                    gridTemplateColumns: `repeat(${mapSize}, 40px)`,
                }}
            >
                {mapData.map((item, index) => (
                    <div
                        key={index}
                        className={`h-[40px] w-[40px] rounded-md text-[24px]
                                    flex items-center justify-center
                                    transition-none
                                    ${cellColors[item.cellType]} 
                                    ${item.cellType == "HEAD" ? `cell-head ${rotateHead(direction)}` : ""}
                                    `}
                    >
                        {item.cellType === "APPLE" ? "🍎" : ""}
                    </div>
                ))}
            </div>

            {/* GAME OVER OVERLAY */}
            {isKilled && (
                <KilledBanner
                    appleEaten={appleEaten}
                    handleResetGame={handleReset}
                />
            )}

        </section>
    );
};
