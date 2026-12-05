A simulator for six page replacement algorithms (FIFO, LIFO, LRU, MRU, OPT and Clock) on a reference string with a configurable number of frames. For each policy it prints a step-by-step trace showing frame contents, hit or fault, and the evicted page, then compares total page faults. LRU and MRU track the last-used position of each page, OPT looks ahead in the remaining reference string to evict the page used furthest in the future, and Clock uses reference bits and a circular hand. It validates its inputs and returns the trace as data, so the simulation is separate from the printing."

Why it counts as complex

Six different algorithms with different state: recency timestamps, a look-ahead, and a circular pointer with reference bits.
The simulation logic is separate from the display code.
It handles the edge cases: empty frames still filling, a page that is never used again (OPT), invalid policy names, and a frame count below 1.
