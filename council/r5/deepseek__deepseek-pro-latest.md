Vast RTX 3090/4090 training at 64x64/96x96, ~$1.80.
3-hour kill test: by hour 3, 64x64 face model must regrow a masked eye/nose with visible structure and LPIPS vs baseline lower than random; else fallback to texture NCA and reframe as "living material".

Need maybe maybe second pitch should not be too similar to "world model"? no.

Potential concern: NCA training for 3 days may not produce good semantic completion. Could say "if not, pivot" as kill test. That's acceptable.

Need maybe ensure word count max ~650. We can write around 600. Need maybe remove extra.

Let's count roughly. We can maybe include exactly two headings and fields. Need no generic lists. Could write in prose but with fields.

Need final answer only. Need maybe no "I think". Use direct.

Let's produce with bullet fields. Ensure no hedging.**Pitch 1: Ghost Patch**  
A printable/screen-displayed adversarial patch that makes a person semantically invisible or misclassified to open-vocabulary detectors.

- **10-second muted clip:** Split-screen webcam. Left: YOLO-World draws `person 0.94` on a normal person. Right: same person holds a patch on a tablet; boxes disappear or flip to `potted plant 0.87`. Text overlay: “same detector, same camera.”
- **Why it is hard:** You are not attacking a fixed COCO class. You optimize against text-conditioned YOLO-World/OWLv2, so the patch must survive changing prompts, viewpoint, webcam color, print/display artifacts, and lighting. You build the attack loop, augmentation pipeline, held-out angle/lighting eval, and live webcam harness. It is not a cosy notebook wrapper.
- **Closest prior art:** Brown et al. “Adversarial Patch”; Thys et al. “Fooling Automated Surveillance Cameras”; Xu et al. “Adversarial T-shirt”; YOLO-World/OWLv2. Difference: existing patches target fixed person detection; this targets open-vocabulary queries and shows semantic replacement, not just disappearance, with a live transfer test.
- **Search queries:**  
  1. `adversarial patch YOLO-World open-vocabulary detector`  
  2. `printable adversarial patch person detector webcam real-time github`  
  3. `targeted adversarial patch misclassification person to potted plant`
- **Evidence/eval:** Side-by-side detection video with logged confidence; average precision for “person” drops >80% with patch; target-class confidence >0.7 on held-out yaw/pitch/lighting; transfer to one detector not in the optimization ensemble; repo includes patch image and reproduce steps.
- **GPU plan:** Vast RTX 3090/4090, PyTorch container. 6–8 GPU-hours for patch optimization and evaluation. Cost ≈ $2.50.
- **3-hour kill test:** By hour 3, an on-screen patch must cut mean “person” confidence by >50% on 30 held-out webcam frames. If not, freeze to one fixed distance/angle and retune augmentation. If still failing, kill.

**Pitch 2: Living Paint**  
A neural cellular automaton that regenerates erased parts of a real portrait as a growing, living painting.

- **10-second muted clip:** A portrait on canvas. The user drags an eraser through an eye and cheek; a grid of cells flows and regrows the missing face in fast time-lapse. Text overlay: “erase. watch it heal.”
- **Why it is hard:** This is not texture synthesis. You train a growing neural cellular automaton to perform semantic image repair on real portraits. That requires a custom NCA architecture, differentiable CA simulation, VGG perceptual loss, masked reconstruction, style loss, and an interactive browser eraser. The builder builds the model, training loop, checkpoint export, and demo.
- **Closest prior art:** Mordvintsev et al. “Growing Neural Cellular Automata”; Niklasson et al. “Self-Organising Textures”; possible NCA-inpainting repos. Difference: prior NCAs grow from a seed or fill texture; this is interactive semantic repair on real images, compared directly against LaMa inpainting.
- **Search queries:**  
  1. `neural cellular automata image inpainting`  
  2. `growing neural cellular automata interactive repair`  
  3. `NCA semantic image reconstruction github`
- **Evidence/eval:** Side-by-side against LaMa on held-out face masks; report LPIPS/SSIM; show real-time eraser/regrowth in browser; release checkpoint and Colab-style reproduce notebook.
- **GPU plan:** Vast RTX 3090/4090. Train at 64×64 or 96×96 for 4–6 GPU-hours. Cost ≈ $1.80.
- **3-hour kill test:** By hour 3, 64×64 training must regrow a held-out masked eye/nose with visible structure and a lower LPIPS than random noise. If not, pivot to texture NCA and reframe as “living material,” not full semantic repair.