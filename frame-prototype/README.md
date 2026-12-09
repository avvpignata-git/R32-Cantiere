# Frame R33 · prototipo sintetico

Vista HTML in sola lettura. Generare con `python3 frame-prototype/render.py frame-prototype/frame.json /tmp/r33-frame.html` e aprire il file HTML. Test: `python3 -m unittest discover -s frame-prototype -v`.

Il modello sperimentale usa identificativi stabili e rimandi reciproci derivati dagli ID. Le fonti mostrano revisione e locator sintetici. Il formato 0.1-prototype e il renderer Python servono a verificare la navigazione. Persistenza, risoluzione locale/remota, contratto definitivo e integrazione Rust/Swift rimangono fuori da questa prima prova.
