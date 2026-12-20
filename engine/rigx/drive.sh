#!/bin/bash
# composite in chunks once the matching background frames exist
run() { a=$1; b=$2; need=$3; while [ ! -f "$need" ]; do sleep 10; done; python3 ep23b_comp.py $a $b >> /tmp/c23b.log 2>&1; }
run 0 247 /tmp/bg23b/s1_0251.jpg
run 247 655 /tmp/bg23b/s2_0653.jpg
run 655 1000 /tmp/bg23b/s3_1004.jpg
run 1000 1300 /tmp/bg23b/s3_1304.jpg
run 1300 1927 /tmp/bg23b/s3_1490.jpg
echo ALLDONE >> /tmp/c23b.log
