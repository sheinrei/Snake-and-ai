import { NavLink, Outlet } from "react-router-dom";

export const MainLayout = () => {
  const navigation = [
    { name: "Accueil", path: "/", icon: "🏠" },
    { name: "Snake", path: "/game", icon: "🐍" },
    { name: "Entraînement IA", path: "/training", icon: "🧠" },
  ];

  return (
    <div className="min-h-screen bg-slate-950 text-slate-100 flex">

      {/* Sidebar */}
      <aside className="w-64 bg-slate-900 border-r border-slate-800 flex flex-col">

        {/* Logo */}
        <div className="p-6 border-b border-slate-800">
          <h1 className="text-2xl font-bold text-green-400">
            Snake AI
          </h1>
          <p className="text-xs text-slate-500 mt-1">
            Artificial Intelligence Lab
          </p>
        </div>

        {/* Navigation */}
        <nav className="flex-1 p-4 space-y-2">
          {navigation.map((item) => (
            <NavLink
              key={item.path}
              to={item.path}
              end={item.path === "/"}
              className={({ isActive }) =>
                `flex items-center gap-3 px-4 py-3 rounded-lg transition-colors ${
                  isActive
                    ? "bg-green-500/10 text-green-400 border border-green-500/20"
                    : "text-slate-400 hover:bg-slate-800 hover:text-white"
                }`
              }
            >
              <span>{item.icon}</span>
              <span className="font-medium">{item.name}</span>
            </NavLink>
          ))}
        </nav>

        {/* Footer sidebar */}
        <div className="p-4 border-t border-slate-800">
          <div className="text-xs text-slate-500">
            Snake AI v0.1.0
          </div>
          <div className="text-xs text-green-400 mt-1">
            Python Engine
          </div>
        </div>
      </aside>

      {/* Main content */}
      <div className="flex-1 flex flex-col min-w-0">

        {/* Header */}
        <header className="h-16 border-b border-slate-800 bg-slate-900/50 flex items-center justify-between px-8">
          <div>
            <span className="text-sm text-slate-400">
              Artificial Intelligence / Playground
            </span>
          </div>

          <div className="flex items-center gap-3">
            <span className="w-2 h-2 rounded-full bg-green-500"></span>
            <span className="text-sm text-slate-400">
              Interface active
            </span>
          </div>
        </header>

        {/* Page content */}
        <main className="flex-1 p-8 overflow-y-auto">
          <Outlet />
        </main>

      </div>
    </div>
  );
};

