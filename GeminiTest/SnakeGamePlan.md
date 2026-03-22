# Entwicklungsplan: Modernes Snake-Spiel

Dieses Dokument beschreibt den technischen Aufbau für ein klassisches Snake-Spiel mit modernen Anpassungen (Neon-Look, einstellbare Wand-Modi).

## 1. Technologische Basis
*   **Sprache:** JavaScript oder TypeScript.
*   **Darstellung:** HTML5 Canvas API (ideal für rasterbasierte 2D-Grafik).
*   **Game Loop:** `requestAnimationFrame` für flüssige 60 FPS, jedoch mit einer logischen Taktung (z. B. alle 100ms), um das klassische Grid-Gefühl zu erzeugen.

## 2. Spiel-Logik (Kernmechaniken)

### A. Raster-System (Grid)
*   Spielfeld als Raster (z. B. 20x20 Kacheln).
*   Jede Kachel ist ein Objekt mit X/Y-Koordinaten.

### B. Die Schlange (Array of Coordinates)
*   Die Schlange wird als Liste von Koordinaten gespeichert: `[{x: 10, y: 10}, {x: 9, y: 10}, ...]`.
*   Der erste Eintrag im Array ist der Kopf (`Neon-Grün #39FF14`).
*   Bewegung: Ein neues Kopf-Segment in Bewegungsrichtung hinzufügen und das letzte Schwanz-Segment entfernen.

### C. Input-Buffering (Wichtig für flüssiges Spielgefühl)
*   Speichere die gedrückten Tasten in einer Warteschlange (`inputQueue`).
*   Verarbeite pro Logik-Schritt nur die nächste gültige Eingabe.
*   Verhindere "U-Turns" (z. B. wenn die Schlange nach oben fährt, wird die Taste "Unten" ignoriert).

### D. Wand-Modi (Toggleable)
*   **Klassisch:** Wenn `head.x < 0` oder `head.x >= gridWidth`, dann `gameOver()`.
*   **Wrap-Around:** Wenn `head.x < 0`, dann `head.x = gridWidth - 1`.

## 3. Dynamische Schwierigkeit
*   Starte mit einer Geschwindigkeit von `speed = 10` (Tick-Intervall 150ms).
*   Bei jedem gefressenen Apfel: `score++` und `interval = max(50, 150 - (score * 2))`.
*   Dadurch wird das Spiel bei 50 Punkten sein Maximum an Geschwindigkeit erreichen.

## 4. Design & Visuals
*   **Hintergrund:** Dunkles Anthrazit oder Schwarz (#121212) for maximalen Kontrast.
*   **Schlange:** Neon-Grün (#39FF14) mit einem Glow-Effekt (Canvas `shadowBlur`).
*   **Apfel:** Pulsierendes Neon-Rot (#FF3131).

## 5. Phasen der Implementierung

1.  **Phase 1 (Setup):** HTML Canvas initialisieren und ein statisches Raster zeichnen.
2.  **Phase 2 (Bewegung):** Schlange als Array implementieren und mit Tastensteuerung bewegen.
3.  **Phase 3 (Kollision):** Futter-Generierung, Selbstkollision und Wand-Kollision (inkl. Wrap-Around Option).
4.  **Phase 4 (UI & Scoring):** Start-Screen, Highscore-Anzeige und "Game Over"-Animation.
5.  **Phase 5 (Polish):** Soundeffekte, Partikeleffekte beim Fressen und visuelles Feedback für den Schlangenkopf.

---
*Plan erstellt am 22. März 2026 von Gemini CLI.*
