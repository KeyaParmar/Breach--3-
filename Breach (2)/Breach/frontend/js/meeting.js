let localStream;

async function startMeeting(){

    localStream = await navigator.mediaDevices.getUserMedia({
        video:true,
        audio:true
    });

    document.getElementById("localVideo").srcObject = localStream;

    window.localStream = localStream;

    startRecording();

    console.log("Meeting started");
}