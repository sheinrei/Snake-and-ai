
import { StrictMode } from "react";
import { createRoot } from "react-dom/client";
import {
  createBrowserRouter,
  RouterProvider,
} from "react-router-dom";

import {MainLayout} from "./layouts/MainLayout";

import {HomePage} from "./pages/HomePage";
import {GamePage} from "./pages/GamePage";
import {TrainingPage} from "./pages/TrainingPage";
import { NotFoundPage } from "./pages/NotFoundPage";
import "./styles/global.css";

const router = createBrowserRouter([
  {
    path: "/",
    element: <MainLayout />,
    children: [
      {
        index: true,
        element: <GamePage />, /* <HomePage /> */
      },
      {
        path: "game",
        element: <GamePage />,
      },
      {
        path: "training",
        element: <TrainingPage />,
      },
      {
        path: "*",
        element: <NotFoundPage />,
      },
    ],
  },
]);

createRoot(document.getElementById("root")!).render(
  <StrictMode>
    <RouterProvider router={router} />
  </StrictMode>
);
