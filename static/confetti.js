function runConfetti() {
    // Simple confetti using emojis
    let body = document.body;
    for (let i = 0; i < 50; i++) {
        let confetti = document.createElement("div");
        confetti.innerText = "🎉";
        confetti.style.position = "absolute";
        confetti.style.left = Math.random()*100 + "%";
        confetti.style.top = Math.random()*50 + "%";
        confetti.style.fontSize = Math.random()*30 + 20 + "px";
        body.appendChild(confetti);
        setTimeout(()=>{ confetti.remove(); }, 2000);
    }
}
