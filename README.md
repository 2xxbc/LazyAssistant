# LazyAssistant (Windows dev  Raspberry Pi)

## Run (Windows, typed input)
`powershell
$env:LAZYASSISTANT_MODE="dev"
$env:LAZYASSISTANT_TTS="edge"
python -m assistant
`",
",

`powershell
$env:LAZYASSISTANT_MODE="pi"
$env:LAZYASSISTANT_TTS="edge"
python -m assistant
`",
",

- hello
- time
- exit
- help
- voice jenny|aria|guy
- language en-US|en-GB|en-AU (or other SpeechRecognition language codes)

## Notes
- edge TTS uses Microsoft Neural voices (very human, requires internet).
- On Raspberry Pi well switch TTS to pyttsx3 (offline) later.
