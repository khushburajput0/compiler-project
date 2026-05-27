function runCode() {
    let code = document.getElementById("editor").value;

    fetch('/run', {
        method: 'POST',
        headers: { 'Content-Type': 'application/json' },
        body: JSON.stringify({ code: code })
    })
    .then(res => res.json())
    .then(data => {

        document.getElementById("tokens").innerText =
            JSON.stringify(data.tokens, null, 2);
            console.log(data.tokens);

        document.getElementById("output").innerText =
            data.output;

        document.getElementById("generated").innerText =
            data.generated;
    });
}

function clearEditor() {
    document.getElementById("editor").value = "";
}