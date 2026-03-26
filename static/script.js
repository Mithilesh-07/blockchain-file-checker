async function upload() {
    let file = document.getElementById("uploadFile").files[0];
    let formData = new FormData();
    formData.append("file", file);

    let res = await fetch("/upload", {
        method: "POST",
        body: formData
    });

    let data = await res.json();

    document.getElementById("result").innerText =
        "Uploaded!\nToken ID: " + data.token_id +
        "\nTX: " + data.tx;
}
async function verify() {
    let file = document.getElementById("verifyFile").files[0];
    let tokenId = document.getElementById("tokenId").value;

    let formData = new FormData();
    formData.append("file", file);
    formData.append("token_id", tokenId);

    let res = await fetch("/verify", {
        method: "POST",
        body: formData
    });

    let data = await res.json();
    document.getElementById("result").innerText =
        "Status: " + data.status;
}