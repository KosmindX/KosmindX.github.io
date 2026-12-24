<p align="center"><img src="assets/logo.svg" width="180" alt="KosmindX"></p>

# KosmindX

AI for exploring space.

**Website: https://kosmindx.github.io**

## Ideas to try

### 1. Would it know it is broken?

Satellites can take more photos than they can send home. An onboard model could send only its conclusion, such as "no wildfire here". If radiation has damaged that model, can it notice before people on the ground trust a wrong answer?

- **Why radiation matters:** Model weights sit in memory, and [flight records](https://arxiv.org/abs/2407.11853) show radiation flipping bits in ordinary satellite memory. In a [NASA proton-beam test](https://ntrs.nasa.gov/citations/20170009004), a small GPU module failed in all 16 runs, though the report could not tell which part was hit. Error-correcting memory repairs single flips, so the target is low-cost satellites without it, and errors it cannot repair.
- **What exists:** [NAVI-Orbital](https://arxiv.org/abs/2606.18271) has already run a vision-language model on a satellite. [Random bit flips](https://arxiv.org/abs/2610.22520) make text models produce coherent but wrong answers. [Another study](https://arxiv.org/abs/2611.32503) flips chosen bits in the language part of vision-language models.
- **What looks open:** Random damage that builds up in a vision-language model: vision part against language part, how sure the model stays, and a cheap self-check. We found no paper that covers these together, in a search of arXiv and the web on 24 December 2026.
- **First experiment:** Flip random bits in a small open model that answers questions about satellite photos. Sort its answers into unchanged, clearly broken, and fluent but wrong. Then test whether about 20 photos with known answers can reveal the damage. This simulates the damage on an ordinary GPU; it is not a radiation test.
- **What it must beat:** A checksum already shows that stored weights have changed. The self-check is only useful if it can also tell whether the damage matters, or catch errors that a checksum misses.

### 2. Go, probe or stop?

A rover stuck in soft sand may never get out. When a small onboard multimodal model is unsure about the ground, can it look again or test the surface with a wheel before it commits?

- **What exists:** [A fine-tuned 4B model](https://arxiv.org/abs/2610.19224) drives a simulated lunar rover to docking. [VLM-GroNav](https://arxiv.org/abs/2409.20445) feeds measured slip to a cloud model on Earth. [TERRA](https://arxiv.org/abs/2610.38657) explores actively to adapt a rover, without a language model.
- **What looks open:** Combining a small onboard model, active probing and the risk of getting stuck for good. We found no paper that does all three, in a search of arXiv and the web on 24 December 2026.
- **First experiment:** Ask small open models to spot sand in [AI4Mars](https://zenodo.org/records/15995036) photos and say how sure they are. Are they confidently wrong, and does a closer view fix it? Compare with an ordinary classifier.
- **Then in simulation:** Test wheel probing in [Space Robotics Bench](https://github.com/AndrejOrsula/space_robotics_bench), after checking that its wheel slip in sand is realistic.

## Kosmind-MM: Multimodal foundation models

| Venue | Paper |
|---|---|
| NeurIPS 2026 | [A systematic evaluation of vision-language models for observational astronomical reasoning tasks](https://arxiv.org/abs/2604.24589) |
| ECCV 2026 | [Moonstone: A Multimodal Foundation Model and Benchmark for Lunar Remote Sensing](https://arxiv.org/abs/2607.03644) |
| NeurIPS 2026 | [COSMIO: A Benchmark for Cross-Survey Modality Imputation](https://arxiv.org/abs/2611.04139) |
| NeurIPS 2026 | [Surya 2.0: Beyond 3 Million Tokens - A Multimodal Foundation Model for Full Resolution Heliophysics](https://arxiv.org/abs/2612.19091) |
| CVPR 2025 Highlight | [Galaxy Walker: Geometry-aware VLMs For Galaxy-scale Understanding](https://arxiv.org/abs/2503.18578) |
| NeurIPS 2024 | [The Multimodal Universe: Enabling Large-Scale Machine Learning with 100TB of Astronomical Scientific Data](https://arxiv.org/abs/2412.02527) |
| CVPR 2026 Workshop | [LLaVA-LE: Large Language-and-Vision Assistant for Lunar Exploration](https://arxiv.org/abs/2603.24696) |
| arXiv 2026 | [MarsRetrieval: Benchmarking Vision-Language Models for Planetary-Scale Geospatial Retrieval on Mars](https://arxiv.org/abs/2602.13961) |

| Dataset | Licence | Notes |
|---|---|---|
| [LUCID](https://huggingface.co/datasets/pcvlab/lucid) | CC BY 4.0 | 96k lunar images with captions, 81k question-answer pairs |
| [Moonstone](https://huggingface.co/datasets/ayushprd/Moonstone) | CC BY 4.0 | 28-channel global lunar maps at about 237 m per pixel |
| [Multimodal Universe](https://huggingface.co/MultimodalUniverse) | Varies by source | DESI, SDSS, JWST, Gaia, TESS and more |
| [COSMIO](https://github.com/fw-ic/COSMIO) | See repository | Cross-survey imputation benchmark code |
| [MarsRetrieval](https://huggingface.co/collections/SUSTech/marsretrieval) | See dataset pages | Mars retrieval tasks |
| [AstroMMBench](https://huggingface.co/datasets/sjh11/AstroMMBench) | Not stated | Multimodal astronomy questions |
| [AstroLLaVA Conversations](https://huggingface.co/datasets/UniverseTBD/AstroLLaVA_convos) | CC BY-SA 4.0 | Conversations about astronomical images |

## Kosmind-Agent: Agents for science and missions

| Venue | Paper |
|---|---|
| ICLR 2026 | [ScienceBoard: Evaluating Multimodal Autonomous Agents in Realistic Scientific Workflows](https://arxiv.org/abs/2505.19897) |
| NeurIPS 2025 | [OrbitZoo: Real Orbital Systems Challenges for Reinforcement Learning](https://arxiv.org/abs/2504.04160) |
| ICML 2025 | [Gravity-Bench-v1: A Benchmark on Gravitational Physics Discovery for Agents](https://arxiv.org/abs/2501.18411) |
| NeurIPS 2025 | [AstroVisBench: A Code Benchmark for Scientific Computing and Visualization in Astronomy](https://arxiv.org/abs/2505.20538) |
| AACL-IJCNLP 2026 | [AstroAgentBench: Evaluating Agentic Planning on Space Mission Planning Tasks](https://arxiv.org/abs/2601.11354) |
| arXiv 2026 | [Stargazer: A Scalable Model-Fitting Benchmark Environment for AI Agents under Astrophysical Constraints](https://arxiv.org/abs/2604.15664) |
| arXiv 2025 | [ReplicationBench: Can AI Agents Replicate Astrophysics Research Papers?](https://arxiv.org/abs/2510.24591) |

| Dataset | Licence | Notes |
|---|---|---|
| [AstroVisBench](https://huggingface.co/datasets/sebajoe/AstroVisBench) | CC BY 3.0 on HF, CC BY-SA 4.0 on GitHub | Notebook tasks for astronomy code |
| [Stargazer](https://github.com/AIPS-UofT/Stargazer) | See repository | Model-fitting environment for agents |
| [ScienceBoard](https://qiushisun.github.io/ScienceBoard-Home/) | See project page | Scientific software environment for agents |
| [KSPDG](https://github.com/ARCLab-MIT/kspdg) | See repository | Spacecraft control in Kerbal Space Program |
| [LLM-IOAA](https://github.com/OSU-NLP-Group/LLM-IOAA) | See repository | Astronomy olympiad problems, 2022 to 2025 |

## Kosmind-Vision: Planetary and deep-space vision

| Venue | Paper |
|---|---|
| CVPR 2026 | [MOMO: Mars Orbital Model Foundation Model for Mars Orbital Applications](https://arxiv.org/abs/2604.02719) |
| ECCV 2026 | [STARLINC: Satellite Trail Artifact Removal using Inter-Frame Correlation](https://arxiv.org/abs/2608.29145) |
| NeurIPS 2025 | [Mars-Bench: A Benchmark for Evaluating Foundation Models for Mars Science Tasks](https://arxiv.org/abs/2510.24010) |
| ICCV 2025 | [Deep Space Weather Model: Long-Range Solar Flare Prediction from Multi-Wavelength Images](https://arxiv.org/abs/2508.07847) |
| CVPR 2025 | [A New Statistical Model of Star Speckles for Learning to Detect and Characterize Exoplanets in Direct Imaging Observations](https://arxiv.org/abs/2503.17117) |
| ECCV 2024 | [MARs: Multi-view Attention Regularizations for Patch-based Feature Recognition of Space Terrain](https://arxiv.org/abs/2410.05182) |

| Dataset | Licence | Notes |
|---|---|---|
| [AI4Mars](https://zenodo.org/records/15995036) | CC BY 4.0 | 17.8 GB of rover-view terrain labels |
| [Mars-Bench](https://zenodo.org/communities/mars-bench/records) | CC BY 4.0 on the subsets we checked | Collection of Mars vision tasks |
| [SomBench craters (NAC)](https://huggingface.co/datasets/nasa-ibm-ai4science/Sombench-NAC-Crater-Detection) | CC BY 4.0 | 408 hand-labelled lunar tiles, a quick start |
| [CraterBench-R](https://huggingface.co/datasets/jfang/CraterBench-R) | CC BY 4.0 | 50k gallery craters, 5k verified queries |
| [Galaxy Zoo Evo](https://huggingface.co/datasets/mwalmsley/gz_evo) | CC BY-NC-SA 4.0 | Non-commercial; trained models must be open-sourced on publication |
| [Galaxy10 DECaLS](https://zenodo.org/records/10845026) | CC BY 4.0 | 5.5 GB of galaxy types for beginners |
| [SPEED+](https://zenodo.org/records/5588480) | CC BY 4.0 | 16.9 GB for spacecraft pose estimation |

## Kosmind-Gen: Generative AI and 3D worlds

| Venue | Paper |
|---|---|
| CVPR 2026 Highlight | [Generative Diffusion Priors for 3D Mapping of the Dark Universe](https://arxiv.org/abs/2606.00803) |
| CVPR 2026 | [Dynamic Black-hole Emission Tomography with Physics-informed Neural Fields](https://arxiv.org/abs/2602.08029) |
| CVPR 2026 | [BHCast: Unlocking Black Hole Plasma Dynamics from a Single Blurry Image with Long-Term Forecasting](https://arxiv.org/abs/2603.26777) |
| ECCV 2026 | [Geometric Foundation Model Distillation for Efficient Lunar 3D Reconstruction](https://arxiv.org/abs/2607.01851) |
| NeurIPS 2026 | [FluxFlow: Conservative Flow-Matching for Astronomical Image Super-Resolution](https://arxiv.org/abs/2605.03749) |
| NeurIPS 2026 | [ThousandWorlds: A benchmark for emulating the climates of potentially habitable exoplanets](https://arxiv.org/abs/2606.18338) |
| arXiv 2026 | [MoonGS: High-quality Representation of the Lunar Surface via Gaussian Splatting Using Robust Depth Features from Image Pairs](https://arxiv.org/abs/2610.07110) |

| Dataset | Licence | Notes |
|---|---|---|
| [HiRISE terrain models](https://www.uahirise.org/dtm/) | See website | High-resolution Mars elevation models |
| [LROC products](https://data.lroc.im-ldi.com/lroc/rdr_product_select) | See website | Lunar orbital images and terrain |
| [MoonBlender](https://modelscope.cn/datasets/xiaoc57/MoonBlender/) | See website | Lunar 3D reconstruction data from MoonGS |
| [ThousandWorlds](https://github.com/astroautomata/ThousandWorlds) | See repository | Exoplanet climate simulations and code |
| [SimMars6K](https://zenodo.org/records/7707898) | CC BY 4.0 | 13.6 GB of simulated Mars data |
| [MOMO pre-training data](https://huggingface.co/datasets/Mirali33/MOMO-pretraining-data) | CC BY 4.0 | HiRISE, CTX and THEMIS orbital images |

## Kosmind-Rover: Embodied AI beyond Earth

| Venue | Paper |
|---|---|
| ICLR 2026 | [From Seeing to Doing: Bridging Reasoning and Decision for Robotic Manipulation](https://arxiv.org/abs/2505.08548) |
| arXiv 2026 | [AeroDive: Skydive as a Zero-Shot Pilot for Aerial Vision-Language Navigation](https://arxiv.org/abs/2612.30655) |
| arXiv 2026 | [DexSkydive: Real-Time Computer-Use Agents Steer In-Hand Manipulation through a Curve Dynamics Model](https://arxiv.org/abs/2612.30130) |
| arXiv 2026 | [SuperServo: How Can Precise System 0 Empower System 2 for Robotics?](https://arxiv.org/abs/2612.28275) |
| arXiv 2026 | [Large Multimodal Models for Direct Robot Control: GPT-6 as a Beginning](https://arxiv.org/abs/2610.28259) |
| arXiv 2026 | [OWLS: Open-world Language-conditioned Speed Fields for Zero-Shot Rover Navigation](https://arxiv.org/abs/2610.32596) |
| arXiv 2026 | [AstroBench: Benchmarking Free-Floating Capture and Space Robotic Manipulation](https://arxiv.org/abs/2610.31064) |
| arXiv 2026 | [MARE: Shadow-Aware Simulation and Ground Truth for Lunar Rover Perception Under Low Sun](https://arxiv.org/abs/2610.28465) |
| iSpaRo 2025 | [Sim2Dust: Mastering Dynamic Waypoint Tracking on Granular Media](https://arxiv.org/abs/2508.11503) |
| arXiv 2025 | [Space Robotics Bench: Robot Learning Beyond Earth](https://arxiv.org/abs/2509.23328) |

| Dataset | Licence | Notes |
|---|---|---|
| [MARE dataset](https://huggingface.co/datasets/raulcastar/mare-lunar-rover-dataset) | CC BY 4.0 | 5,040 samples with depth, shadow and event data |
| [LuSNAR](https://huggingface.co/datasets/xuboluo2001/LuSNAR) | MIT | Multi-sensor lunar navigation data |
| [Space Robotics Bench](https://github.com/AndrejOrsula/space_robotics_bench) | MIT or Apache 2.0 | Simulation tasks for space robots |
| [OmniLRS](https://github.com/OmniLRS/OmniLRS) | BSD 3-Clause | Lunar robotics simulator on Omniverse |
| [RLRoverLab](https://github.com/abmoRobotics/RLRoverLab) | See repository | Rover reinforcement learning in Isaac Sim |
| [AstroBench](https://github.com/AstroUpLab/AstroBench) | See repository | Orbital capture and manipulation tasks |
| [Planetary emulation terrain](https://starslab.ca/enav-planetary-dataset/) | See website | Real rover drives on Mars-like ground |

## Kosmind-Compute: AI computing in space

| Venue | Paper |
|---|---|
| arXiv 2026 | [NAVI-Orbital: First In-Orbit Demonstration of a Zero-Shot Vision-Language Model for Autonomous Earth Observation](https://arxiv.org/abs/2606.18271) |
| arXiv 2026 | [A Radiation-Hardened, Fault-Aware Quantized Neural Network That Self-Heals](https://arxiv.org/abs/2610.27621) |
| SPAICE 2026 | [Exploring the Trade-Off Between Structured Pruning and Fault Tolerance in Deep Neural Networks for Space Applications](https://arxiv.org/abs/2610.03117) |
| arXiv 2026 | [Compressing Onboard Language Models for Space Robots under a Behavioral-Fidelity Requirement](https://arxiv.org/abs/2610.29302) |
| arXiv 2026 | [Iapetus: Content-Aware Hierarchical Scheduling for Collaborative ViT Inference in LEO Satellite Networks](https://arxiv.org/abs/2609.03318) |
| HotCarbon 2026 | [Hot AI in Cold Space: Thermal-Crosstalk-Aware Scheduling for Sustainable Orbital AI Clusters](https://arxiv.org/abs/2606.26150) |
| arXiv 2026 | [AstraLLM: Serving Multi-Turn LLM Sessions Across Orbital Data-Center Satellites](https://arxiv.org/abs/2611.40049) |
| arXiv 2026 | [AsterMind V1: Exploring Space Intelligence](https://arxiv.org/abs/2611.35599) |

| Tool | Licence | Notes |
|---|---|---|
| [PASEOS](https://github.com/aidotse/PASEOS) | GPL 3.0 | Simulates the operating conditions of multiple spacecraft |
| [AsterMind](https://github.com/GUANYU-Tech/AsterMind) | See repository | Simulator for language models served from orbit |
| [cote](https://github.com/CMUAbstract/cote) | MIT | Orbital edge computing simulator |
| [PyTorchFI](https://github.com/pytorchfi/pytorchfi) | See repository | Injects faults into PyTorch models while they run |
| [Hypatia](https://github.com/snkas/hypatia) | See repository | Low Earth orbit satellite network simulator |

## Blogs and news

- [NASA's Perseverance Rover Completes First AI-Planned Drive on Mars](https://www.nasa.gov/missions/mars-2020-perseverance/perseverance-rover/nasas-perseverance-rover-completes-first-ai-planned-drive-on-mars) (NASA, Jan 2026). Vision-language models chose the waypoints for two real Mars drives. Engineers checked the plans before sending them.
- [Claude AI Powers NASA's First AI-Planned Mars Rover Drive](https://www.anthropic.com/features/claude-on-mars) (Anthropic). How Claude wrote the rover commands for those two drives.
- [Astrolab's upcoming rover will run the first LLMs on the moon](https://www.technologyreview.com/2026/10/20/1147360/astrolab-upcoming-rover-llms-on-the-moon/) (MIT Technology Review, Oct 2026). A plan to run language models on a lunar rover. Not yet a result.
- [NASA, IBM Launch AI Foundation Model for Lunar Science](https://science.nasa.gov/science-research/artificial-intelligence-lunar-foundation-model/) (NASA Science, Sep 2026). An open lunar model trained on about 2 million orbital image tiles.
- [Exploring a space-based, scalable AI infrastructure system design](https://research.google/blog/exploring-a-space-based-scalable-ai-infrastructure-system-design/) (Google Research, Nov 2025). Includes proton-beam radiation tests of a TPU. Memory was the most sensitive part.
- [Nvidia-backed Starcloud trains first AI model in space](https://www.cnbc.com/2025/12/10/nvidia-backed-starcloud-trains-first-ai-model-in-space-orbital-data-centers.html) (CNBC, Dec 2025). A single satellite with one H100 GPU. A test, not a data centre.

## Update the site

Edit `data.py`, then run `python3 check.py` and `python3 build.py`.

Contact: KosmindX@gmail.com

KosmindX is an independent project, not affiliated with NASA or any space agency.
