document.addEventListener("DOMContentLoaded", () => {
    
    const fileInput = document.getElementById("fileInput");
    const uploadButton = document.getElementById("uploadButton");
    const statusText = document.getElementById("status");
    const audioPlayer = document.getElementById("audioPlayer");

    uploadButton.addEventListener("click", async () => {
        
        const file = fileInput.files[0];
        if (!file) {
            statusText.textContent = "Please select an image file first.";
            statusText.style.color = "red";
            return;
        }

        const formData = new FormData();
        formData.append("file", file);

        statusText.textContent = "Uploading and processing... please wait.";
        statusText.style.color = "#333";
        uploadButton.disabled = true; 
        audioPlayer.style.display = "none"; 

        try {
            const response = await fetch("http://127.0.0.1:8000/image-to-audio/", {
                method: "POST",
                body: formData,
            });

            if (response.ok) {
                const audioBlob = await response.blob();
                
                const audioUrl = URL.createObjectURL(audioBlob);
                
                audioPlayer.src = audioUrl;
                audioPlayer.style.display = "block";
                statusText.textContent = "Success! Click play below.";
                statusText.style.color = "green";

            } else {
                statusText.textContent = "Error from server. Please try again.";
                statusText.style.color = "red";
            }

        } catch (error) {
            console.error("Network Error:", error);
            statusText.textContent = "Network error. Is the server running?";
            statusText.style.color = "red";
        } finally {
            uploadButton.disabled = false;
        }
    });
});