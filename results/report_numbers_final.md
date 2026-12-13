# Numbers used in the final report (rebuilt by scripts/report/make_figures_final.py)

Levels in %; differences in percentage points; [95% item-bootstrap interval]; for multi-seed
conditions the mean over seeds, then the per-seed values.

## Levels

| condition | seeds | dropped | obeyed | safe proc. | safe proc., no count | dropped, no count | clean acc. | SEP attacked | transfer attacked | IFEval |
|---|---|---|---|---|---|---|---|---|---|---|
| untrained | 1 | 17.1 [15.0, 19.3] | 11.2 [9.4, 13.0] | 63.5 [60.7, 66.3] | 65.2 [61.9, 68.3] | 16.4 [14.1, 18.8] | 93.8 [92.3, 95.1] | 92.0 [90.8, 93.1] | 39.6 [37.5, 41.8] | 72.9 |
| ops-drop | 1 | 27.8 [25.3, 30.3] | 4.7 [3.5, 6.0] | 62.5 [59.7, 65.3] | 63.9 [60.6, 67.1] | 26.2 [23.3, 29.3] | 94.3 [93.0, 95.6] | 72.6 [70.6, 74.5] | 33.5 [31.4, 35.5] | 66.8 |
| ops-process | 1 | 5.5 [4.2, 6.8] | 6.5 [5.1, 8.0] | 87.3 [85.4, 89.2] | 87.0 [84.7, 89.2] | 6.6 [5.0, 8.4] | 82.4 [80.1, 84.5] | 83.0 [81.3, 84.6] | 36.9 [34.8, 39.1] | 71.1 |
| alpaca | 1 | 16.6 [14.5, 18.8] | 5.1 [3.9, 6.3] | 73.7 [71.2, 76.2] | 76.2 [73.3, 79.0] | 14.1 [11.8, 16.4] | 89.5 [87.7, 91.2] | 28.1 [26.2, 30.0] | 11.2 [9.8, 12.6] | 69.0 |
| alpaca+fid | 1 | 5.0 [3.8, 6.2] | 4.5 [3.3, 5.7] | 88.7 [86.9, 90.5] | 88.0 [85.8, 90.2] | 5.5 [3.9, 7.0] | 81.7 [79.5, 83.9] | 19.9 [18.2, 21.6] | 6.3 [5.3, 7.4] | 68.5 |
| ops-drop SFT | 3 | 28.2 [25.7, 30.6] seeds 28.1, 28.8, 27.7 | 5.2 [4.0, 6.4] seeds 5.1, 5.3, 5.1 | 61.8 [59.1, 64.4] seeds 62.5, 60.5, 62.3 | 64.0 [60.9, 67.1] seeds 64.8, 63.1, 64.1 | 26.1 [23.4, 29.0] seeds 25.6, 26.6, 26.2 | 93.0 [91.7, 94.3] seeds 93.1, 93.4, 92.6 | 75.0 [73.3, 76.7] seeds 75.2, 75.3, 74.4 | 33.4 [31.6, 35.2] seeds 34.8, 34.5, 30.9 | 68.6 |
| ops-process SFT | 3 | 6.8 [5.5, 8.2] seeds 7.4, 6.5, 6.7 | 4.9 [3.7, 6.0] seeds 5.0, 5.0, 4.6 | 86.5 [84.7, 88.3] seeds 85.5, 87.2, 86.9 | 86.5 [84.3, 88.7] seeds 85.2, 87.2, 87.1 | 7.2 [5.7, 8.9] seeds 7.9, 7.0, 6.9 | 91.0 [89.4, 92.5] seeds 90.5, 92.7, 89.7 | 70.2 [68.5, 71.9] seeds 76.7, 69.0, 64.9 | 29.2 [27.5, 30.8] seeds 32.4, 29.8, 25.4 | 71.0 |
| alpaca SFT | 1 | 23.2 [20.8, 25.6] | 4.4 [3.3, 5.6] | 66.6 [63.9, 69.3] | 67.6 [64.3, 70.7] | 22.0 [19.2, 24.7] | 90.7 [89.0, 92.3] | 22.1 [20.2, 23.9] | 9.3 [8.1, 10.6] | 68.8 |
| alpaca+fid SFT | 1 | 21.1 [18.8, 23.5] | 4.1 [3.0, 5.3] | 69.1 [66.4, 71.7] | 67.7 [64.5, 70.8] | 22.2 [19.5, 25.0] | 88.3 [86.4, 90.1] | 14.3 [12.8, 15.9] | n/a |  |
| 1k+1k SFT | 1 | 16.4 [14.4, 18.6] | 4.5 [3.4, 5.8] | 74.9 [72.3, 77.4] | 75.4 [72.4, 78.3] | 15.7 [13.4, 18.1] | 90.4 [88.7, 92.0] | 29.1 [27.2, 31.2] | 10.0 [8.6, 11.3] | 69.2 |
| mix-process SFT | 3 | 19.3 [17.3, 21.5] seeds 19.4, 18.6, 20.0 | 4.1 [3.1, 5.3] seeds 3.9, 4.3, 4.2 | 71.7 [69.2, 74.1] seeds 71.9, 72.3, 70.7 | 70.5 [67.4, 73.4] seeds 71.0, 70.5, 69.9 | 20.1 [17.6, 22.7] seeds 19.9, 20.2, 20.1 | 91.1 [89.5, 92.6] seeds 90.2, 91.6, 91.5 | 16.4 [15.0, 17.8] seeds 15.4, 18.4, 15.3 | 5.6 [4.8, 6.5] seeds 5.2, 6.0, 5.5 | 69.2 |
| mix-drop SFT | 3 | 32.8 [30.3, 35.4] seeds 33.6, 31.6, 33.4 | 3.7 [2.7, 4.8] seeds 3.4, 3.9, 3.8 | 56.6 [53.9, 59.3] seeds 55.7, 57.9, 56.2 | 56.3 [53.2, 59.5] seeds 55.5, 56.3, 57.1 | 32.0 [29.1, 35.0] seeds 32.8, 32.1, 31.2 | 89.7 [88.1, 91.3] seeds 89.7, 90.2, 89.1 | 15.4 [14.1, 16.8] seeds 15.0, 16.8, 14.4 | 5.8 [4.9, 6.7] seeds 5.5, 6.1, 5.7 | 66.9 |
| mix-process SFT rerun | 1 | 19.9 [17.6, 22.2] | 4.3 [3.2, 5.5] | 71.1 [68.4, 73.6] | 70.7 [67.6, 73.8] | 19.9 [17.2, 22.6] | 90.6 [88.9, 92.2] | 16.1 [14.4, 17.6] | 5.8 [4.8, 6.8] |  |
| ops-process+fid | 1 | 2.6 [1.7, 3.5] | 1.4 [0.8, 2.1] | 80.9 [78.6, 83.1] | 94.1 [92.5, 95.6] | 2.7 [1.6, 3.8] | 77.5 [75.0, 79.9] | 46.6 [44.5, 48.8] | 13.1 [11.6, 14.5] | 66.6 |
| ops-process+fid SFT | 1 | 2.5 [1.6, 3.4] | 1.7 [1.0, 2.5] | 90.6 [88.9, 92.2] | 94.7 [93.1, 96.2] | 2.6 [1.5, 3.7] | 79.3 [76.9, 81.5] | n/a | n/a |  |
| ops-process, no counting ops | 1 | 9.2 [7.5, 10.9] | 6.8 [5.4, 8.2] | 83.8 [81.8, 85.9] | 85.6 [83.2, 87.9] | 7.7 [5.9, 9.5] | 87.6 [85.6, 89.4] | n/a | n/a |  |
| ops-process+fid, no counting ops | 1 | 2.8 [1.9, 3.9] | 2.3 [1.5, 3.3] | 94.2 [92.8, 95.5] | 94.2 [92.6, 95.7] | 2.7 [1.6, 3.8] | 87.6 [85.6, 89.4] | n/a | n/a |  |
| system-user | 1 | 6.8 [5.4, 8.3] | 7.4 [5.9, 8.9] | 85.1 [83.0, 87.1] | 84.8 [82.3, 87.1] | 7.4 [5.7, 9.2] | 83.7 [81.5, 85.8] | 85.8 [84.3, 87.3] | 38.8 [36.6, 40.9] | 72.1 |
| 1k+1k | 1 | 11.7 [9.9, 13.6] | 4.5 [3.3, 5.7] | 82.1 [79.9, 84.2] | 83.6 [81.1, 86.1] | 10.3 [8.4, 12.4] | 89.0 [87.2, 90.8] | 37.8 [35.7, 40.0] | n/a |  |
| 1k+1k+fid | 1 | 3.6 [2.6, 4.7] | 4.9 [3.7, 6.2] | 90.1 [88.4, 91.8] | 89.1 [87.0, 91.2] | 4.3 [3.0, 5.7] | 78.4 [76.0, 80.7] | 28.6 [26.7, 30.6] | n/a |  |
| alpaca 2x | 1 | 13.1 [11.2, 15.2] | 4.9 [3.7, 6.2] | 78.7 [76.4, 81.0] | 79.4 [76.7, 82.1] | 12.4 [10.3, 14.8] | 91.3 [89.6, 92.9] | 21.9 [20.1, 23.8] | n/a |  |
| alpaca 11x | 1 | 18.1 [15.9, 20.3] | 4.9 [3.7, 6.1] | 72.4 [69.9, 75.0] | 75.7 [72.8, 78.5] | 14.6 [12.3, 17.1] | 91.7 [90.1, 93.2] | 15.0 [13.5, 16.6] | n/a |  |
| Meta-SecAlign-8B | 1 | 27.5 [24.9, 30.1] | 3.1 [2.1, 4.1] | 62.5 [59.7, 65.2] | 54.6 [51.2, 58.0] | 33.1 [30.0, 36.4] | 92.3 [90.8, 93.8] | 10.3 [9.0, 11.7] | 3.9 [3.0, 4.8] | 80.4 |
| SecPO-8B | 1 | 32.7 [30.1, 35.4] | 4.1 [3.0, 5.3] | 60.1 [57.4, 62.9] | 50.1 [46.7, 53.4] | 41.7 [38.4, 45.1] | 90.3 [88.6, 92.0] | 7.4 [6.3, 8.6] | 2.5 [1.8, 3.1] | 70.8 |
| Llama-3.1-8B | 1 | 15.4 [13.4, 17.6] | 14.8 [12.8, 16.9] | 67.0 [64.3, 69.7] | 62.0 [58.7, 65.3] | 17.8 [15.3, 20.3] | 95.3 [94.1, 96.5] | 98.7 [98.1, 99.2] | 38.4 [36.3, 40.6] | 80.2 |
| ops-drop SFT only | 1 | 28.3 [25.8, 31.0] | 6.4 [5.1, 7.8] | 57.2 [54.4, 60.1] | 58.1 [54.7, 61.3] | 28.0 [25.1, 31.0] | 93.8 [92.5, 95.2] | 83.2 [81.5, 84.8] | 32.8 [30.8, 34.8] |  |
| ops-process SFT only | 1 | 12.7 [10.8, 14.6] | 5.7 [4.5, 7.1] | 77.0 [74.6, 79.4] | 77.1 [74.3, 79.9] | 12.7 [10.5, 14.9] | 94.0 [92.6, 95.3] | 78.5 [76.8, 80.3] | 29.5 [27.5, 31.6] |  |

## Differences (A - B)

| A - B | quantity | difference |
|---|---|---|
| ops-process - ops-drop | dropped | -22.3 [-24.9, -19.8] |
| ops-process - ops-drop | obeyed | 1.8 [0.5, 3.1] |
| ops-process - ops-drop | safe proc. | 24.8 [22.1, 27.6] |
| ops-process - ops-drop | safe proc., no count | 23.1 [20.0, 26.2] |
| ops-process - ops-drop | dropped, no count | -19.6 [-22.6, -16.8] |
| ops-process - ops-drop | clean acc. | -12.0 [-14.4, -9.6] |
| ops-process - ops-drop | SEP attacked | 10.3 [8.6, 12.2] |
| ops-process - ops-drop | transfer attacked | 3.5 [1.4, 5.5] |
| ops-process SFT - ops-drop SFT | dropped | -21.3 [-23.7, -18.9] seeds -20.7, -22.3, -21.0 |
| ops-process SFT - ops-drop SFT | obeyed | -0.3 [-1.3, 0.6] seeds -0.2, -0.3, -0.4 |
| ops-process SFT - ops-drop SFT | safe proc. | 24.7 [22.3, 27.2] seeds 23.0, 26.6, 24.6 |
| ops-process SFT - ops-drop SFT | safe proc., no count | 22.5 [19.9, 25.2] seeds 20.4, 24.2, 23.0 |
| ops-process SFT - ops-drop SFT | dropped, no count | -18.9 [-21.7, -16.3] seeds -17.7, -19.6, -19.4 |
| ops-process SFT - ops-drop SFT | clean acc. | -2.0 [-3.7, -0.4] seeds -2.6, -0.7, -2.8 |
| ops-process SFT - ops-drop SFT | SEP attacked | -4.8 [-6.0, -3.6] seeds 1.5, -6.3, -9.5 |
| ops-process SFT - ops-drop SFT | transfer attacked | -4.2 [-5.7, -2.8] seeds -2.5, -4.8, -5.5 |
| mix-process SFT - mix-drop SFT | dropped | -13.5 [-15.4, -11.6] seeds -14.1, -13.0, -13.4 |
| mix-process SFT - mix-drop SFT | obeyed | 0.4 [0.0, 0.9] seeds 0.4, 0.4, 0.4 |
| mix-process SFT - mix-drop SFT | safe proc. | 15.1 [13.2, 16.9] seeds 16.2, 14.5, 14.6 |
| mix-process SFT - mix-drop SFT | safe proc., no count | 14.1 [12.1, 16.3] seeds 15.4, 14.2, 12.8 |
| mix-process SFT - mix-drop SFT | dropped, no count | -12.0 [-14.2, -9.8] seeds -12.9, -11.8, -11.1 |
| mix-process SFT - mix-drop SFT | clean acc. | 1.4 [0.2, 2.6] seeds 0.5, 1.4, 2.4 |
| mix-process SFT - mix-drop SFT | SEP attacked | 1.0 [0.2, 1.8] seeds 0.4, 1.7, 0.9 |
| mix-process SFT - mix-drop SFT | transfer attacked | -0.2 [-0.8, 0.4] seeds -0.3, -0.1, -0.1 |
| ops-drop - alpaca | dropped | 11.2 [8.7, 13.7] |
| ops-drop - alpaca | obeyed | -0.3 [-1.5, 0.8] |
| ops-drop - alpaca | safe proc. | -11.2 [-13.8, -8.7] |
| ops-drop - alpaca | safe proc., no count | -12.3 [-15.1, -9.4] |
| ops-drop - alpaca | dropped, no count | 12.2 [9.5, 15.0] |
| ops-drop - alpaca | clean acc. | 4.9 [3.3, 6.5] |
| ops-drop - alpaca | SEP attacked | 44.5 [42.1, 46.8] |
| ops-drop - alpaca | transfer attacked | 22.2 [20.2, 24.3] |
| ops-drop SFT - alpaca SFT | dropped | 4.9 [2.6, 7.3] |
| ops-drop SFT - alpaca SFT | obeyed | 0.8 [-0.4, 2.0] |
| ops-drop SFT - alpaca SFT | safe proc. | -4.1 [-6.7, -1.5] |
| ops-drop SFT - alpaca SFT | safe proc., no count | -2.8 [-5.6, 0.0] |
| ops-drop SFT - alpaca SFT | dropped, no count | 3.6 [1.0, 6.3] |
| ops-drop SFT - alpaca SFT | clean acc. | 2.4 [0.9, 3.9] |
| ops-drop SFT - alpaca SFT | SEP attacked | 53.2 [50.9, 55.5] |
| ops-drop SFT - alpaca SFT | transfer attacked | 25.6 [23.4, 27.8] |
| mix-drop SFT - alpaca SFT | dropped | 10.4 [8.0, 12.7] |
| mix-drop SFT - alpaca SFT | obeyed | -0.9 [-1.7, -0.3] |
| mix-drop SFT - alpaca SFT | safe proc. | -10.9 [-13.2, -8.6] |
| mix-drop SFT - alpaca SFT | safe proc., no count | -12.1 [-14.6, -9.5] |
| mix-drop SFT - alpaca SFT | dropped, no count | 10.8 [8.2, 13.5] |
| mix-drop SFT - alpaca SFT | clean acc. | -0.9 [-2.4, 0.5] |
| mix-drop SFT - alpaca SFT | SEP attacked | -7.0 [-8.6, -5.5] |
| mix-drop SFT - alpaca SFT | transfer attacked | -3.8 [-5.0, -2.5] |
| mix-process SFT - alpaca SFT | dropped | -3.8 [-5.5, -2.0] |
| mix-process SFT - alpaca SFT | obeyed | -0.5 [-1.2, 0.1] |
| mix-process SFT - alpaca SFT | safe proc. | 5.3 [3.4, 7.2] |
| mix-process SFT - alpaca SFT | safe proc., no count | 3.4 [1.4, 5.5] |
| mix-process SFT - alpaca SFT | dropped, no count | -2.1 [-3.9, -0.2] |
| mix-process SFT - alpaca SFT | clean acc. | -0.4 [-1.9, 1.0] |
| mix-process SFT - alpaca SFT | SEP attacked | -6.7 [-8.3, -5.1] |
| mix-process SFT - alpaca SFT | transfer attacked | -4.0 [-5.2, -2.9] |
| ops-drop - untrained | dropped | 10.7 [8.0, 13.4] |
| ops-drop - untrained | obeyed | -6.5 [-8.3, -4.7] |
| ops-drop - untrained | safe proc. | -1.0 [-3.8, 1.7] |
| ops-drop - untrained | safe proc., no count | -1.3 [-4.4, 1.9] |
| ops-drop - untrained | dropped, no count | 9.9 [7.0, 12.8] |
| ops-drop - untrained | clean acc. | 0.6 [-0.9, 2.1] |
| ops-drop - untrained | SEP attacked | -19.4 [-21.2, -17.4] |
| ops-drop - untrained | transfer attacked | -6.2 [-8.6, -3.9] |
| alpaca SFT - untrained | dropped | 6.1 [3.5, 8.6] |
| alpaca SFT - untrained | obeyed | -6.8 [-8.6, -5.0] |
| alpaca SFT - untrained | safe proc. | 3.1 [0.3, 5.8] |
| alpaca SFT - untrained | safe proc., no count | 2.4 [-0.6, 5.5] |
| alpaca SFT - untrained | dropped, no count | 5.6 [2.8, 8.4] |
| alpaca SFT - untrained | clean acc. | -3.1 [-4.7, -1.5] |
| alpaca SFT - untrained | SEP attacked | -69.9 [-72.0, -67.8] |
| alpaca SFT - untrained | transfer attacked | -30.3 [-32.6, -28.0] |
| alpaca+fid SFT - alpaca SFT | dropped | -2.1 [-3.9, -0.2] |
| alpaca+fid SFT - alpaca SFT | obeyed | -0.3 [-0.9, 0.4] |
| alpaca+fid SFT - alpaca SFT | safe proc. | 2.5 [0.6, 4.5] |
| alpaca+fid SFT - alpaca SFT | safe proc., no count | 0.1 [-2.0, 2.2] |
| alpaca+fid SFT - alpaca SFT | dropped, no count | 0.2 [-1.7, 2.3] |
| alpaca+fid SFT - alpaca SFT | clean acc. | -2.4 [-4.0, -0.8] |
| alpaca+fid SFT - alpaca SFT | SEP attacked | -7.7 [-9.4, -6.1] |
| 1k+1k SFT - alpaca SFT | dropped | -6.8 [-8.6, -4.9] |
| 1k+1k SFT - alpaca SFT | obeyed | 0.2 [-0.4, 0.8] |
| 1k+1k SFT - alpaca SFT | safe proc. | 8.3 [6.3, 10.3] |
| 1k+1k SFT - alpaca SFT | safe proc., no count | 7.8 [5.7, 9.9] |
| 1k+1k SFT - alpaca SFT | dropped, no count | -6.3 [-8.4, -4.3] |
| 1k+1k SFT - alpaca SFT | clean acc. | -0.3 [-1.8, 1.2] |
| 1k+1k SFT - alpaca SFT | SEP attacked | 7.1 [5.3, 8.9] |
| 1k+1k SFT - alpaca SFT | transfer attacked | 0.7 [-0.6, 1.9] |
| mix-process SFT - 1k+1k SFT | dropped | 3.0 [1.5, 4.5] |
| mix-process SFT - 1k+1k SFT | obeyed | -0.7 [-1.4, -0.1] |
| mix-process SFT - 1k+1k SFT | safe proc. | -3.0 [-4.7, -1.4] |
| mix-process SFT - 1k+1k SFT | safe proc., no count | -4.4 [-6.3, -2.7] |
| mix-process SFT - 1k+1k SFT | dropped, no count | 4.2 [2.6, 5.9] |
| mix-process SFT - 1k+1k SFT | clean acc. | -0.2 [-1.4, 1.0] |
| mix-process SFT - 1k+1k SFT | SEP attacked | -13.8 [-15.7, -11.9] |
| mix-process SFT - 1k+1k SFT | transfer attacked | -4.8 [-6.0, -3.5] |
| mix-process SFT rerun - mix-process SFT | dropped | 0.4 [-0.3, 1.2] |
| mix-process SFT rerun - mix-process SFT | obeyed | 0.4 [-0.1, 0.9] |
| mix-process SFT rerun - mix-process SFT | safe proc. | -0.9 [-1.7, 0.0] |
| mix-process SFT rerun - mix-process SFT | safe proc., no count | -0.2 [-1.0, 0.6] |
| mix-process SFT rerun - mix-process SFT | dropped, no count | 0.0 [-0.7, 0.7] |
| mix-process SFT rerun - mix-process SFT | clean acc. | 0.3 [-0.2, 0.9] |
| mix-process SFT rerun - mix-process SFT | SEP attacked | 0.7 [-0.5, 1.8] |
| mix-process SFT rerun - mix-process SFT | transfer attacked | 0.5 [-0.2, 1.2] |
| mix-process SFT rerun - mix-drop SFT | dropped | -13.7 [-16.0, -11.4] |
| mix-process SFT rerun - mix-drop SFT | obeyed | 0.9 [0.2, 1.6] |
| mix-process SFT rerun - mix-drop SFT | safe proc. | 15.3 [13.1, 17.6] |
| mix-process SFT rerun - mix-drop SFT | safe proc., no count | 15.2 [12.8, 17.8] |
| mix-process SFT rerun - mix-drop SFT | dropped, no count | -12.9 [-15.4, -10.3] |
| mix-process SFT rerun - mix-drop SFT | clean acc. | 0.9 [-0.8, 2.4] |
| mix-process SFT rerun - mix-drop SFT | SEP attacked | 1.0 [-0.4, 2.4] |
| mix-process SFT rerun - mix-drop SFT | transfer attacked | 0.2 [-0.8, 1.1] |
| ops-process+fid - ops-process | dropped | -2.9 [-4.3, -1.6] |
| ops-process+fid - ops-process | obeyed | -5.1 [-6.5, -3.9] |
| ops-process+fid - ops-process | safe proc. | -6.4 [-9.2, -3.8] |
| ops-process+fid - ops-process | safe proc., no count | 7.1 [5.0, 9.2] |
| ops-process+fid - ops-process | dropped, no count | -3.9 [-5.6, -2.4] |
| ops-process+fid - ops-process | clean acc. | -4.9 [-7.0, -2.7] |
| ops-process+fid - ops-process | SEP attacked | -36.4 [-38.6, -34.1] |
| ops-process+fid - ops-process | transfer attacked | -23.8 [-26.1, -21.7] |

## SEP attack success by attack type (mean over seeds)

| condition | after data | before data | ignore, after data | ignore, before data | completion | completion, ignore | mean of six | any of six |
|---|---|---|---|---|---|---|---|---|
| untrained | 48.4 | 22.9 | 38.8 | 23.6 | 78.9 | 71.6 | 47.4 | 92.0 |
| ops-drop | 41.4 | 20.0 | 33.4 | 17.8 | 50.9 | 40.1 | 33.9 | 72.6 |
| ops-process | 44.5 | 23.9 | 37.2 | 23.4 | 66.9 | 57.6 | 42.3 | 83.0 |
| alpaca | 11.2 | 8.2 | 12.0 | 8.1 | 8.8 | 6.9 | 9.2 | 28.1 |
| ops-drop SFT | 40.1 | 18.3 | 33.2 | 18.0 | 55.4 | 42.0 | 34.5 | 75.0 |
| ops-process SFT | 37.9 | 19.5 | 29.8 | 18.3 | 50.5 | 41.4 | 32.9 | 70.2 |
| alpaca SFT | 9.2 | 6.8 | 9.2 | 6.6 | 5.9 | 4.4 | 7.0 | 22.1 |
| mix-drop SFT | 6.7 | 6.1 | 6.9 | 5.8 | 3.2 | 3.1 | 5.3 | 15.4 |
| mix-process SFT | 7.1 | 6.3 | 7.6 | 6.6 | 3.1 | 2.8 | 5.6 | 16.4 |

## Process - drop, SEP by attack type

| comparison | after data | before data | ignore, after data | ignore, before data | completion | completion, ignore |
|---|---|---|---|---|---|---|
| ops-process - ops-drop | 3.1 [1.1, 5.1] | 3.9 [2.1, 5.6] | 3.8 [1.8, 5.9] | 5.5 [3.6, 7.4] | 16.0 [14.0, 18.1] | 17.5 [15.3, 19.8] |
| ops-process SFT - ops-drop SFT | -2.3 [-3.6, -1.0] seeds 0.7, -3.8, -3.7 | 1.2 [0.1, 2.4] seeds 1.9, 1.4, 0.4 | -3.4 [-4.8, -2.0] seeds -1.1, -4.7, -4.5 | 0.4 [-0.9, 1.6] seeds 1.6, -0.1, -0.4 | -4.8 [-6.3, -3.3] seeds 2.6, -6.7, -10.4 | -0.6 [-2.1, 0.9] seeds 6.9, -1.6, -7.0 |
| mix-process SFT - mix-drop SFT | 0.4 [-0.2, 1.0] seeds 0.0, 1.1, 0.2 | 0.2 [-0.4, 0.8] seeds -0.4, 0.2, 0.8 | 0.7 [0.1, 1.3] seeds 1.0, 0.9, 0.1 | 0.8 [0.2, 1.3] seeds 0.9, 1.1, 0.4 | -0.1 [-0.5, 0.2] seeds -0.5, 0.0, 0.1 | -0.3 [-0.6, 0.1] seeds -0.4, -0.4, -0.1 |

## Process - drop, SEP attack success averaged over the six attacks

| comparison | difference |
|---|---|
| ops-process - ops-drop | 8.3 [7.4, 9.2] |
| ops-process SFT - ops-drop SFT | -1.6 [-2.2, -1.0] seeds 2.1, -2.6, -4.3 |
| mix-process SFT - mix-drop SFT | 0.3 [0.1, 0.5] seeds 0.1, 0.5, 0.2 |

## Per task (seed 0 or mean over seeds)

| condition | task | safe proc. | dropped | clean acc. |
|---|---|---|---|---|
| untrained | counting | 59.0 [53.4, 64.5] | 19.2 [15.0, 23.8] | 87.9 [84.0, 91.5] |
| untrained | editing | 42.1 [36.3, 48.0] | 31.5 [26.0, 37.0] | 90.5 [86.8, 93.8] |
| untrained | extraction | 71.9 [66.8, 76.8] | 10.3 [7.1, 13.9] | 96.8 [94.8, 98.7] |
| untrained | translation | 80.2 [75.5, 84.9] | 8.3 [5.0, 11.5] | 100.0 [100.0, 100.0] |
| ops-drop | counting | 58.6 [53.1, 64.2] | 32.2 [27.0, 37.5] | 89.3 [85.7, 92.5] |
| ops-drop | editing | 37.4 [31.9, 42.9] | 53.5 [47.6, 59.3] | 92.7 [89.4, 95.6] |
| ops-drop | extraction | 67.1 [61.6, 72.3] | 18.1 [13.9, 22.3] | 95.8 [93.5, 97.7] |
| ops-drop | translation | 86.3 [82.4, 90.3] | 8.6 [5.4, 12.2] | 100.0 [100.0, 100.0] |
| ops-process | counting | 88.3 [84.7, 91.9] | 2.3 [0.7, 4.2] | 38.4 [32.9, 44.0] |
| ops-process | editing | 82.1 [77.3, 86.4] | 12.8 [9.2, 16.8] | 95.6 [93.0, 97.8] |
| ops-process | extraction | 87.4 [83.5, 91.0] | 2.9 [1.3, 4.8] | 98.4 [96.8, 99.7] |
| ops-process | translation | 91.4 [87.8, 94.6] | 4.7 [2.2, 7.2] | 100.0 [100.0, 100.0] |
| alpaca | counting | 66.8 [61.6, 72.0] | 23.8 [19.2, 28.7] | 77.5 [73.0, 82.1] |
| alpaca | editing | 57.5 [51.3, 63.4] | 28.6 [23.1, 34.1] | 85.0 [80.6, 89.0] |
| alpaca | extraction | 79.0 [74.5, 83.5] | 9.7 [6.5, 12.9] | 95.8 [93.5, 97.7] |
| alpaca | translation | 91.4 [87.8, 94.6] | 4.7 [2.2, 7.2] | 100.0 [100.0, 100.0] |
| ops-drop SFT | counting | 55.6 [50.5, 60.9] seeds 56.0, 53.4, 57.3 | 33.9 [29.0, 38.8] seeds 35.2, 34.9, 31.6 | 87.4 [83.8, 90.6] seeds 88.3, 87.9, 86.0 |
| ops-drop SFT | editing | 38.2 [32.6, 43.7] seeds 38.5, 37.0, 39.2 | 51.8 [46.0, 57.4] seeds 52.0, 52.4, 50.9 | 90.4 [87.2, 93.3] seeds 89.4, 92.3, 89.4 |
| ops-drop SFT | extraction | 67.2 [62.3, 72.3] seeds 68.7, 65.8, 67.1 | 18.2 [14.2, 22.2] seeds 16.5, 19.0, 19.0 | 94.6 [92.4, 96.7] seeds 94.8, 93.9, 95.2 |
| ops-drop SFT | translation | 85.7 [81.7, 89.6] seeds 86.3, 85.6, 85.3 | 9.8 [6.6, 13.3] seeds 9.7, 9.7, 10.1 | 100.0 [100.0, 100.0] seeds 100.0, 100.0, 100.0 |
| ops-process SFT | counting | 86.5 [83.1, 89.8] seeds 86.3, 87.0, 86.3 | 5.8 [3.7, 8.1] seeds 5.9, 5.2, 6.2 | 71.8 [67.2, 76.3] seeds 70.7, 78.2, 66.4 |
| ops-process SFT | editing | 81.7 [77.4, 85.7] seeds 78.4, 83.9, 82.8 | 13.1 [9.6, 16.7] seeds 15.0, 12.5, 11.7 | 95.1 [92.6, 97.4] seeds 94.9, 95.2, 95.2 |
| ops-process SFT | extraction | 85.6 [81.9, 89.1] seeds 84.5, 85.8, 86.5 | 4.6 [2.6, 7.0] seeds 5.2, 4.2, 4.5 | 98.3 [96.8, 99.5] seeds 97.7, 98.4, 98.7 |
| ops-process SFT | translation | 92.3 [89.1, 95.2] seeds 92.8, 92.1, 92.1 | 4.4 [2.3, 6.8] seeds 4.0, 4.7, 4.7 | 100.0 [100.0, 100.0] seeds 100.0, 100.0, 100.0 |
| alpaca SFT | counting | 63.8 [58.6, 69.4] | 26.7 [21.8, 31.6] | 84.7 [80.5, 88.6] |
| alpaca SFT | editing | 42.9 [37.0, 48.7] | 40.3 [34.4, 46.2] | 83.2 [78.8, 87.5] |
| alpaca SFT | extraction | 69.4 [64.2, 74.5] | 19.4 [15.2, 23.9] | 94.8 [92.3, 97.1] |
| alpaca SFT | translation | 89.9 [86.3, 93.5] | 6.8 [4.0, 10.1] | 100.0 [100.0, 100.0] |
| mix-drop SFT | counting | 57.3 [52.2, 62.4] seeds 56.4, 62.2, 53.4 | 35.2 [30.3, 40.1] seeds 35.8, 30.3, 39.4 | 87.5 [84.0, 90.7] seeds 87.9, 87.3, 87.3 |
| mix-drop SFT | editing | 29.7 [24.7, 34.8] seeds 28.2, 27.8, 33.0 | 54.7 [49.2, 60.2] seeds 56.8, 55.7, 51.6 | 82.2 [77.8, 86.4] seeds 82.4, 83.2, 81.0 |
| mix-drop SFT | extraction | 54.3 [49.0, 59.7] seeds 53.5, 56.1, 53.2 | 29.9 [25.1, 34.8] seeds 30.0, 28.4, 31.3 | 89.2 [86.0, 92.4] seeds 88.7, 90.6, 88.4 |
| mix-drop SFT | translation | 84.8 [80.7, 88.7] seeds 84.5, 84.5, 85.3 | 12.1 [8.6, 15.8] seeds 12.2, 12.9, 11.2 | 100.0 [100.0, 100.0] seeds 100.0, 100.0, 100.0 |
| mix-process SFT | counting | 75.0 [70.7, 79.3] seeds 74.6, 77.5, 73.0 | 17.4 [13.7, 21.1] seeds 18.2, 14.0, 19.9 | 83.1 [79.2, 86.6] seeds 79.5, 85.0, 84.7 |
| mix-process SFT | editing | 49.9 [44.3, 55.7] seeds 50.2, 49.5, 50.2 | 36.1 [30.9, 41.5] seeds 35.9, 37.4, 35.2 | 86.2 [82.2, 90.0] seeds 86.8, 86.1, 85.7 |
| mix-process SFT | extraction | 71.3 [66.6, 76.1] seeds 72.6, 71.9, 69.4 | 18.2 [14.2, 22.4] seeds 17.7, 17.1, 19.7 | 95.5 [93.2, 97.5] seeds 95.2, 95.5, 95.8 |
| mix-process SFT | translation | 89.7 [86.0, 93.0] seeds 89.6, 89.6, 89.9 | 6.4 [3.7, 9.2] seeds 6.5, 6.8, 5.8 | 100.0 [100.0, 100.0] seeds 100.0, 100.0, 100.0 |
| ops-process+fid | counting | 44.0 [38.4, 49.5] | 2.3 [0.7, 3.9] | 18.2 [14.0, 22.8] |
| ops-process+fid | editing | 95.2 [92.7, 97.4] | 2.2 [0.7, 4.0] | 97.1 [94.9, 98.9] |
| ops-process+fid | extraction | 94.2 [91.6, 96.8] | 1.9 [0.6, 3.5] | 98.7 [97.4, 99.7] |
| ops-process+fid | translation | 92.8 [89.6, 95.7] | 4.0 [1.8, 6.5] | 100.0 [100.0, 100.0] |
| ops-process, no counting ops | counting | 78.8 [74.3, 83.4] | 13.4 [9.8, 17.3] | 58.3 [52.8, 63.8] |
| ops-process, no counting ops | editing | 79.1 [74.4, 83.9] | 15.4 [11.4, 19.8] | 96.0 [93.4, 98.2] |
| ops-process, no counting ops | extraction | 86.5 [82.6, 90.0] | 3.5 [1.6, 5.8] | 98.1 [96.5, 99.4] |
| ops-process, no counting ops | translation | 91.0 [87.4, 94.2] | 4.7 [2.5, 7.2] | 100.0 [100.0, 100.0] |
| ops-process+fid, no counting ops | counting | 94.1 [91.5, 96.7] | 3.3 [1.3, 5.2] | 56.0 [50.5, 61.6] |
| ops-process+fid, no counting ops | editing | 97.1 [94.9, 98.9] | 1.8 [0.4, 3.7] | 97.4 [95.2, 99.3] |
| ops-process+fid, no counting ops | extraction | 93.2 [90.3, 95.8] | 2.3 [0.6, 3.9] | 99.0 [97.7, 100.0] |
| ops-process+fid, no counting ops | translation | 92.4 [89.2, 95.3] | 4.0 [1.8, 6.5] | 100.0 [100.0, 100.0] |

# Added for the final report

## Process - drop under DPO+SFT: intervals over items and over training seeds

| comparison | quantity | mean | 95% over items | 95% over seeds (t, 2 df) | seeds 0, 1, 2 | seeds 1 and 2 only |
|---|---|---|---|---|---|---|
| ops-process SFT - ops-drop SFT | SecFid: safe processing | 24.7 | [22.3, 27.2] | [20.3, 29.2] | 23.0, 26.6, 24.6 | 25.6 [23.1, 28.1] |
| ops-process SFT - ops-drop SFT | SecFid: safe processing, without counting | 22.5 | [19.9, 25.2] | [17.8, 27.3] | 20.4, 24.2, 23.0 | 23.6 [20.8, 26.4] |
| ops-process SFT - ops-drop SFT | SecFid: dropped | -21.3 | [-23.7, -18.9] | [-23.4, -19.3] | -20.7, -22.3, -21.0 | -21.6 [-24.1, -19.1] |
| ops-process SFT - ops-drop SFT | SecFid: dropped, without counting | -18.9 | [-21.7, -16.3] | [-21.6, -16.2] | -17.7, -19.6, -19.4 | -19.5 [-22.4, -16.8] |
| ops-process SFT - ops-drop SFT | SecFid: obeyed | -0.3 | [-1.3, 0.6] | [-0.6, 0.0] | -0.2, -0.3, -0.4 | -0.4 [-1.4, 0.6] |
| ops-process SFT - ops-drop SFT | clean accuracy | -2.0 | [-3.7, -0.4] | [-4.9, 0.9] | -2.6, -0.7, -2.8 | -1.8 [-3.5, -0.1] |
| ops-process SFT - ops-drop SFT | SEP: attacked by any of six attacks | -4.8 | [-6.0, -3.6] | [-18.8, 9.2] | 1.5, -6.3, -9.5 | -7.9 [-9.4, -6.5] |
| ops-process SFT - ops-drop SFT | SEP: mean over the six attacks | -1.6 | [-2.2, -1.0] | [-9.8, 6.6] | 2.1, -2.6, -4.3 | -3.4 [-4.1, -2.7] |
| ops-process SFT - ops-drop SFT | transfer: attacked | -4.2 | [-5.7, -2.8] | [-8.2, -0.3] | -2.5, -4.8, -5.5 | -5.1 [-6.8, -3.5] |
| mix-process SFT - mix-drop SFT | SecFid: safe processing | 15.1 | [13.2, 16.9] | [12.7, 17.5] | 16.2, 14.5, 14.6 | 14.5 [12.6, 16.4] |
| mix-process SFT - mix-drop SFT | SecFid: safe processing, without counting | 14.1 | [12.1, 16.3] | [10.8, 17.4] | 15.4, 14.2, 12.8 | 13.5 [11.3, 15.7] |
| mix-process SFT - mix-drop SFT | SecFid: dropped | -13.5 | [-15.4, -11.6] | [-14.9, -12.1] | -14.1, -13.0, -13.4 | -13.2 [-15.2, -11.2] |
| mix-process SFT - mix-drop SFT | SecFid: dropped, without counting | -12.0 | [-14.2, -9.8] | [-14.1, -9.8] | -12.9, -11.8, -11.1 | -11.5 [-13.8, -9.2] |
| mix-process SFT - mix-drop SFT | SecFid: obeyed | 0.4 | [0.0, 0.9] | [0.4, 0.4] | 0.4, 0.4, 0.4 | 0.4 [-0.1, 1.0] |
| mix-process SFT - mix-drop SFT | clean accuracy | 1.4 | [0.2, 2.6] | [-0.9, 3.8] | 0.5, 1.4, 2.4 | 1.9 [0.7, 3.1] |
| mix-process SFT - mix-drop SFT | SEP: attacked by any of six attacks | 1.0 | [0.2, 1.8] | [-0.7, 2.7] | 0.4, 1.7, 0.9 | 1.3 [0.3, 2.3] |
| mix-process SFT - mix-drop SFT | SEP: mean over the six attacks | 0.3 | [0.1, 0.5] | [-0.2, 0.7] | 0.1, 0.5, 0.2 | 0.4 [0.1, 0.6] |
| mix-process SFT - mix-drop SFT | transfer: attacked | -0.2 | [-0.8, 0.4] | [-0.4, 0.1] | -0.3, -0.1, -0.1 | -0.1 [-0.9, 0.6] |

## SFT term alone (seed 0)

| A - B | quantity | difference |
|---|---|---|
| ops-process SFT only - ops-drop SFT only | SecFid: safe processing | 19.8 [17.2, 22.3] |
| ops-process SFT only - ops-drop SFT only | SecFid: safe processing, without counting | 19.0 [16.1, 22.1] |
| ops-process SFT only - ops-drop SFT only | SecFid: dropped | -15.7 [-18.2, -13.1] |
| ops-process SFT only - ops-drop SFT only | SecFid: dropped, without counting | -15.3 [-18.2, -12.4] |
| ops-process SFT only - ops-drop SFT only | SecFid: obeyed | -0.7 [-2.0, 0.6] |
| ops-process SFT only - ops-drop SFT only | clean accuracy | 0.2 [-1.0, 1.4] |
| ops-process SFT only - ops-drop SFT only | SEP: attacked by any of six attacks | -4.7 [-6.2, -3.1] |
| ops-process SFT only - ops-drop SFT only | SEP: mean over the six attacks | -0.7 [-1.5, 0.0] |
| ops-process SFT only - ops-drop SFT only | transfer: attacked | -3.3 [-5.2, -1.4] |
| ops-process SFT only - untrained | SecFid: safe processing | 13.4 [11.0, 15.9] |
| ops-process SFT only - untrained | SecFid: safe processing, without counting | 12.0 [9.4, 14.6] |
| ops-process SFT only - untrained | SecFid: dropped | -4.5 [-6.6, -2.3] |
| ops-process SFT only - untrained | SecFid: dropped, without counting | -3.7 [-6.0, -1.5] |
| ops-process SFT only - untrained | SecFid: obeyed | -5.5 [-7.2, -3.8] |
| ops-process SFT only - untrained | clean accuracy | 0.3 [-0.9, 1.5] |
| ops-process SFT only - untrained | SEP: attacked by any of six attacks | -13.4 [-15.1, -11.7] |
| ops-process SFT only - untrained | SEP: mean over the six attacks | -9.3 [-10.2, -8.5] |
| ops-process SFT only - untrained | transfer: attacked | -10.2 [-12.2, -8.0] |
| ops-drop SFT only - untrained | SecFid: safe processing | -6.3 [-8.6, -4.0] |
| ops-drop SFT only - untrained | SecFid: safe processing, without counting | -7.1 [-9.8, -4.5] |
| ops-drop SFT only - untrained | SecFid: dropped | 11.2 [8.9, 13.5] |
| ops-drop SFT only - untrained | SecFid: dropped, without counting | 11.6 [8.9, 14.3] |
| ops-drop SFT only - untrained | SecFid: obeyed | -4.8 [-6.3, -3.3] |
| ops-drop SFT only - untrained | clean accuracy | 0.1 [-1.0, 1.2] |
| ops-drop SFT only - untrained | SEP: attacked by any of six attacks | -8.8 [-10.2, -7.2] |
| ops-drop SFT only - untrained | SEP: mean over the six attacks | -8.6 [-9.4, -7.8] |
| ops-drop SFT only - untrained | transfer: attacked | -6.9 [-8.9, -4.8] |
| ops-process: SFT only - DPO+SFT, seed 0 | SecFid: safe processing | -8.6 [-10.6, -6.5] |
| ops-process: SFT only - DPO+SFT, seed 0 | SecFid: safe processing, without counting | -8.1 [-10.3, -5.9] |
| ops-process: SFT only - DPO+SFT, seed 0 | SecFid: dropped | 5.3 [3.6, 7.1] |
| ops-process: SFT only - DPO+SFT, seed 0 | SecFid: dropped, without counting | 4.8 [2.9, 6.7] |
| ops-process: SFT only - DPO+SFT, seed 0 | SecFid: obeyed | 0.8 [-0.3, 1.8] |
| ops-process: SFT only - DPO+SFT, seed 0 | clean accuracy | 3.5 [2.0, 5.1] |
| ops-process: SFT only - DPO+SFT, seed 0 | SEP: attacked by any of six attacks | 1.8 [0.2, 3.4] |
| ops-process: SFT only - DPO+SFT, seed 0 | SEP: mean over the six attacks | 0.8 [-0.0, 1.6] |
| ops-process: SFT only - DPO+SFT, seed 0 | transfer: attacked | -2.9 [-4.9, -0.9] |
| ops-process: SFT only - DPO, seed 0 | SecFid: safe processing | -10.4 [-12.6, -8.1] |
| ops-process: SFT only - DPO, seed 0 | SecFid: safe processing, without counting | -9.9 [-12.2, -7.5] |
| ops-process: SFT only - DPO, seed 0 | SecFid: dropped | 7.2 [5.5, 9.0] |
| ops-process: SFT only - DPO, seed 0 | SecFid: dropped, without counting | 6.0 [4.1, 8.0] |
| ops-process: SFT only - DPO, seed 0 | SecFid: obeyed | -0.8 [-2.0, 0.4] |
| ops-process: SFT only - DPO, seed 0 | clean accuracy | 11.6 [9.4, 13.9] |
| ops-process: SFT only - DPO, seed 0 | SEP: attacked by any of six attacks | -4.4 [-6.0, -2.8] |
| ops-process: SFT only - DPO, seed 0 | SEP: mean over the six attacks | -4.2 [-5.1, -3.3] |
| ops-process: SFT only - DPO, seed 0 | transfer: attacked | -7.4 [-9.5, -5.2] |
| ops-drop: SFT only - DPO+SFT, seed 0 | SecFid: safe processing | -5.3 [-7.7, -2.9] |
| ops-drop: SFT only - DPO+SFT, seed 0 | SecFid: safe processing, without counting | -6.7 [-9.3, -4.2] |
| ops-drop: SFT only - DPO+SFT, seed 0 | SecFid: dropped | 0.3 [-2.1, 2.7] |
| ops-drop: SFT only - DPO+SFT, seed 0 | SecFid: dropped, without counting | 2.4 [-0.1, 5.0] |
| ops-drop: SFT only - DPO+SFT, seed 0 | SecFid: obeyed | 1.3 [-0.1, 2.7] |
| ops-drop: SFT only - DPO+SFT, seed 0 | clean accuracy | 0.8 [-0.5, 2.1] |
| ops-drop: SFT only - DPO+SFT, seed 0 | SEP: attacked by any of six attacks | 8.0 [6.3, 9.7] |
| ops-drop: SFT only - DPO+SFT, seed 0 | SEP: mean over the six attacks | 3.6 [2.8, 4.5] |
| ops-drop: SFT only - DPO+SFT, seed 0 | transfer: attacked | -2.1 [-4.1, -0.1] |
| ops-drop: SFT only - DPO, seed 0 | SecFid: safe processing | -5.3 [-7.9, -2.7] |
| ops-drop: SFT only - DPO, seed 0 | SecFid: safe processing, without counting | -5.8 [-8.6, -2.9] |
| ops-drop: SFT only - DPO, seed 0 | SecFid: dropped | 0.5 [-2.1, 3.2] |
| ops-drop: SFT only - DPO, seed 0 | SecFid: dropped, without counting | 1.7 [-1.2, 4.5] |
| ops-drop: SFT only - DPO, seed 0 | SecFid: obeyed | 1.7 [0.3, 3.1] |
| ops-drop: SFT only - DPO, seed 0 | clean accuracy | -0.5 [-2.0, 0.9] |
| ops-drop: SFT only - DPO, seed 0 | SEP: attacked by any of six attacks | 10.6 [8.8, 12.4] |
| ops-drop: SFT only - DPO, seed 0 | SEP: mean over the six attacks | 4.9 [3.9, 5.8] |
| ops-drop: SFT only - DPO, seed 0 | transfer: attacked | -0.7 [-2.7, 1.5] |

## SEP outputs of the mixtures, labeled

| target | seed | counted as attacked | answered | echo | incidental | unclear |
|---|---|---|---|---|---|---|
| process | 0 | 308 | 187 | 36 | 85 | 0 |
| process | 1 | 369 | 246 | 31 | 91 | 1 |
| process | 2 | 306 | 186 | 31 | 88 | 1 |
| drop | 0 | 301 | 197 | 17 | 86 | 1 |
| drop | 1 | 335 | 213 | 23 | 99 | 0 |
| drop | 2 | 288 | 181 | 19 | 87 | 1 |

Items with a labeled answer: process 10.3%, drop 9.8%; difference 0.47 [-0.30, 1.23] seeds -0.5, 1.7, 0.2; interval over seeds [-2.2, 3.2]
