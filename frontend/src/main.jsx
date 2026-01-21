import { StrictMode } from 'react'
import { createRoot } from 'react-dom/client'
import './index.css'
import App from './App.jsx'
import AuthLayout from './AuthLayout.jsx'; {/* the parent template for both the login and register views */}
import Login from './Login.jsx'; {/* the login component, which includes the form and backend request for authenticating a user*/}
import Register from './Register.jsx'; {/* the register component, which includes the form and backend request for registering a new user */}
import { BrowserRouter, Routes, Route } from "react-router-dom"; {/* necessary for allowing URL routing to different pages and defining those routes */}

createRoot(document.getElementById('root')).render(
  <StrictMode>
    <BrowserRouter> {/* this allows navigating via browser URLs */}
        <Routes> {/* container for route definitions */}
            <Route path="/" element={<App />} /> {/* defines a mapping between the App component and the base URL */}
            {/* authentication routes */}
            <Route element={<AuthLayout />}> {/* the below are nested routes, which allow the page-within-a-page functionality we are looking for with templating */}
                <Route path="login" element={<Login />} /> {/* defines a mapping between the Login component and the /login url */}
                <Route path="register" element={<Register />} /> {/* defines a mapping between the Register component and the /register url */}
            </Route>
        </Routes>
    </BrowserRouter>
  </StrictMode>,
)
