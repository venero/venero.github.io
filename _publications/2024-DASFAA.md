---
title: "Redesigning Data and Metadata Updates in PM File Systems with Persistent CPU Caches"
collection: publications
ccf: B
permalink: /publication/2024-DASFAA
# excerpt: <b>Shengan Zheng</b>,
date: 2024-7-2
author: Congyong Chen, <b>Shengan Zheng*</b>, Yuhang Zhang, Linpeng Huang*
venue: International Conference on Database Systems for Advanced Applications (DASFAA)
paperurl: https://link.springer.com/chapter/10.1007/978-981-97-5572-1_33
paperpdf: /files/publications/2024-DASFAA.pdf
papercam:
paperslides:
# citation: 'Your Name, You. (2009). &quot;Paper Title Number 1.&quot; <i>Journal 1</i>. 1(1).'
---
<b>Abstract</b>: 
The recent advent of persistent memory has revolutionized file system design by enabling efficient, fast, and durable data updates. However, to cope with mismatched access granularities and volatile CPU caches, existing file systems resort to costly data and metadata update approaches, leading to high write-back latency and excessive PM bandwidth consumption. Recent cache persistence techniques, such as Intel’s eADR, address this issue by  automatically flushing data from CPU caches to PM during power failures, making CPU caches effectively persistent. Persistent CPU caches provide both cacheline access granularity and data durability, acting as a new storage medium that can greatly reduce the latency and throughput overhead of data persistence. We present FusionFS, a file system that leverages persistent CPU caches to redesign data and metadata update approaches. FusionFS employs an adaptive data update approach that chooses the most effective mechanism based on file access patterns, minimizing PM bandwidth consumption and update latency. FusionFS also adopts an aggregated metadata update approach that consolidates small entries in persistent log buffers before appending them to PM logs, minimizing small random writes to PM. Experimental results show that FusionFS outperforms existing PM file systems in terms of latency and throughput in various scenarios.