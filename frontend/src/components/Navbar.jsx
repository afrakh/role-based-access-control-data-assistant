import { FontAwesomeIcon } from "@fortawesome/react-fontawesome";
import {
    faRightFromBracket,
    faUser
} from "@fortawesome/free-solid-svg-icons";

import { useNavigate } from "react-router-dom";

function Navbar() {

    const navigate = useNavigate();

    const username = localStorage.getItem("username");

    const role = localStorage.getItem("role");

    function logout(){

        localStorage.clear();

        navigate("/");

    }

    return (

        <div className="navbar">

            <h2>Acme Analytics AI Assistant</h2>

            <div className="nav-right">

                <span>

                    <FontAwesomeIcon icon={faUser} />

                    {" "}

                    {username}

                    {" | "}

                    {role}

                </span>

                <button onClick={logout}>

                    <FontAwesomeIcon icon={faRightFromBracket} />

                    {" "}

                    Logout

                </button>

            </div>

        </div>

    );

}

export default Navbar;