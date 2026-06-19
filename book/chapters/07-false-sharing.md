# 7. False Sharing

Shared memory has caches.

Each CPU core has cache lines. If multiple threads write different variables that happen to live on the same cache line, performance can collapse.

This is called false sharing.

The program may be logically correct, but slow.

This is one of the reasons shared-memory programming is subtle. Correctness is not enough; memory layout matters.
