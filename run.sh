#!/bin/sh
set -e
cd "$(dirname "$0")"
nice -n 10 python3 verify.py 15 certificates/q15_152288.edges
nice -n 10 python3 verify.py --spin 15 certificates/q15_152288.spin
nice -n 10 python3 verify2.py certificates/q15_152288.edges certificates/q15_152288.spin
nice -n 10 python3 code/augment.py certificates/q15_152288.edges /tmp/aug_q15.edges
