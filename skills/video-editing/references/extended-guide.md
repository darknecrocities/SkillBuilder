# video-editing — Extended Reference Guide

## 3. Core Directorial Invariants (Anti-Slop Video Rules)

1. **Zero Bitmap Scaling Blur**: Never render text at 1080p and stretch the raster in PIL. Always map world coordinates to screen space and rasterize text dynamically at `font_size = int(base_size * zoom)`. Vector outlines must remain pristine at any macro zoom.
2. **Strict Tempo Locking**: Every scene transition and camera shift MUST land on a musical bar or downbeat. For 128 BPM:
   $$\text{Beat} = 0.46875\text{s} \quad (14 \text{ frames}) \qquad \text{Bar (4 beats)} = 1.875\text{s} \quad (56 \text{ frames})$$
3. **Guaranteed Audio Silence Cushion**: Vocal stems must enforce $\ge 0.85$s non-overlapping silence buffers between every dialogue chapter. Never allow voices to collide or bleed into adjacent scene transitions.
4. **Sidechain Ducking**: Duck the background music bed by $-5.0\text{dB}$ to $-6.5\text{dB}$ with 12ms attack and 180ms release whenever speech energy exceeds $-42\text{dBFS}$.
5. **No AI Cliché Tropes**: Strictly prohibit decorative badges (`shields.io`), neon purple gradients, artificial holographic lens flares, particle dust, and programmer tropes like `//` comment markers.
6. **No Stray Line Artifacts**: Never draw arbitrary slanted specular sweeps or laser edges that intersect with vertical grid lines across letters. Transitions must be pure feathered alpha blends or clean geometric wipes.
7. **Strict 500-Line Source Ceiling**: Keep all animation renderers, audio scripts, and compositors $\le 500$ physical lines per file (`check_source_line_limits.py`).

---

## 4. Quick Implementation Recipe: Swiss Kinetic Shot

```python
from PIL import Image, ImageDraw, ImageFont

def render_swiss_shot(draw: ImageDraw.ImageDraw, text: str, wx: float, wy: float,
                      cx: float, cy: float, zoom: float, active: bool = False):
    """Render crisp vector typography on 12-column Swiss grid with HUD brackets."""
    # Screen mapping
    sx = int((wx - cx) * zoom + 1920 / 2.0)
    sy = int((wy - cy) * zoom + 1080 / 2.0)
    font = ImageFont.truetype("/System/Library/Fonts/Helvetica.ttc", int(72 * zoom))
    
    color = (255, 255, 255, 255) if active else (100, 100, 100, 255)
    bbox = draw.textbbox((sx, sy), text, font=font, anchor="mm")
    draw.text((sx, sy), text, font=font, fill=color, anchor="mm")
    
    if active:
        # Precision HUD drafting bracket [ WORD ] with center lock tick
        pad = 10
        x0, y0, x1, y1 = bbox[0] - pad, bbox[1] - pad, bbox[2] + pad, bbox[3] + pad
        draw.line([(x0, y0 + 14), (x0, y0), (x0 + 14, y0)], fill=color, width=2)
        draw.line([(x1 - 14, y0), (x1, y0), (x1, y0 + 14)], fill=color, width=2)
        draw.line([(x0, y1 - 14), (x0, y1), (x0 + 14, y1)], fill=color, width=2)
        draw.line([(x1 - 14, y1), (x1, y1), (x1 - 14, y1)], fill=color, width=2)
        draw.line([((x0 + x1) // 2 - 8, y0 - 4), ((x0 + x1) // 2 + 8, y0 - 4)], fill=color, width=2)
```
