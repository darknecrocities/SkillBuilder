---
name: video-editing
description: Programmatic motion graphics & video editing: Python-to-FFmpeg pipelines, BPM choreography, and broadcast audio mastering.
disable-model-invocation: true
---

# Video Editing & Kinetic Motion Graphics (`/video-editing`, `/motion-graphics`)

> **Role**: Master Motion Designer, Creative Director & Video Engineering Architect  
> **Philosophy**: *Animate mathematically. Never guess easing. Snap on cubic-bezier(.7,0,.2,1). Lock every frame to the BPM downbeat. Vector-scale FreeType outlines. Zero AI visual slop.*

This skill establishes elite production standards for programmatic video generation, kinetic typography, motion graphics, and audio-visual choreography inspired directly by **[Awesome Claude Motion Graphics](https://awesomeclaude.ai/claude-motion-graphics)**.

---

## 1. Quick Navigation & Progressive Disclosure

| Resource Type | Document | Description |
| :--- | :--- | :--- |
| **Reference** | [references/awesome-claude-styles-catalog.md](references/awesome-claude-styles-catalog.md) | In-depth breakdown of all 17 styles, rules, palettes, easing curves, and avoid lists. |
| **Reference** | [references/easing-curves-and-motion.md](references/easing-curves-and-motion.md) | Mathematical formulas: snap easing, quintic smoothstep, 3D split-flap card flips, drift. |
| **Reference** | [references/ffmpeg-streaming-pipeline.md](references/ffmpeg-streaming-pipeline.md) | High-throughput Python `subprocess.Popen` rawvideo RGB24 pipe streaming architecture. |
| **Reference** | [references/audio-sync-and-ducking.md](references/audio-sync-and-ducking.md) | BPM tempo grid formulas, LA-2A vocal dynamics, -6.5dB sidechain ducking, >=0.85s cushions. |
| **Utility** | [scripts/verify_video_spec.py](scripts/verify_video_spec.py) | CLI tool auditing MP4 resolution, FPS, AAC sample rates, and duration to the microsecond. |
| **Utility** | [scripts/generate_easing_lookup.py](scripts/generate_easing_lookup.py) | Mathematical easing generator and curve evaluator for frame render engines. |
| **Utility** | [scripts/audio_silence_validator.py](scripts/audio_silence_validator.py) | Analyzes vocal stem timelines to guarantee zero audio overlap and strict silence buffers. |
| **Test** | [tests/test_video_editing_skill.py](tests/test_video_editing_skill.py) | Automated test suite validating skill assets, curve invariants, and line count ceilings. |

---

## 2. Programmatic Video Pipeline Architecture

```mermaid
flowchart TD
    subgraph AudioStage["1. Audio Master Synthesis"]
        A1["Neural TTS Synthesis<br/>(en-US-AndrewMultilingual)"] --> A2["Vocal Broadcast Chain<br/>(90Hz HPF + LA-2A + silenceremove)"]
        A2 --> A3["BPM Tempo Grid Clock<br/>(128 BPM: 1 beat = 0.4688s)"]
        A3 --> A4["Music Bed + Sidechain Ducking<br/>(-6.5dB during speech)"]
    end

    subgraph VisualStage["2. Vector Plate & Kinetic Typography"]
        V1["12-Column Swiss Modular Grid<br/>(5% margins, subtle drafting lines)"] --> V2["FreeType Dynamic Vector Scaling<br/>(font_size = base_size * zoom)"]
        V2 --> V3["Kinetic Morphing Engine<br/>(Shape-to-text, 3D card flips)"]
        V3 --> V4["Awesome Claude HUD Brackets<br/>(3-step lock-on [ WORD ] with tick)"]
    end

    subgraph CameraStage["3. Smooth Camera & Compositing"]
        C1["Camera State Interpolation<br/>(Quintic smoothstep 6u^5 - 15u^4 + 10u^3)"] --> C2["Word-Tracking 2D Glide<br/>(0.58s duration + continuous drift)"]
        C2 --> C3["10 Pure Feathered Transitions<br/>(Iris, shutter grid, capsule, dissolve)"]
    end

    subgraph DeliveryStage["4. FFmpeg Raw Stream Multiplexer"]
        M1["Raw RGB24 Stdin Pipe<br/>(30 FPS progressive, CRF 16)"] --> M2["AAC 48kHz Stereo Audio Mux<br/>(Exact frame-audio synchronization)"]
        M2 --> M3["Master MP4 Film + Poster Frame"]
    end

    AudioStage --> CameraStage
    VisualStage --> CameraStage
    CameraStage --> DeliveryStage
```

---

## Extended Reference (Progressive Disclosure — Tier 3)
- Full checklists, schemas, and deep examples live in [references/extended-guide.md](references/extended-guide.md) (load on demand).
