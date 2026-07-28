import { useState } from "react";
import { useNavigate } from "react-router-dom";

import api from "../services/api";

import "../styles/login.css";

function Login() {

    const navigate = useNavigate();

    const [username, setUsername] = useState("");

    const [password, setPassword] = useState("");

    const [error, setError] = useState("");

    const [loading, setLoading] = useState(false);

    async function login(e) {

        e.preventDefault();

        setError("");

        setLoading(true);

        try {

            const response = await api.post("/login", {

                username,
                password

            });

            if (response.data.success) {

            localStorage.setItem(
                "username",
                response.data.username
            );

            localStorage.setItem(
                "role",
                response.data.role
            );

            localStorage.setItem(
                "token",
                response.data.token
            );

            navigate("/chat");

        }else {

                setError(response.data.message);

            }

        } catch (err) {

    if (err.response) {

        setError(

            err.response.data?.detail

            ||

            "Invalid username or password."

        );

    } else {

        setError("Unable to connect to server.");

    }

}

        setLoading(false);

    }

    return (

        <div className="login-page">

            <form
                className="login-card"
                onSubmit={login}
            >

                <h2>
                    Acme Analytics AI Assistant
                </h2>

                <input

                    type="text"

                    placeholder="Username"

                    value={username}

                    onChange={(e) =>
                        setUsername(e.target.value)
                    }

                    required

                />

                <input

                    type="password"

                    placeholder="Password"

                    value={password}

                    onChange={(e) =>
                        setPassword(e.target.value)
                    }

                    required

                />

                {

                    error &&

                    <p className="error">

                        {error}

                    </p>

                }

                <button

                    disabled={loading}

                >

                    {

                        loading

                        ?

                        "Signing In..."

                        :

                        "Login"

                    }

                </button>

            </form>

        </div>

    );

}

export default Login;