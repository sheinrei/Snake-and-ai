



interface ScoringTabProps{
    numberMove : number;
    numberApple : number
}

export const ScoringTab = ({
    numberMove,
    numberApple
}:ScoringTabProps)=>{
    const score = Math.max(numberApple * 100 - numberMove, 0 )
    return(
        <div className="flex text-[24px] gap-[20px]">
          <span>🍎 {numberApple}</span>
          <span>🏆 {score}</span>
          <span>↔️ {numberMove}</span>
        </div>
    )
}