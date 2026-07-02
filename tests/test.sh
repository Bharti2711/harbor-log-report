#!/bin/bash

# Run pytest with CTRF output for Harbor ingestion
pytest --ctrf /logs/verifier/ctrf.json /tests/test_outputs.py -rA

# Write the reward status based on test exit code
if [ $? -eq 0 ]; then
  echo 1 > /logs/verifier/reward.txt
else
  echo 0 > /logs/verifier/reward.txt
fi