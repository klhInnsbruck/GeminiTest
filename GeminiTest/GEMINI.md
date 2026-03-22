# GEMINI.md - Projekt-Kontext für das Snake-Spiel

Dieses Projekt befindet sich in der Entwicklungsphase für eine moderne Umsetzung des klassischen Snake-Spiels in Python.

## Projekt-Übersicht
Das Ziel ist die Entwicklung eines Snake-Spiels mit Fokus auf eine flüssige Steuerung und einen modernen Neon-Aesthetic-Look.

### Haupttechnologien
*   **Sprache:** Python 3
*   **Rendering:** Pygame Library
*   **Stil:** Neon-Glow-Effekte auf dunklem Hintergrund

## Verzeichnis-Struktur & Wichtige Dateien
*   `main.py`: Haupteinstiegspunkt und Game-Loop.
*   `settings.py`: Konfiguration und Konstanten.
*   `sprites.py`: Klassen für Schlange und Futter.
*   `SnakeGameDesign.md`: Design-Analyse (Mechaniken, Farben).
*   `plans/python-implementation.md`: Detaillierter Implementierungsplan.

## Entwicklungs-Konventionen & Richtlinien
Basierend auf der Design-Analyse gelten folgende Vorgaben für die Implementierung:

*   **Visuelle Identität:** 
    *   Schlange: Neon-Grün (`#39FF14`).
    *   Futter: Neon-Rot (`#FF3131`).
    *   Hintergrund: Dunkles Anthrazit (`#121212`).
*   **Mechaniken:**
    *   **Input-Buffering:** Eingaben müssen gepuffert werden, um fehlerhafte U-Turns zu vermeiden.
    *   **Wand-Modi:** Das Spiel soll zwischen klassischer Wand-Kollision und Wrap-Around (Torus-Topologie) umschaltbar sein.
    *   **Grid-Movement:** Striktes Raster-basiertes Bewegungssystem.
    *   **Geschwindigkeit:** Progressive Erhöhung der Geschwindigkeit basierend auf der Länge der Schlange.

## Bauen und Ausführen
*   Abhängigkeiten installieren: `pip install pygame`
*   Spiel starten: `python main.py`

---
*Aktualisiert am 22. März 2026 von Gemini CLI für die Python-Portierung.*
