


//Position sur la carte
export type Position = {
    x: number;
    y: number;
  };


//Direction du snake
export type Direction = "TOP" | "DOWN" | "LEFT" | "RIGHT" | null


//Type de la cellule affichée
export type CellType = "empty" | "snake" | "head" | "apple";