async function stopAndAnalyze(){

    if(!recorder){
        alert("Recording not started");
        return;
    }

    console.log("Stopping recorder");

    recorder.onstop = async () => {

        console.log("Recorder stopped");

        const blob = new Blob(chunks,{type:"audio/webm"});

        console.log("Blob size:", blob.size);

        const formData = new FormData();
        formData.append("audio",blob,"meeting.webm");

        try{

         const response = await fetch("/analyze-meeting", {
    method: "POST",
    body: formData
});

            const result = await response.json();

            console.log("Backend response:", result);

            document.getElementById("transcript").innerText = result.transcript;
            document.getElementById("sentiment").innerText = result.sentiment;
            document.getElementById("summary").innerText = result.summary;

        }catch(error){

            console.error("Upload error:",error);

        }

    };

    recorder.stop();
}