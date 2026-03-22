# Zusammenfassung: Snake-Spieldesign-Analyse

Dieses Dokument fasst die wichtigsten Erkenntnisse und Empfehlungen für die Gestaltung eines klassischen Snake-Spiels zusammen.

## 1. Wand-Kollision vs. Wrap-Around (Durch Wände gehen)
Die Wahl des Modus beeinflusst das Spielgefühl massiv:

*   **Wand-Kollision (Klassisch):**
    *   *Gefühl:* Höherer Schwierigkeitsgrad, "Arcade-Survival".
    *   *Vorteil:* Schafft strategische Risiken und Sackgassen; erfordert präzises Manövrieren.
*   **Wrap-Around (Modern/Casual):**
    *   *Gefühl:* Flüssiger, weniger frustrierend.
    *   *Vorteil:* Erlaubt "Teleportations"-Taktiken; der Fokus liegt rein auf dem Ausweichen des eigenen Körpers.
*   **Empfehlung:** Beide Modi als Option anbieten (Toggle in den Einstellungen).

## 2. Die ideale Farbe der Schlange
*   **Farbe:** **Neon-Grün (#39FF14)**.
*   **Grund:** Bester Kontrast zu dunklen Hintergründen und hohe Lesbarkeit bei hoher Geschwindigkeit.
*   **Design-Tipp:** Den Kopf der Schlange in einem leicht anderen Grünton oder mit einem Glow-Effekt hervorheben, um die Blickrichtung sofort erkennbar zu machen.

## 3. Top 3 "Must-Have" Features
Für ein authentisches und faires Spielgefühl sind folgende Funktionen unerlässlich:

1.  **Dynamische Schwierigkeitskurve:** Mit jedem gefressenen Apfel muss die Schlange nicht nur länger, sondern auch minimal schneller werden.
2.  **Input-Buffering:** Das Spiel muss schnelle Tasteneingaben zwischenspeichern, um "U-Turn"-Fehler (unbeabsichtigte Selbstkollision bei schnellen Richtungswechseln) zu vermeiden.
3.  **Raster-basierte Bewegung (Grid Movement):** Eine klare, schrittweise Bewegung auf einem unsichtbaren Gitter sorgt für Vorhersehbarkeit und Fairness.

---
*Erstellt am 22. März 2026 von Gemini CLI.*
