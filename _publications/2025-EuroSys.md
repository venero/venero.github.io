---
title: "Chrono: Meticulous Hotness Measurement and Flexible Page Migration for Memory Tiering"
collection: publications
ccf: A
permalink: /publication/2025-EuroSys
# excerpt: <b>Shengan Zheng</b>,
date: 2025-04-01
author:  Zhenlin Qi, <b>Shengan Zheng*</b>, Ying Huang, Yifeng Hui, Bowen Zhang, Linpeng Huang*, Hong Mei
venue: European Conference on Computer Systems (EuroSys)
paperurl: https://dl.acm.org/doi/pdf/10.1145/3689031.3717462
paperpdf: /files/publications/2025-EuroSys.pdf
papercam:
paperslides:
papercode: https://github.com/SJTU-DDST/chrono-project
# citation: 'Your Name, You. (2009). &quot;Paper Title Number 1.&quot; <i>Journal 1</i>. 1(1).'
---
<b>Abstract</b>: 
As the memory demand continues to surge, the limitations of DRAM scalability have spurred the development of various new memory technologies in today’s data centers. In order to harness the benefits of the heterogeneous memory architecture, tiering has become a widely adopted memory management paradigm. The effectiveness of a tiered memory management system primarily relies on its ability to accurately identify frequently accessed (“hot”) pages and infrequently accessed (“cold”) pages, and efficiently relocate them between tiers. However, existing systems rely on coarse-grained frequency measurement schemes that do not align with the performance characteristics of modern memory devices and memory-intensive applications. Addition ally, these systems often incorporate rigid rules or manually configured parameters for page classification, resulting in inflexible migration strategies.