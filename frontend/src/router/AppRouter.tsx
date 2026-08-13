import {Navigate, Route, Routes} from "react-router-dom"
import {LoginPage} from "../pages/LoginPage.tsx"
import {RegistroPage} from "../pages/RegistroPage.tsx"

export function AppRouter() {
    return (
        <Routes>
            <Route path="/login" element={<LoginPage />} />
            <Route path="/registro" element={<RegistroPage />} />
            <Route path="/" element={<Navigate to="/login" />} />
        </Routes>
    )
}

