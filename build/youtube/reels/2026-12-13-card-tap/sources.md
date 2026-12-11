# Sources — How a card tap works (inspired by Veritasium "I Dissolved My Credit Card To Understand How It Works", Mar 2026, 8.4M views; own script/animation)
- No battery; antenna (largest part) picks up the reader's 13.56 MHz signal and powers the chip:
  Yahoo/Tom's Hardware on Ken Shirriff's teardown https://malaysia.news.yahoo.com/ever-wanted-rip-open-nfc-144325947.html ;
  arXiv 2001.08143 (NFC tags use electromagnetic induction to wake the chip); US patent 6840455 (magnetic induction, ~13.56 MHz, non-battery card)
- Works only within a few cm/inches: US patent 6604685 (0–2/3 inches preferred); ISO/IEC 14443 proximity cards (patent 10885514)
- Unique one-time cryptogram on every tap, hard to clone/replay vs magstripe: spark.money EMV contactless glossary; Mastercard contactless security fact sheet (dynamic CVC3 / ARQC)
- Path card -> terminal -> acquirer (merchant's bank) -> network (Visa/Mastercard) -> issuer (your bank) -> back: arXiv 2504.03363; Amex EMV chip overview; paydev docs (networks don't hold money)
- Speed: round trip well under a couple of seconds (industry descriptions ~0.3–0.5 s; we say "1–2 seconds")
