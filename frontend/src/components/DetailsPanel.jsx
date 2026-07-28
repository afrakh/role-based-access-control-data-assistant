import { FontAwesomeIcon } from "@fortawesome/react-fontawesome";

import {

    faShieldHalved,

    faCircleCheck,

    faCircleExclamation,

    faFileLines

} from "@fortawesome/free-solid-svg-icons";

function DetailsPanel({response}){

    if(!response){

        return(

            <div className="details-panel">

                <p className="empty-state">

                    Ask a question to see verification details here.

                </p>

            </div>

        )
    }

    const isSafe = response.prompt_guard?.allow ?? true;

    const isGrounded = response.groundedness?.grounded ?? true;

    return(

        <div className="details-panel">

            <div className="card">

                <h3>

                    <FontAwesomeIcon icon={faShieldHalved}/>

                    {" "}

                    Security Check

                </h3>

                <p className={isSafe ? "status-ok" : "status-warning"}>

                    <FontAwesomeIcon

                        icon={isSafe ? faCircleCheck : faCircleExclamation}

                    />

                    {" "}

                    {isSafe ? "Request looked safe" : "Request was flagged"}

                </p>

            </div>

            <div className="card">

                <h3>

                    <FontAwesomeIcon icon={faCircleCheck}/>

                    {" "}

                    Answer Verification

                </h3>

                <p className={isGrounded ? "status-ok" : "status-warning"}>

                    <FontAwesomeIcon

                        icon={isGrounded ? faCircleCheck : faCircleExclamation}

                    />

                    {" "}

                    {

                        isGrounded

                        ? "Confirmed from company documents"

                        : "Could not be fully confirmed"

                    }

                </p>

            </div>

            <div className="card">

                <h3>

                    <FontAwesomeIcon icon={faFileLines}/>

                    {" "}

                    Sources

                </h3>

                {

                    response.sources.length === 0

                    ?

                    <p className="empty-state">

                        No documents referenced.

                    </p>

                    :

                    response.sources.map(

                        (src,index)=>

                        <div

                            key={index}

                            className="source"

                        >

                            <strong>

                                {src.file_name}

                            </strong>

                            <br/>

                            <span className="source-section">

                                {src.section}

                            </span>

                            <p className="source-preview">

                                {

                                    src.content?.length > 150

                                    ? src.content.slice(0,150) + "..."

                                    : src.content

                                }

                            </p>

                        </div>

                    )

                }

            </div>

        </div>

    )
}

export default DetailsPanel;