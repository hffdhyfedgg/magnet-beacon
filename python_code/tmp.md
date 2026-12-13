uv run scripts/eval_flight_proto.py \
  --model ml_proto/results/sigma1nT \
  --sigma 1e-9 \
  --out-dir runs/flight_sigma1nT \
 
  --r-min 0.06 \
  --r-max 4.0


  uv run scripts/eval_flight_proto.py \
    --model ml_proto/results/sigma1nT \
    --sigma 1e-9 \
    --out-dir runs/flight_custom_beacon \
    --radius 0.15 \
    --length 0.20 \
    --turns 300 \
    --current 1.0 \
    --trajectory radial \
    --r-min 0.25 \
    --r-max 4.0
