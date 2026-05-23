micBtn.addEventListener("click", () => {
  const recognition = new (window.SpeechRecognition || window.webkitSpeechRecognition)();
  recognition.lang = languageSelect.value === "hi" ? "hi-IN" : languageSelect.value === "bn" ? "bn-IN" : "en-US";
  recognition.start();

  recognition.onresult = (event) => {
    const speechText = event.results[0][0].transcript;
    chatInput.value = speechText;
    sendMessage();
  };
});
function speak(text, lang = "en") {
  const utterance = new SpeechSynthesisUtterance(text);
  utterance.lang = lang === "hi" ? "hi-IN" : lang === "bn" ? "bn-IN" : "en-US";
  speechSynthesis.speak(utterance);
}
