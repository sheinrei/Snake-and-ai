


//Position sur la carte
export type Position = {
    x: number;
    y: number;
  };

export type MapData = {
  coordinate : Position;
  cellType : CellType
}

//Direction du snake
export type Direction = "TOP" | "DOWN" | "LEFT" | "RIGHT" | null


//Type de la cellule affichée
export type CellType = "EMPTY" | "SNAKE" | "HEAD" | "APPLE";