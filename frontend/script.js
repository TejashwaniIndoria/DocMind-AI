const uploadBtn = document.getElementById("uploadBtn");
const pdfFile = document.getElementById("pdfFile");

const uploadStatus = document.getElementById("uploadStatus");

const askBtn = document.getElementById("askBtn");
const questionInput = document.getElementById("question");

const answerBox = document.getElementById("answer");




// Upload PDF

uploadBtn.addEventListener("click", async()=>{


    const file = pdfFile.files[0];


    if(!file){

        alert("Please select a PDF");

        return;

    }



    const formData = new FormData();

    formData.append("file",file);



    try{


        const response = await fetch(
            "http://127.0.0.1:8000/upload",
            {

                method:"POST",

                body:formData

            }
        );



        const data = await response.json();



        uploadStatus.innerHTML =
        `✅ ${data.filename} uploaded successfully (${data.chunks} chunks)`;


    }


    catch(error){


        uploadStatus.innerHTML =
        "❌ Upload failed";


        console.log(error);

    }


});





// Ask Question


askBtn.addEventListener("click", async()=>{


    const query = questionInput.value.trim();



    if(!query){

        alert("Enter your question");

        return;

    }



    answerBox.innerHTML += `

        <div class="user-message">

            <b>You:</b><br>

            ${query}

        </div>

    `;



    answerBox.innerHTML += `

        <div class="ai-message">

            🤖 Thinking...

        </div>

    `;




    try{


        const response = await fetch(
            "http://127.0.0.1:8000/ask",
            {

                method:"POST",

                headers:{

                    "Content-Type":"application/json"

                },


                body:JSON.stringify({

                    query:query

                })


            }
        );



        const data = await response.json();



        answerBox.lastElementChild.innerHTML = `

            <b>🤖 DocMind AI:</b><br>

            ${data.answer}

        `;


        questionInput.value="";


    }


    catch(error){


        console.log(error);


        answerBox.lastElementChild.innerHTML =
        "❌ Error getting response";


    }



});