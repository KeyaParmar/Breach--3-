let recorder;
let chunks = [];

function startRecording(){

    chunks = [];

    recorder = new MediaRecorder(window.localStream);

    recorder.ondataavailable = (event)=>{
        if(event.data.size > 0){
            chunks.push(event.data);
        }
    };

    recorder.start();

    console.log("Recording started");
}