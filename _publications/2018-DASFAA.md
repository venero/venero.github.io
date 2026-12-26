---
title: "An Adaptive Eviction Framework for Anti-caching Based In-Memory Databases"
collection: publications
ccf: B
permalink: /publication/2018-DASFAA
# excerpt: <b>Shengan Zheng</b>,
date: 2018-05-21
author: Kaixin Huang, <b>Shengan Zheng</b>, Yanyan Shen, Yanmin Zhu, Linpeng Huang
venue: International Conference on Database Systems for Advanced Applications (DASFAA)
paperurl: https://link.springer.com/chapter/10.1007/978-3-319-91458-9_15
paperpdf: /files/publications/2018-DASFAA.pdf
papercam:
paperslides:
# citation: 'Your Name, You. (2009). &quot;Paper Title Number 1.&quot; <i>Journal 1</i>. 1(1).'
---
<b>Abstract</b>: 
Current in-memory DBMSs suffer from the performance bottleneck
when data cannot fit in memory. To solve such a problem, anticaching
system is proposed and with proper configuration, it can achieve
better performance than state-of-the-art counterpart. However, in current
anti-caching eviction procedure, all the eviction parameters are fixed
while real workloads keep changing from time to time. Therefore, the
performance of anti-caching system can hardly stay in the best state.
We propose an adaptive eviction framework for anti-caching system
and implement four tuning techniques to automatically tune the eviction
parameters. In particular, we design a novel tuning technique called
window-size adaption specialized for anti-caching system and embed it
into the adaptive eviction framework. The experimental results show that
with adaptive eviction, anti-caching based database system can outperform
the traditional prototype by 1.2x–1.8x and 1.7x–4.5x under TPC-C
benchmark and YCSB benchmark, respectively.