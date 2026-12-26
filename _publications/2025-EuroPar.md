---
title: "CSGC: Collaborative File System Garbage Collection with Computational Storage"
collection: publications
ccf: B
permalink: /publication/2025-Euro-Par
# excerpt: <b>Shengan Zheng</b>,
date: 2025-08-25
author: Jin Pu, <b>Shengan Zheng*</b>, Penghao Sun, Guifeng Wang, Xin Xie, Linpeng Huang*
venue: European Conference on Parallel Processing (Euro-Par)
paperurl: https://link.springer.com/chapter/10.1007/978-3-031-99857-7_11
paperpdf: /files/publications/2025-Euro-Par.pdf
papercam:
paperslides:
# citation: 'Your Name, You. (2009). &quot;Paper Title Number 1.&quot; <i>Journal 1</i>. 1(1).'
---
<b>Abstract</b>: 
Garbage collection (GC) in log-structured file systems (LFS) is known to cause performance degradation, particularly in write-intensive scenarios. Existing approaches, such as in-storage migration and hotnessbased grouping, aim to enhance GC efficiency. However, these approaches lack effective host-device collaboration, leading to either excessive communication overhead from inefficient task offloading or severe write amplification due to the log-on-log issue. We present CSGC, a host-device collaborative GC approach that utilizes computational storage device (CSD) to optimize GC efficiency. CSGC uses a pipelined CSD-offloaded migration framework with metadata piggybacking to reduce host-device communication overhead, along with a separate flash translation layer (sFTL) to preserve data hotness and mitigate write amplification. Our evaluations using F2FS and Daisy+ OpenSSD show that CSGC significantly improves GC performance, contributing to up to 3.6× and 1.9× speedup in I/O throughput over vanilla F2FS and IPLFS respectively.
