function Message({message}){

    return(

        <div

            className={
                message.sender==="user"
                ? "user-message"
                : "bot-message"
            }

        >

            {message.text}

        </div>

    );

}

export default Message;