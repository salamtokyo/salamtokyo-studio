#!/bin/bash
run() { a=$1; b=$2; need=$3; while [ ! -f "$need" ]; do sleep 10; done; python3 ep23b_comp.py $a $b >> /tmp/c23b.log 2>&1; }
while pgrep -f "ep23b_comp.py 0 247" > /dev/null; do sleep 10; done
run 247 649 /tmp/bg23b/s3_0652.jpg
run 649 1000 /tmp/bg23b/s3_1004.jpg
run 1000 1300 /tmp/bg23b/s3_1304.jpg
run 1300 1927 /tmp/bg23b/s3_1490.jpg
echo ALLDONE >> /tmp/c23b.log
