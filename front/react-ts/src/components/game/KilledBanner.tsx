import { useEffect } from "react";

interface KilledBannerProps {
    appleEaten: number;
    handleResetGame: () => void;
}

export const KilledBanner = ({
    appleEaten,
    handleResetGame
}: KilledBannerProps) => {

    //Detection touche Enter
    useEffect(() => {
        const handleKeyDown = (e: KeyboardEvent) => {
          if (e.key === "Enter")handleResetGame()

        };
        window.addEventListener("keydown", handleKeyDown);
        return () =>{
          window.removeEventListener("keydown", handleKeyDown);
        }}, [handleResetGame]);




    return (
        <div className="absolute inset-0 z-20 flex items-center justify-center
                        rounded-xl bg-slate-950/80 backdrop-blur-sm">

            <div className="flex flex-col items-center gap-5
                            rounded-2xl border border-red-500/30
                            bg-slate-900 p-8 shadow-2xl
                            shadow-red-500/10
                            animate-[fadeIn_0.3s_ease-out]">

                {/* TITRE */}
                <div className="text-center">
                    <div className="text-5xl mb-3">💀</div>

                    <h2 className="text-3xl font-black tracking-widest
                                   text-red-500">
                        GAME OVER
                    </h2>

                    <p className="mt-2 text-sm text-slate-400">
                        Ton serpent a rencontré sa destinée...
                    </p>
                </div>

                {/* SCORE */}
                <div className="w-full rounded-xl border border-slate-700
                                bg-slate-800/80 p-5 text-center">

                    <p className="text-xs uppercase tracking-widest
                                  text-slate-400">
                        Pommes récoltées
                    </p>

                    <p className="mt-2 text-4xl font-bold text-green-400">
                        {appleEaten}
                    </p>
                </div>

                {/* BOUTON */}
                <button
                    onClick={handleResetGame}
                    className="w-full rounded-xl bg-green-500
                               px-6 py-3 font-bold text-slate-950
                               transition-all duration-200
                               hover:bg-green-400 hover:scale-105
                               active:scale-95"
                >
                    ↻ Recommencer
                </button>

            </div>
        </div>
    );
};
