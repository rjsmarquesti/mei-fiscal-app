import React from 'react'
import { BrowserRouter as Router, Routes, Route, Navigate } from 'react-router-dom'
import { Toaster } from 'react-hot-toast'
import { AuthProvider } from './context/AuthContext'
import Layout from './components/Layout'
import Login from './pages/Login'
import Register from './pages/Register'
import Dashboard from './pages/Dashboard'
import Receitas from './pages/Receitas'
import Despesas from './pages/Despesas'
import Relatorios from './pages/Relatorios'
import PrivateRoute from './components/PrivateRoute'
function App() {
return (
<AuthProvider><Router><Toaster position="top-right" /><Routes><Login /><Register /><PrivateRoute><Layout />}>
<Route index element={<Navigate to="/dashboard" replace /><Dashboard /><Receitas /><Despesas /><Relatorios />



)
}
export default App