import { useState } from "react";

import api from "../services/api";

import Navbar from "../components/Navbar";
import ChatWindow from "../components/ChatWindow";
import DetailsPanel from "../components/DetailsPanel";

import "../styles/chat.css";

function Chat(){

    const [question,setQuestion]=useState("");

    const [messages,setMessages]=useState([]);

    const [response,setResponse]=useState(null);

    const [loading,setLoading]=useState(false);

    async function send(){

        if(question==="") return;

        if(loading) return;

        const userMessage={

            sender:"user",

            text:question

        };

        setMessages(prev=>[

            ...prev,

            userMessage

        ]);

        setQuestion("");

        setLoading(true);

        try{

            const res=await api.post(

                "/chat",

                {

                    question

                }

            );

            const botMessage={

                sender:"bot",

                text:res.data.answer

            };

            setMessages(prev=>[

                ...prev,

                botMessage

            ]);

            setResponse(

                res.data

            );

        }catch(err){

            const errorMessage={

                sender:"bot",

                text:"Something went wrong. Please try again."

            };

            setMessages(prev=>[

                ...prev,

                errorMessage

            ]);

        }

        setLoading(false);

    }

    function handleKeyDown(e){

        if(e.key==="Enter" && !e.shiftKey){

            e.preventDefault();

            send();

        }

    }

    return(

        <>

        <Navbar/>

        <div className="container">

            <div className="left">

                <ChatWindow

                    messages={messages}

                    loading={loading}

                />

                <div className="input-area">

                    <input

                        value={question}

                        onChange={(e)=>setQuestion(e.target.value)}

                        onKeyDown={handleKeyDown}

                        placeholder="Ask a question..."

                        disabled={loading}

                    />

                    <button

                        onClick={send}

                        disabled={loading}

                    >

                        {

                            loading

                            ? "Sending..."

                            : "Send"

                        }

                    </button>

                </div>

            </div>

            <DetailsPanel

                response={response}

            />

        </div>

        </>

    )

}

export default Chat;