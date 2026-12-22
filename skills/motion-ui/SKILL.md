---
name: motion-ui
description: Animasi antarmuka yang bermakna: tombol, daftar, transisi, umpan balik. Pakai saat diminta animasi atau UI terasa kaku.
---

# motion-ui

- Animasikan hanya `transform` dan `opacity`.
- Durasi: tekan 100ms, masuk 250ms, keluar 180ms.
- Easing masuk: `cubic-bezier(.2,.8,.2,1)`.
- Setiap gerak harus menjawab: apa yang berubah dan ke mana perginya.
- Matikan gerak besar saat `prefers-reduced-motion`. Contoh: `demo.html`.
