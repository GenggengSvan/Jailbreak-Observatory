# Jailbreak-Observatory

## 🌐 [Open the Interactive Jailbreak Observatory →](https://genggengsvan.github.io/Jailbreak-Observatory/)

[![Live visualization](https://img.shields.io/badge/Live-Interactive_Research_Map-56d6a4?style=for-the-badge&logo=githubpages&logoColor=white)](https://genggengsvan.github.io/Jailbreak-Observatory/)

[![Awesome](https://cdn.rawgit.com/sindresorhus/awesome/d7305f38d29fed78fa85652e3a63e154dd8e8829/media/badge.svg)](https://github.com/GenggengSvan/Jailbreak-Observatory)
[![GitHub Repo stars](https://img.shields.io/github/stars/GenggengSvan/Jailbreak-Observatory)](https://github.com/GenggengSvan/Jailbreak-Observatory)
<img src="https://img.shields.io/badge/Jailbreak-green">

## 🔭 Interactive Research Map

Explore the collection as a visual timeline of attacks, defenses, benchmarks, and mechanism studies:

Select a paper to reveal metadata-derived research neighbors and attack–defense counterpoints. The original Markdown collection remains the source of truth; the visualization dataset is rebuilt automatically for GitHub Pages.

KDD and IJCAI historical records are collected by `scripts/update_conference_papers.py`; ICASSP 2024–2025 are backfilled from the official accepted list/program plus IEEE Xplore by `scripts/update_icassp_history.py`; 2026 records are collected across official proceedings, accepted-paper indexes, and conference programs by `scripts/update_2026_papers.py`. `Published` means a formal proceedings/DOI record exists, while `Accepted` means the title is verifiable on an official acceptance or program page. Preprints alone are not eligible. Title candidates are filtered and classified with title + abstract signals.

> [!Important]
>
> In this repository, you can find 📊 the [acceptance status of papers related to Jailbreak research](#document-list-by-conference) and 📑 the [Jailbreak articles with more than 50 citations](#cite).

***If you find our project valuable, we would greatly appreciate it if you could give us a star~*⭐**

---
<a id="document-list-by-conference"></a>
## 📊 Document List by Conference

<table>
<tr><th style='text-align:center'>Conference</th><th style='text-align:center'>Year</th><th style='text-align:center'>Document</th><th style='text-align:center'>Papers Count</th></tr>
<tr><td style='text-align:center;vertical-align:middle' rowspan='4'><strong>NIPS</strong></td><td style='text-align:center'>2026</td><td><a href='Conference/NIPS/nips2026.md'>NIPS2026</a></td><td style='text-align:center'>37</td></tr>
<tr><td style='text-align:center'>2025</td><td><a href='Conference/NIPS/nips2025.md'>NIPS2025</a></td><td style='text-align:center'>37</td></tr>
<tr><td style='text-align:center'>2024</td><td><a href='Conference/NIPS/nips2024.md'>NIPS2024</a></td><td style='text-align:center'>33</td></tr>
<tr><td style='text-align:center'>2023</td><td><a href='Conference/NIPS/nips2023.md'>NIPS2023</a></td><td style='text-align:center'>2</td></tr>
<tr><td style='text-align:center;vertical-align:middle' rowspan='3'><strong>ICLR</strong></td><td style='text-align:center'>2026</td><td><a href='Conference/ICLR/iclr2026.md'>ICLR2026</a></td><td style='text-align:center'>46</td></tr>
<tr><td style='text-align:center'>2025</td><td><a href='Conference/ICLR/iclr2025.md'>ICLR2025</a></td><td style='text-align:center'>35</td></tr>
<tr><td style='text-align:center'>2024</td><td><a href='Conference/ICLR/iclr2024.md'>ICLR2024</a></td><td style='text-align:center'>8</td></tr>
<tr><td style='text-align:center;vertical-align:middle' rowspan='3'><strong>ICML</strong></td><td style='text-align:center'>2026</td><td><a href='Conference/ICML/icml2026.md'>ICML2026</a></td><td style='text-align:center'>47</td></tr>
<tr><td style='text-align:center'>2025</td><td><a href='Conference/ICML/icml2025.md'>ICML2025</a></td><td style='text-align:center'>23</td></tr>
<tr><td style='text-align:center'>2024</td><td><a href='Conference/ICML/icml2024.md'>ICML2024</a></td><td style='text-align:center'>10</td></tr>
<tr><td style='text-align:center;vertical-align:middle' rowspan='3'><strong>AAAI</strong></td><td style='text-align:center'>2026</td><td><a href='Conference/AAAI/aaai2026.md'>AAAI2026</a></td><td style='text-align:center'>21</td></tr>
<tr><td style='text-align:center'>2025</td><td><a href='Conference/AAAI/aaai2025.md'>AAAI2025</a></td><td style='text-align:center'>17</td></tr>
<tr><td style='text-align:center'>2024</td><td><a href='Conference/AAAI/aaai2024.md'>AAAI2024</a></td><td style='text-align:center'>1</td></tr>
<tr><td style='text-align:center;vertical-align:middle' rowspan='3'><strong>ACL</strong></td><td style='text-align:center'>2026</td><td><a href='Conference/ACL/acl2026.md'>ACL2026</a></td><td style='text-align:center'>42</td></tr>
<tr><td style='text-align:center'>2025</td><td><a href='Conference/ACL/acl2025.md'>ACL2025</a></td><td style='text-align:center'>59</td></tr>
<tr><td style='text-align:center'>2024</td><td><a href='Conference/ACL/acl2024.md'>ACL2024</a></td><td style='text-align:center'>18</td></tr>
<tr><td style='text-align:center;vertical-align:middle' rowspan='3'><strong>EMNLP</strong></td><td style='text-align:center'>2026</td><td><a href='Conference/EMNLP/emnlp2026.md'>EMNLP2026</a></td><td style='text-align:center'>105</td></tr>
<tr><td style='text-align:center'>2024</td><td><a href='Conference/EMNLP/emnlp2024.md'>EMNLP2024</a></td><td style='text-align:center'>20</td></tr>
<tr><td style='text-align:center'>2023</td><td><a href='Conference/EMNLP/emnlp2023.md'>EMNLP2023</a></td><td style='text-align:center'>4</td></tr>
<tr><td style='text-align:center;vertical-align:middle' rowspan='2'><strong>NAACL</strong></td><td style='text-align:center'>2025</td><td><a href='Conference/NAACL/naacl2025.md'>NAACL2025</a></td><td style='text-align:center'>26</td></tr>
<tr><td style='text-align:center'>2024</td><td><a href='Conference/NAACL/naacl2024.md'>NAACL2024</a></td><td style='text-align:center'>6</td></tr>
<tr><td style='text-align:center;vertical-align:middle' rowspan='2'><strong>WWW</strong></td><td style='text-align:center'>2026</td><td><a href='Conference/WWW/www2026.md'>WWW2026</a></td><td style='text-align:center'>2</td></tr>
<tr><td style='text-align:center'>2025</td><td><a href='Conference/WWW/www2025.md'>WWW2025</a></td><td style='text-align:center'>2</td></tr>
<tr><td style='text-align:center;vertical-align:middle' rowspan='3'><strong>SP</strong></td><td style='text-align:center'>2026</td><td><a href='Conference/SP/sp2026.md'>SP2026</a></td><td style='text-align:center'>8</td></tr>
<tr><td style='text-align:center'>2025</td><td><a href='Conference/SP/sp2025.md'>SP2025</a></td><td style='text-align:center'>2</td></tr>
<tr><td style='text-align:center'>2024</td><td><a href='Conference/SP/sp2024.md'>SP2024</a></td><td style='text-align:center'>1</td></tr>
<tr><td style='text-align:center;vertical-align:middle' rowspan='2'><strong>CCS</strong></td><td style='text-align:center'>2026</td><td><a href='Conference/CCS/ccs2026.md'>CCS2026</a></td><td style='text-align:center'>3</td></tr>
<tr><td style='text-align:center'>2024</td><td><a href='Conference/CCS/ccs2024.md'>CCS2024</a></td><td style='text-align:center'>1</td></tr>
<tr><td style='text-align:center;vertical-align:middle' rowspan='2'><strong>NDSS</strong></td><td style='text-align:center'>2026</td><td><a href='Conference/NDSS/ndss2026.md'>NDSS2026</a></td><td style='text-align:center'>8</td></tr>
<tr><td style='text-align:center'>2024</td><td><a href='Conference/NDSS/ndss2024_fall.md'>NDSS2024</a></td><td style='text-align:center'>1</td></tr>
<tr><td style='text-align:center;vertical-align:middle' rowspan='4'><strong>KDD</strong></td><td style='text-align:center'>2026</td><td><a href='Conference/KDD/kdd2026.md'>KDD2026</a></td><td style='text-align:center'>1</td></tr>
<tr><td style='text-align:center'>2025</td><td><a href='Conference/KDD/kdd2025.md'>KDD2025</a></td><td style='text-align:center'>2</td></tr>
<tr><td style='text-align:center'>2024</td><td><a href='Conference/KDD/kdd2024.md'>KDD2024</a></td><td style='text-align:center'>1</td></tr>
<tr><td style='text-align:center'>2023</td><td><a href='Conference/KDD/kdd2023.md'>KDD2023</a></td><td style='text-align:center'>0</td></tr>
<tr><td style='text-align:center;vertical-align:middle' rowspan='4'><strong>IJCAI</strong></td><td style='text-align:center'>2026</td><td><a href='Conference/IJCAI/ijcai2026.md'>IJCAI2026</a></td><td style='text-align:center'>1</td></tr>
<tr><td style='text-align:center'>2025</td><td><a href='Conference/IJCAI/ijcai2025.md'>IJCAI2025</a></td><td style='text-align:center'>4</td></tr>
<tr><td style='text-align:center'>2024</td><td><a href='Conference/IJCAI/ijcai2024.md'>IJCAI2024</a></td><td style='text-align:center'>1</td></tr>
<tr><td style='text-align:center'>2023</td><td><a href='Conference/IJCAI/ijcai2023.md'>IJCAI2023</a></td><td style='text-align:center'>0</td></tr>
<tr><td style='text-align:center;vertical-align:middle' rowspan='1'><strong>USENIX Security</strong></td><td style='text-align:center'>2026</td><td><a href='Conference/USENIX Security/usenixsecurity2026.md'>USENIX Security2026</a></td><td style='text-align:center'>10</td></tr>
<tr><td style='text-align:center;vertical-align:middle' rowspan='3'><strong>ICASSP</strong></td><td style='text-align:center'>2026</td><td><a href='Conference/ICASSP/icassp2026.md'>ICASSP2026</a></td><td style='text-align:center'>15</td></tr>
<tr><td style='text-align:center'>2025</td><td><a href='Conference/ICASSP/icassp2025.md'>ICASSP2025</a></td><td style='text-align:center'>4</td></tr>
<tr><td style='text-align:center'>2024</td><td><a href='Conference/ICASSP/icassp2024.md'>ICASSP2024</a></td><td style='text-align:center'>1</td></tr>
</table>


## 📋 Legend

- **Conference**: Academic conference (NIPS, ICLR, etc.)
- **Papers Count**: Number of papers collection documents in this conference
- **Document**: Each link points to a Markdown file containing classified and analyzed research papers

#### Document Content
Each document typically contains:
- Paper title and metadata
- Classification (Attack/Defense/Benchmark/Mechanism/Other)
- LLM type (Text/Vision/Hybrid/Agent)
- Average rating scores
- Direct links to original papers

---
<a id="cite"></a>
## 📑 Articles with More Than 50 Citations

## Summary Table
For full details, see the <a href='citations_over_50.md'>articles with more than 50 citations</a> (Google Scholar; refreshed monthly).

Citation counts are refreshed by [`.github/workflows/update-citations.yml`](.github/workflows/update-citations.yml) on the first day of each month. Every run appends its query summary, citation changes, threshold crossings, and resulting snapshot to [`data/citation_history.json`](data/citation_history.json). Because Google Scholar does not provide an official public API, the workflow uses SerpApi's Google Scholar engine; add a repository secret named `SERPAPI_API_KEY` before enabling the scheduled run. The workflow checks at most 250 papers per month (the current free-plan quota): papers already tracked are prioritized, while other conference candidates rotate across later runs. If Google Scholar returns a CAPTCHA, rate-limit, empty result, or an uncertain title match, the script keeps the previous value and refuses to publish an incomplete refresh.

The latest-edition conference check runs separately through [`.github/workflows/update-latest-papers.yml`](.github/workflows/update-latest-papers.yml). It calls a venue-specific adapter for each conference and records per-venue results in [`data/conference_update_history.json`](data/conference_update_history.json); a parser failure for one conference does not block the others.

<table>
  <thead><tr><th>Target</th><th>Category</th><th>Title</th><th>Citations</th></tr></thead>
  <tbody>
  <tr><td>Text</td><td>Attack</td><td>AutoDAN: Generating Stealthy Jailbreak Prompts on Aligned Large Language Models</td><td>1911</td></tr>
  <tr><td>Text</td><td>Benchmark</td><td>&quot;Do Anything Now&quot;: Characterizing and Evaluating In-The-Wild Jailbreak Prompts on Large Language Models</td><td>1877</td></tr>
  <tr><td>Text</td><td>Defense</td><td>Automatic Prompt Optimization with &quot;Gradient Descent&quot; and Beam Search</td><td>1284</td></tr>
  <tr><td>Text</td><td>Attack</td><td>How Johnny Can Persuade LLMs to Jailbreak Them: Rethinking Persuasion to Challenge AI Safety by Humanizing LLMs</td><td>1021</td></tr>
  <tr><td>Text</td><td>Benchmark</td><td>DecodingTrust: A Comprehensive Assessment of Trustworthiness in GPT Models</td><td>1017</td></tr>
  <tr><td>Text</td><td>Benchmark</td><td>A StrongREJECT for Empty Jailbreaks</td><td>950</td></tr>
  <tr><td>Agent</td><td>Benchmark</td><td>AgentHarm: A Benchmark for Measuring Harmfulness of LLM Agents</td><td>896</td></tr>
  <tr><td>Agent</td><td>Benchmark</td><td>Benchmarking and Defending against Indirect Prompt Injection Attacks on Large Language Models</td><td>838</td></tr>
  <tr><td>Text</td><td>Attack</td><td>GPTFUZZER: Red Teaming Large Language Models with Auto-Generated Jailbreak Prompts</td><td>833</td></tr>
  <tr><td>Text</td><td>Defense</td><td>Multilingual Jailbreak Challenges in Large Language Models</td><td>746</td></tr>
  <tr><td>Vision</td><td>Attack</td><td>Visual Adversarial Examples Jailbreak Aligned Large Language Models</td><td>733</td></tr>
  <tr><td>Text</td><td>Attack</td><td>Catastrophic Jailbreak of Open-source LLMs via Exploiting Generation</td><td>709</td></tr>
  <tr><td>Hybrid</td><td>Attack</td><td>Great, Now Write an Article About That: The Crescendo Multi-Turn LLM Jailbreak Attack</td><td>688</td></tr>
  <tr><td>Text</td><td>Attack</td><td>Jailbreak and Guard Aligned Language Models with Only Few In-Context Demonstrations</td><td>658</td></tr>
  <tr><td>Text</td><td>Defense</td><td>Defending ChatGPT against jailbreak attack via self-reminders</td><td>644</td></tr>
  <tr><td>Text</td><td>Attack</td><td>Low-Resource Languages Jailbreak GPT-4</td><td>627</td></tr>
  <tr><td>Text</td><td>Other</td><td>Jailbreak Attacks and Defenses Against Large Language Models: A Survey</td><td>554</td></tr>
  <tr><td>Text</td><td>Attack</td><td>A Wolf in Sheep’s Clothing: Generalized Nested Jailbreak Prompts can Fool Large Language Models Easily</td><td>457</td></tr>
  <tr><td>Vision</td><td>Attack</td><td>Jailbreak in pieces: Compositional Adversarial Attacks on Multi-Modal Language Models</td><td>452</td></tr>
  <tr><td>Text</td><td>Defense</td><td>SafeDecoding: Defending against Jailbreak Attacks via Safety-Aware Decoding</td><td>416</td></tr>
  <tr><td>Text</td><td>Attack</td><td>ArtPrompt: ASCII Art-based Jailbreak Attacks against Aligned LLMs</td><td>410</td></tr>
  <tr><td>Text</td><td>Mechanism</td><td>Assessing the Brittleness of Safety Alignment via Pruning and Low-Rank Modifications</td><td>372</td></tr>
  <tr><td>Vision</td><td>Benchmark</td><td>JailBreakV: A Benchmark for Assessing the Robustness of MultiModal Large Language Models against Jailbreak Attacks</td><td>353</td></tr>
  <tr><td>Text</td><td>Attack</td><td>AutoDAN-Turbo: A Lifelong Agent for Strategy Self-Exploration to Jailbreak LLMs</td><td>329</td></tr>
  <tr><td>Text</td><td>Defense</td><td>Defending Against Alignment-Breaking Attacks via Robustly Aligned LLM</td><td>317</td></tr>
  <tr><td>Hybrid</td><td>Attack</td><td>Agent Smith: A Single Image Can Jailbreak One Million Multimodal LLM Agents Exponentially Fast</td><td>301</td></tr>
  <tr><td>Text</td><td>Attack</td><td>AdvPrompter: Fast Adaptive Adversarial Prompting for LLMs</td><td>295</td></tr>
  <tr><td>Text</td><td>Attack</td><td>COLD-Attack: Jailbreaking LLMs with Stealthiness and Controllability</td><td>288</td></tr>
  <tr><td>Text</td><td>Benchmark</td><td>A Comprehensive Study of Jailbreak Attack versus Defense for Large Language Models</td><td>285</td></tr>
  <tr><td>Text</td><td>Defense</td><td>Defending Large Language Models Against Jailbreaking Attacks Through Goal Prioritization</td><td>283</td></tr>
  <tr><td>Text</td><td>Attack</td><td>Don&#x27;t Listen To Me: Understanding and Exploring Jailbreak Prompts of Large Language Models</td><td>281</td></tr>
  <tr><td>Agent</td><td>Defense</td><td>AutoDefense: Multi-Agent LLM Defense against Jailbreak Attacks</td><td>280</td></tr>
  <tr><td>Text</td><td>Attack</td><td>Jailbreaker: Automated Jailbreak Across Multiple Large Language Model Chatbots</td><td>277</td></tr>
  <tr><td>Text</td><td>Mechanism</td><td>A Mechanistic Understanding of Alignment Algorithms: A Case Study on DPO and Toxicity</td><td>273</td></tr>
  <tr><td>Text</td><td>Attack</td><td>Universal Jailbreak Backdoors from Poisoned Human Feedback</td><td>239</td></tr>
  <tr><td>Text</td><td>Defense</td><td>Distributional Preference Learning: Understanding and Accounting for Hidden Context in RLHF</td><td>222</td></tr>
  <tr><td>Text</td><td>Attack</td><td>DrAttack: Prompt Decomposition and Reconstruction Makes Powerful LLMs Jailbreakers</td><td>218</td></tr>
  <tr><td>Text</td><td>Attack</td><td>FlipAttack: Jailbreak LLMs via Flipping</td><td>210</td></tr>
  <tr><td>Text</td><td>Attack</td><td>FuzzLLM: A Novel and Universal Fuzzing Framework for Proactively Discovering Jailbreak Vulnerabilities in Large Language Models</td><td>187</td></tr>
  <tr><td>Vision</td><td>Attack</td><td>Jailbreak Vision Language Models via Bi-Modal Adversarial Prompt</td><td>177</td></tr>
  <tr><td>Text</td><td>Defense</td><td>GradSafe: Detecting Jailbreak Prompts for LLMs via Safety-Critical Gradient Analysis</td><td>175</td></tr>
  <tr><td>Text</td><td>Benchmark</td><td>Comprehensive Assessment of Jailbreak Attacks Against LLMs</td><td>168</td></tr>
  <tr><td>Text</td><td>Attack</td><td>Cognitive Overload: Jailbreaking Large Language Models with Overloaded Logical Thinking</td><td>157</td></tr>
  <tr><td>Text</td><td>Defense</td><td>Defending Large Language Models against Jailbreak Attacks via Semantic Smoothing</td><td>149</td></tr>
  <tr><td>Text</td><td>Mechanism</td><td>How Alignment and Jailbreak Work: Explain LLM Safety through Intermediate Hidden States</td><td>148</td></tr>
  <tr><td>Hybrid</td><td>Attack</td><td>Best-of-N Jailbreaking</td><td>144</td></tr>
  <tr><td>Text</td><td>Attack</td><td>Don’t Say No: Jailbreaking LLM by Suppressing Refusal</td><td>143</td></tr>
  <tr><td>Text</td><td>Benchmark</td><td>ChunkKV: Semantic-Preserving KV Cache Compression for Efficient Long-Context LLM Inference</td><td>142</td></tr>
  <tr><td>Text</td><td>Defense</td><td>Gradient Cuff: Detecting Jailbreak Attacks on Large Language Models by Exploring Refusal Loss Landscapes</td><td>142</td></tr>
  <tr><td>Text</td><td>Defense</td><td>Defending LLMs against Jailbreaking Attacks via Backtranslation</td><td>137</td></tr>
  <tr><td>Text</td><td>Attack</td><td>Does Refusal Training in LLMs Generalize to the Past Tense?</td><td>134</td></tr>
  <tr><td>Text</td><td>Defense</td><td>DeAL: Decoding-time Alignment for Large Language Models</td><td>131</td></tr>
  <tr><td>Text</td><td>Defense</td><td>Intention Analysis Makes LLMs A Good Jailbreak Defender</td><td>131</td></tr>
  <tr><td>Text</td><td>Attack</td><td>Play Guessing Game with LLM: Indirect Jailbreak Attack with Implicit Clues</td><td>126</td></tr>
  <tr><td>Text</td><td>Attack</td><td>Fast Adversarial Attacks on Language Models In One GPU Minute</td><td>123</td></tr>
  <tr><td>Text</td><td>Defense</td><td>Defending Large Language Models Against Jailbreak Attacks via Layer-specific Editing</td><td>119</td></tr>
  <tr><td>Vision</td><td>Attack</td><td>Visual-RolePlay: Universal Jailbreak Attack on MultiModal Large Language Models via Role-playing Image Characte</td><td>118</td></tr>
  <tr><td>Text</td><td>Mechanism</td><td>Towards Understanding Jailbreak Attacks in LLMs: A Representation Space Analysis</td><td>110</td></tr>
  <tr><td>Text</td><td>Defense</td><td>Fight Back Against Jailbreaking via Prompt Adversarial Tuning</td><td>109</td></tr>
  <tr><td>Agent</td><td>Attack</td><td>AttriGuard: Defeating Indirect Prompt Injection in LLM Agents via Causal Attribution of Tool Invocations</td><td>108</td></tr>
  <tr><td>Text</td><td>Benchmark</td><td>JailbreakRadar: Comprehensive Assessment of Jailbreak Attacks Against LLMs</td><td>106</td></tr>
  <tr><td>Vision</td><td>Attack</td><td>Jailbreak Large Vision-Language Models Through Multi-Modal Linkage</td><td>105</td></tr>
  <tr><td>Text</td><td>Unknown</td><td>A Cross-Language Investigation into Jailbreak Attacks in Large Language Models</td><td>101</td></tr>
  <tr><td>Text</td><td>Benchmark</td><td>Latent Jailbreak: A Benchmark for Evaluating Text Safety and Output Robustness of Large Language Models</td><td>101</td></tr>
  <tr><td>Text</td><td>Attack</td><td>Pandora: Jailbreak GPTs by Retrieval Augmented Generation Poisoning</td><td>101</td></tr>
  <tr><td>Text</td><td>Attack</td><td>Boosting Jailbreak Attack with Momentum</td><td>97</td></tr>
  <tr><td>Text</td><td>Attack</td><td>Constitutional Classifiers++: Efficient Production-Grade Defenses against Universal Jailbreaks</td><td>97</td></tr>
  <tr><td>Hybrid</td><td>Attack</td><td>BadRobot: Jailbreaking Embodied LLM Agents in the Physical World</td><td>89</td></tr>
  <tr><td>Text</td><td>Benchmark</td><td>AttackEval: How to Evaluate the Effectiveness of Jailbreak Attacking on Large Language Models</td><td>88</td></tr>
  <tr><td>Vision</td><td>Attack</td><td>Query-Relevant Images Jailbreak Large Multi-Modal Models</td><td>88</td></tr>
  <tr><td>Text</td><td>Benchmark</td><td>AlphaSteer: Learning Refusal Steering with Principled Null-Space Constraint</td><td>87</td></tr>
  <tr><td>Text</td><td>Defense</td><td>Defensive Prompt Patch: A Robust and Generalizable Defense of Large Language Models against Jailbreak Attacks</td><td>87</td></tr>
  <tr><td>Text</td><td>Attack</td><td>Automated Red Teaming with GOAT: the Generative Offensive Agent Tester</td><td>86</td></tr>
  <tr><td>Text</td><td>Benchmark</td><td>Bag of Tricks: Benchmarking of Jailbreak Attacks on LLMs</td><td>86</td></tr>
  <tr><td>Agent</td><td>Attack</td><td>Agents Under Siege: Breaking Pragmatic Multi-Agent LLM Systems with Optimized Prompt Attacks</td><td>83</td></tr>
  <tr><td>Text</td><td>Benchmark</td><td>JAILJUDGE: A Comprehensive Jailbreak Judge Benchmark with Multi-Agent Enhanced Explanation Evaluation Framework</td><td>83</td></tr>
  <tr><td>Text</td><td>Defense</td><td>A Theoretical Understanding of Self-Correction through In-context Alignment</td><td>81</td></tr>
  <tr><td>Text</td><td>Attack</td><td>Perception-guided Jailbreak against Text-to-Image Models</td><td>80</td></tr>
  <tr><td>Text</td><td>Defense</td><td>$R^2$-Guard: Robust Reasoning Enabled LLM Guardrail via Knowledge-Enhanced Logical Reasoning</td><td>79</td></tr>
  <tr><td>Text</td><td>Defense</td><td>Mitigating Fine-tuning based Jailbreak Attack with Backdoor Enhanced Safety Alignment</td><td>78</td></tr>
  <tr><td>Text</td><td>Defense</td><td>Mitigating Fine-tuning Jailbreak Attack with Backdoor Enhanced Alignment</td><td>78</td></tr>
  <tr><td>Text</td><td>Attack</td><td>Semantic Mirror Jailbreak: Genetic Algorithm Based Jailbreak Prompts Against Open-source LLMs</td><td>78</td></tr>
  <tr><td>Vision</td><td>Benchmark</td><td>Arondight: Red Teaming Large Vision Language Models with Auto-generated Multi-modal Jailbreak Prompts</td><td>77</td></tr>
  <tr><td>Agent</td><td>Attack</td><td>ChatInject: Abusing Chat Templates for Prompt Injection in LLM Agents</td><td>74</td></tr>
  <tr><td>Text</td><td>Attack</td><td>Multi-Turn Context Jailbreak Attack on Large Language Models From First Principles</td><td>74</td></tr>
  <tr><td>Text</td><td>Defense</td><td>Jailbreak Antidote: Runtime Safety-Utility Balance via Sparse Representation Adjustment in Large Language Models</td><td>69</td></tr>
  <tr><td>Text</td><td>Defense</td><td>BackdoorAlign: Mitigating Fine-tuning based Jailbreak Attack with Backdoor Enhanced Safety Alignment</td><td>67</td></tr>
  <tr><td>Text</td><td>Benchmark</td><td>Fake Alignment: Are LLMs Really Aligned Well?</td><td>67</td></tr>
  <tr><td>Hybrid</td><td>Benchmark</td><td>LLM Jailbreak Attack versus Defense Techniques - A Comprehensive Study</td><td>67</td></tr>
  <tr><td>Text</td><td>Defense</td><td>Intention Analysis Prompting Makes Large Language Models A Good Jailbreak Defender</td><td>66</td></tr>
  <tr><td>Text</td><td>Defense</td><td>Defending Jailbreak Prompts via In-Context Adversarial Game</td><td>65</td></tr>
  <tr><td>Hybrid</td><td>Attack</td><td>AdvWave: Stealthy Adversarial Jailbreak Attack against Large Audio-Language Models</td><td>64</td></tr>
  <tr><td>Text</td><td>Attack</td><td>All in How You Ask for It: Simple Black-Box Method for Jailbreak Attacks</td><td>64</td></tr>
  <tr><td>Text</td><td>Attack</td><td>Distract Large Language Models for Automatic Jailbreak Attack</td><td>62</td></tr>
  <tr><td>Text</td><td>Benchmark</td><td>JailbreakEval: An Integrated Toolkit for Evaluating Jailbreak Attempts Against Large Language Models</td><td>62</td></tr>
  <tr><td>Text</td><td>Mechanism</td><td>Understanding Jailbreak Success: A Study of Latent Space Dynamics in Large Language Models</td><td>61</td></tr>
  <tr><td>Hybrid</td><td>Benchmark</td><td>Jailbreak Attacks and Defenses against Multimodal Generative Models: A Survey</td><td>59</td></tr>
  <tr><td>Hybrid</td><td>Attack</td><td>A Mousetrap: Fooling Large Reasoning Models for Jailbreak with Chain of Iterative Chaos</td><td>58</td></tr>
  <tr><td>Text</td><td>Defense</td><td>Adversarial Tuning: Defending Against Jailbreak Attacks for LLMs</td><td>58</td></tr>
  <tr><td>Text</td><td>Attack</td><td>ASETF: A Novel Method for Jailbreak Attack on LLMs through Translate Suffix Embeddings</td><td>58</td></tr>
  <tr><td>Hybrid</td><td>Attack</td><td>Audio Is the Achilles’ Heel: Red Teaming Audio Large Multimodal Models</td><td>57</td></tr>
  <tr><td>Hybrid</td><td>Benchmark</td><td>ART: Automatic Red-teaming for Text-to-Image Models to Protect Benign Users</td><td>55</td></tr>
  <tr><td>Vision</td><td>Defense</td><td>BlueSuffix: Reinforced Blue Teaming for Vision-Language Models Against Jailbreak Attacks</td><td>54</td></tr>
  <tr><td>Text</td><td>Attack</td><td>Efficient LLM Jailbreak via Adaptive Dense-to-sparse Constrained Optimization</td><td>54</td></tr>
  <tr><td>Hybrid</td><td>Attack</td><td>Voice Jailbreak Attacks Against GPT-4o</td><td>53</td></tr>
  <tr><td>Text</td><td>Attack</td><td>WordGame: Efficient &amp; Effective LLM Jailbreak via Simultaneous Obfuscation in Query and Response</td><td>53</td></tr>
  <tr><td>Text</td><td>Attack</td><td>ChatBug: A Common Vulnerability of Aligned LLMs Induced by Chat Templates</td><td>52</td></tr>
  <tr><td>Text</td><td>Attack</td><td>Emoji Attack: Enhancing Jailbreak Attacks Against Judge LLM Detection</td><td>51</td></tr>
  <tr><td>Hybrid</td><td>Benchmark</td><td>Unveiling the Safety of GPT-4o: An Empirical Study using Jailbreak Attacks</td><td>51</td></tr>
  </tbody>
</table>
