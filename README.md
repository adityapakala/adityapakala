<h1 align="center">Aditya Pakala</h1>
<p align="center"><strong>Applied Scientist at Amazon · LLM evaluation, AI agents, and ML systems</strong></p>
<p align="center">
  <a href="#selected-projects">Selected projects</a> ·
  <a href="#engineering-experience">Engineering experience</a> ·
  <a href="https://adityapakala.github.io/">Portfolio</a>
</p>

I build and evaluate AI systems for tasks where the answer needs to be grounded in evidence, from diagnosing failures in distributed systems to verifying claims against text and images. My work spans evaluation datasets, model experiments, backend services, and production observability.

## Selected projects

| Project | What to look for |
| :--- | :--- |
| **[Voice Agent Evals](https://github.com/adityapakala/adityapakala/tree/main/speech-ai/voice-agent-evals)** · Conversational AI | Offline evaluation baseline for multi-turn context, validated tool calls, session isolation and structured traces. |
| **[Evidence Fusion](https://github.com/adityapakala/evidence-fusion)** | Compares rule-based text and RGB evidence controls on 72 synthetic fixtures. |
| **[Byte BPE](https://github.com/adityapakala/byte-bpe)** | Measures byte-pair tokenization efficiency under domain shift. |
| **[RL Exploration](https://github.com/adityapakala/rl-exploration)** | Compares Q-learning exploration schedules over 32 seeds. |
| **[Tiny Post-Training](https://github.com/adityapakala/tiny-posttraining)** · Language modeling | Runs next-token pretraining, supervised fine-tuning, and DPO on a CPU, with held-out metrics after each stage. |
| **[Tool Policy Evals](https://github.com/adityapakala/tool-policy-evals)** · AI security | Tests tenant isolation, request origin, and approval requirements for simulated model-assisted tool calls. |
| **[Confidence Calibration](https://github.com/adityapakala/confidence-calibration)** · Model evaluation | Measures held-out probability calibration and the tradeoff between coverage and error when a classifier abstains. |
| **[Low-Rank Fine-Tuning](https://github.com/adityapakala/low-rank-finetuning)** · Model adaptation | Compares a frozen linear layer, a rank-one adapter, and full fine-tuning on a controlled domain shift. |
| **[Inference Batching](https://github.com/adityapakala/inference-batching)** · ML systems | Simulates inference batching under bursty traffic and compares p95 latency, queueing, and padding. |
| **[Eval Uncertainty](https://github.com/adityapakala/eval-uncertainty)** · Evaluation | Uses paired bootstrap intervals to surface slice-level regressions hidden by aggregate metrics. |
| **[Trace Eval](https://github.com/adityapakala/trace-eval)** · Python, evaluation | Scores root-cause predictions on synthetic service traces, including evidence citations, abstentions, and per-case failures. |
| **[Retrieval Lab](https://github.com/adityapakala/retrieval-lab)** · Python, information retrieval | Compares BM25 and token overlap with Recall@k, mean reciprocal rank, and results for unsupported queries. |
| **[FACTIFY3M](https://aclanthology.org/2023.emnlp-main.945/)** · EMNLP 2023 | Co-authored a multimodal fact-verification benchmark with roughly 3 million samples. It pairs claims with images, synthetic paraphrases, and adversarial stories, and uses who, what, when, where, and why questions to make verification more interpretable. |
| **[Retrieval-Augmented Question Answering](https://github.com/adityapakala/MedMitra-AI---Engineering-Assessment)** · Python, FAISS, T5 | A prototype that retrieves passages with FAISS, generates answers with fine-tuned T5, and exposes inference through Flask. Includes BLEU and ROUGE evaluation. |
| **[Predictive Maintenance for Turbofan Engines](https://doi.org/10.1007/978-981-97-7150-9_19)** · Springer, 2025 | Co-authored a study on equipment failure prediction using NASA C-MAPSS data. Applied SHAP to identify the sensor signals that contributed most to the model’s predictions. |
| **[Interpretable Neural Network for Cardiovascular Risk](https://github.com/adityapakala/cardio_vascular_disease_detection_Applied_Deep_Learning)** · TensorFlow, SHAP | UT Dallas coursework covering training, held-out evaluation, and feature attribution on a public tabular dataset. The team’s model achieved 74% test accuracy. |

## Engineering experience

- **Amazon · Applied Science** — Build LLM evaluation and guardrails for agent-assisted root-cause analysis, with an emphasis on false positives, evidence grounding, and failure diagnosis.
- **Amazon Robotics · Software Engineering** — Worked on robotic storage and tote scheduling, AWS workflows, and CloudWatch observability for operational debugging.
- **Walmart Global Tech · Data Science** — Built retail analytics workflows with Python, Spark, and BigQuery, and delivered model outputs through APIs used by analysts.

**Education** · M.S. in Computer Science, University of Texas · Graduate Certificate in Applied Machine Learning · Dual degree (M.Sc. and B.E.), BITS Pilani
