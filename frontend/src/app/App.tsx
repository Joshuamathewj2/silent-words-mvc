import { useState } from "react";
import { LoginPage } from "./components/LoginPage";
import { Dashboard } from "./components/Dashboard";

type Screen = "login" | "dashboard";

export default function App() {
  const [currentScreen, setCurrentScreen] = useState<Screen>(
    window.location.pathname.includes("dashboard") ? "dashboard" : "login"
  );

  return (
    <div className="dark size-full">
      {currentScreen === "login" && (
        <LoginPage onLogin={() => setCurrentScreen("dashboard")} />
      )}
      {currentScreen === "dashboard" && (
        <Dashboard />
      )}
    </div>
  );
}
