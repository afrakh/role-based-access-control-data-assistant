import { useEffect, useRef } from "react";

import Message from "./Message";

function ChatWindow({messages, loading}){

    const bottomRef = useRef(null);

    useEffect(()=>{

        bottomRef.current?.scrollIntoView({

            behavior:"smooth"

        });

    },[messages, loading]);

    return(

        <div className="chat-window">

            {

                messages.map(

                    (msg,index)=>

                    <Message

                        key={index}

                        message={msg}

                    />

                )

            }

            {

                loading &&

                <div className="typing-indicator">

                    Thinking...

                </div>

            }

            <div ref={bottomRef}/>

        </div>

    );

}

export default ChatWindow;