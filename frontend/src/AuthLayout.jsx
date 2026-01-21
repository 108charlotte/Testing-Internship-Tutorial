import { Outlet } from 'react-router-dom'; {/* see above for explanation of this */}
import './AuthLayout.css'; {/* for styling */}

function AuthLayout() {
    return (
        <>
            {/* this is the content we want to be on every authentication page (register and login) */}
            <h1>Welcome to TaskManager, </h1>
            <p style={{ marginTop: '0px', marginBottom: '10px', color: 'purple' }}>
                an easy way to manage and share your todo list. 
            </p>
            <Outlet /> {/* renders nested route (login or register) */}
        </>
    )
}

export default AuthLayout;