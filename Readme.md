## VisualAnon

This repository contains the source code for **VisualAnon**, an interactive privacy-awareness tool that demonstrates how sharing even a small number of demographic attributes can drastically reduce your anonymity.  
The live demo is available at [https://visualanon.org/](https://visualanon.org/).

This tool is the public prototype developed as part of the research paper:

> **Measuring Conditional Anonymity – A Global Study**  
> Pascal Berrang, Paul Gerhart, and Dominique Schröder  
> PoPETS 2024  
> [PDF](https://eprint.iacr.org/2024/998.pdf)

### What It Does
VisualAnon helps users explore their **anonymity set** — the number of people sharing similar demographic attributes (like zip code, gender, age, height, weight) — and demonstrates how each shared attribute narrows that set.

### Why It Matters
Even seemingly harmless pseudonymous data can be revealing: research has shown that in the U.S., many county-level users of health apps can be narrowed down to anonymity sets of fewer than five individuals.

VisualAnon empowers individuals, researchers, and policymakers to evaluate the privacy risks inherent in shared data.
### How to Use It

1. Navigate to [VisualAnon](https://visualanon.org/).
2. Select your country and provide demographic attributes.
3. VisualAnon displays the estimated size of your anonymity set and the impact of each attribute.

### Underlying Research & Ethics

VisualAnon is built on the concept of **conditional anonymity sets**—estimates of anonymity size derived using publicly available statistical data across 39 countries—covering over one billion individuals.   
All data is aggregated and anonymized; no personal data is ever processed. The project has ethics approval from the lead institution’s review board. 


### License

This project is licensed under the **MIT License** — see the accompanying [LICENSE](./LICENSE) file for details.