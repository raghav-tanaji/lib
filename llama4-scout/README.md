
### Performance Results of llama4 on vllm 0.8.4 (ml.p5.48xlarge)

```text
+---------------------------------------------------+-----------+-----------+-----------+-----------+-----------+
| Model Name                                        |   Min (s) |   Max (s) |   P50 (s) |   P95 (s) |   Avg (s) |
+===================================================+===========+===========+===========+===========+===========+
| meta-llama/Llama-4-Scout-17B-16E-Instruct         |     0.232 |    11.345 |     3.566 |    11.040 |     4.073 |
+---------------------------------------------------+-----------+-----------+-----------+-----------+-----------+
| meta-llama/Llama-4-Maverick-17B-128E-Instruct-FP8 |     0.517 |    11.973 |     4.664 |    11.967 |     6.065 |
+---------------------------------------------------+-----------+-----------+-----------+-----------+-----------+
```



#### Llama-4-Scout-17B-16E-Instruct - avg 105 tokens/sec

```
Prompt 1/50: Success | Latency: 486.54 ms | Input Tokens: 12 | Output Tokens: 50
Prompt 2/50: Success | Latency: 2411.36 ms | Input Tokens: 14 | Output Tokens: 255
Prompt 3/50: Success | Latency: 3461.55 ms | Input Tokens: 12 | Output Tokens: 365
Prompt 4/50: Success | Latency: 3713.30 ms | Input Tokens: 25 | Output Tokens: 394
Prompt 5/50: Success | Latency: 7016.43 ms | Input Tokens: 84 | Output Tokens: 741
Prompt 6/50: Success | Latency: 3293.93 ms | Input Tokens: 20 | Output Tokens: 349
Prompt 7/50: Success | Latency: 3395.17 ms | Input Tokens: 11 | Output Tokens: 359
Prompt 8/50: Success | Latency: 4004.30 ms | Input Tokens: 17 | Output Tokens: 424
Prompt 9/50: Success | Latency: 11344.96 ms | Input Tokens: 52 | Output Tokens: 1200
Prompt 10/50: Success | Latency: 7618.81 ms | Input Tokens: 77 | Output Tokens: 808
Prompt 11/50: Success | Latency: 2240.11 ms | Input Tokens: 13 | Output Tokens: 237
Prompt 12/50: Success | Latency: 2594.59 ms | Input Tokens: 14 | Output Tokens: 275
Prompt 13/50: Success | Latency: 1517.93 ms | Input Tokens: 44 | Output Tokens: 160
Prompt 14/50: Success | Latency: 3469.53 ms | Input Tokens: 21 | Output Tokens: 368
Prompt 15/50: Success | Latency: 4074.83 ms | Input Tokens: 104 | Output Tokens: 431
Prompt 16/50: Success | Latency: 3540.32 ms | Input Tokens: 34 | Output Tokens: 375
Prompt 17/50: Success | Latency: 3658.65 ms | Input Tokens: 15 | Output Tokens: 387
Prompt 18/50: Success | Latency: 718.72 ms | Input Tokens: 15 | Output Tokens: 76
Prompt 19/50: Success | Latency: 10268.09 ms | Input Tokens: 11 | Output Tokens: 1092
Prompt 20/50: Success | Latency: 1933.91 ms | Input Tokens: 11 | Output Tokens: 205
Prompt 21/50: Success | Latency: 1043.08 ms | Input Tokens: 17 | Output Tokens: 110
Prompt 22/50: Success | Latency: 2564.77 ms | Input Tokens: 19 | Output Tokens: 272
Prompt 23/50: Success | Latency: 11342.37 ms | Input Tokens: 42 | Output Tokens: 1200
Prompt 24/50: Success | Latency: 1332.72 ms | Input Tokens: 19 | Output Tokens: 141
Prompt 25/50: Success | Latency: 3747.44 ms | Input Tokens: 13 | Output Tokens: 397
Prompt 26/50: Success | Latency: 918.95 ms | Input Tokens: 17 | Output Tokens: 97
Prompt 27/50: Success | Latency: 776.31 ms | Input Tokens: 14 | Output Tokens: 82
Prompt 28/50: Success | Latency: 4257.84 ms | Input Tokens: 6 | Output Tokens: 452
Prompt 29/50: Success | Latency: 3917.82 ms | Input Tokens: 17 | Output Tokens: 414
Prompt 30/50: Success | Latency: 4200.62 ms | Input Tokens: 23 | Output Tokens: 446
Prompt 31/50: Success | Latency: 2762.18 ms | Input Tokens: 25 | Output Tokens: 292
Prompt 32/50: Success | Latency: 5460.37 ms | Input Tokens: 29 | Output Tokens: 579
Prompt 33/50: Success | Latency: 4445.14 ms | Input Tokens: 19 | Output Tokens: 470
Prompt 34/50: Success | Latency: 5259.17 ms | Input Tokens: 20 | Output Tokens: 559
Prompt 35/50: Success | Latency: 5319.32 ms | Input Tokens: 36 | Output Tokens: 563
Prompt 36/50: Success | Latency: 5964.05 ms | Input Tokens: 108 | Output Tokens: 632
Prompt 37/50: Success | Latency: 2137.23 ms | Input Tokens: 32 | Output Tokens: 226
Prompt 38/50: Success | Latency: 2630.68 ms | Input Tokens: 29 | Output Tokens: 279
Prompt 39/50: Success | Latency: 231.89 ms | Input Tokens: 13 | Output Tokens: 24
Prompt 40/50: Success | Latency: 1673.72 ms | Input Tokens: 23 | Output Tokens: 177
Prompt 41/50: Success | Latency: 11234.09 ms | Input Tokens: 28 | Output Tokens: 1189
Prompt 42/50: Success | Latency: 5781.43 ms | Input Tokens: 15 | Output Tokens: 614
Prompt 43/50: Success | Latency: 10803.39 ms | Input Tokens: 64 | Output Tokens: 1144
Prompt 44/50: Success | Latency: 2757.72 ms | Input Tokens: 26 | Output Tokens: 292
Prompt 45/50: Success | Latency: 5255.39 ms | Input Tokens: 29 | Output Tokens: 556
Prompt 46/50: Success | Latency: 4108.00 ms | Input Tokens: 13 | Output Tokens: 436
Prompt 47/50: Success | Latency: 3591.61 ms | Input Tokens: 18 | Output Tokens: 380
Prompt 48/50: Success | Latency: 4608.25 ms | Input Tokens: 13 | Output Tokens: 489
Prompt 49/50: Success | Latency: 2175.02 ms | Input Tokens: 14 | Output Tokens: 230
Prompt 50/50: Success | Latency: 2602.81 ms | Input Tokens: 23 | Output Tokens: 276
```

#### Llama-4-Maverick-17B-128E-Instruct-FP8 - avg 100 tokens/sec

```text
Prompt 1/50: Success | Latency: 8460.42 ms | Input Tokens: 50 | Output Tokens: 746
Prompt 2/50: Success | Latency: 8664.98 ms | Input Tokens: 23 | Output Tokens: 869
Prompt 3/50: Success | Latency: 11939.10 ms | Input Tokens: 9 | Output Tokens: 1200
Prompt 4/50: Success | Latency: 4133.83 ms | Input Tokens: 17 | Output Tokens: 414
Prompt 5/50: Success | Latency: 4265.50 ms | Input Tokens: 55 | Output Tokens: 428
Prompt 6/50: Success | Latency: 3215.14 ms | Input Tokens: 102 | Output Tokens: 322
Prompt 7/50: Success | Latency: 11949.94 ms | Input Tokens: 34 | Output Tokens: 1200
Prompt 8/50: Success | Latency: 2751.81 ms | Input Tokens: 20 | Output Tokens: 276
Prompt 9/50: Success | Latency: 1376.35 ms | Input Tokens: 9 | Output Tokens: 138
Prompt 10/50: Success | Latency: 6262.30 ms | Input Tokens: 9 | Output Tokens: 629
Prompt 11/50: Success | Latency: 2759.59 ms | Input Tokens: 17 | Output Tokens: 277
Prompt 12/50: Success | Latency: 3144.13 ms | Input Tokens: 7 | Output Tokens: 315
Prompt 13/50: Success | Latency: 3740.47 ms | Input Tokens: 12 | Output Tokens: 376
Prompt 14/50: Success | Latency: 1288.99 ms | Input Tokens: 13 | Output Tokens: 129
Prompt 15/50: Success | Latency: 2966.26 ms | Input Tokens: 60 | Output Tokens: 298
Prompt 16/50: Success | Latency: 8684.58 ms | Input Tokens: 48 | Output Tokens: 873
Prompt 17/50: Success | Latency: 3914.77 ms | Input Tokens: 15 | Output Tokens: 392
Prompt 18/50: Success | Latency: 4326.36 ms | Input Tokens: 12 | Output Tokens: 434
Prompt 19/50: Success | Latency: 11966.77 ms | Input Tokens: 19 | Output Tokens: 1200
Prompt 20/50: Success | Latency: 11925.39 ms | Input Tokens: 13 | Output Tokens: 1200
Prompt 21/50: Success | Latency: 2262.40 ms | Input Tokens: 34 | Output Tokens: 227
Prompt 22/50: Success | Latency: 2054.09 ms | Input Tokens: 24 | Output Tokens: 205
Prompt 23/50: Success | Latency: 517.45 ms | Input Tokens: 66 | Output Tokens: 51
Prompt 24/50: Success | Latency: 11968.91 ms | Input Tokens: 17 | Output Tokens: 1200
Prompt 25/50: Success | Latency: 2962.14 ms | Input Tokens: 14 | Output Tokens: 297
Prompt 26/50: Success | Latency: 5001.02 ms | Input Tokens: 37 | Output Tokens: 502
Prompt 27/50: Success | Latency: 1754.67 ms | Input Tokens: 10 | Output Tokens: 176
Prompt 28/50: Success | Latency: 6603.22 ms | Input Tokens: 33 | Output Tokens: 663
Prompt 29/50: Success | Latency: 3568.79 ms | Input Tokens: 14 | Output Tokens: 358
Prompt 30/50: Success | Latency: 11936.53 ms | Input Tokens: 18 | Output Tokens: 1200
Prompt 31/50: Success | Latency: 6127.56 ms | Input Tokens: 14 | Output Tokens: 615
Prompt 32/50: Success | Latency: 3827.92 ms | Input Tokens: 12 | Output Tokens: 385
Prompt 33/50: Success | Latency: 11967.18 ms | Input Tokens: 27 | Output Tokens: 1200
Prompt 34/50: Success | Latency: 8568.92 ms | Input Tokens: 17 | Output Tokens: 860
Prompt 35/50: Success | Latency: 2652.75 ms | Input Tokens: 13 | Output Tokens: 266
Prompt 36/50: Success | Latency: 11972.69 ms | Input Tokens: 19 | Output Tokens: 1200
Prompt 37/50: Success | Latency: 5513.32 ms | Input Tokens: 139 | Output Tokens: 551
Prompt 38/50: Success | Latency: 10459.88 ms | Input Tokens: 16 | Output Tokens: 1050
Prompt 39/50: Success | Latency: 9431.44 ms | Input Tokens: 16 | Output Tokens: 947
Prompt 40/50: Success | Latency: 11726.77 ms | Input Tokens: 8 | Output Tokens: 1176
Prompt 41/50: Success | Latency: 870.40 ms | Input Tokens: 35 | Output Tokens: 87
Prompt 42/50: Success | Latency: 4143.32 ms | Input Tokens: 19 | Output Tokens: 416
Prompt 43/50: Success | Latency: 5331.42 ms | Input Tokens: 6 | Output Tokens: 534
Prompt 44/50: Success | Latency: 2940.79 ms | Input Tokens: 11 | Output Tokens: 295
Prompt 45/50: Success | Latency: 5796.92 ms | Input Tokens: 12 | Output Tokens: 583
Prompt 46/50: Success | Latency: 2062.66 ms | Input Tokens: 19 | Output Tokens: 207
Prompt 47/50: Success | Latency: 7316.29 ms | Input Tokens: 29 | Output Tokens: 734
Prompt 48/50: Success | Latency: 2272.27 ms | Input Tokens: 16 | Output Tokens: 228
Prompt 49/50: Success | Latency: 11931.64 ms | Input Tokens: 12 | Output Tokens: 1200
Prompt 50/50: Success | Latency: 11964.45 ms | Input Tokens: 22 | Output Tokens: 1200
```