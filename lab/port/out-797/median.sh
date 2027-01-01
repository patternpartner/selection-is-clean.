#!/bin/bash
# a leg's page memory after its first four minutes: median and highest (MEMORY.md's line: a median over 3,100 in two legs running).   bash median.sh LEG [CORES=0,1] [DIR]
awk -v c="${2:-0,1}" '$2==c&&$1>240&&NF==4{print $3}' ${3:-lab/port/out-797}/mem$1.txt | sort -n | awk '{a[NR]=$1}END{print "median",a[int(NR/2)+1],"highest",a[NR]}'
