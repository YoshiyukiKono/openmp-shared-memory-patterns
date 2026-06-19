# 4. Race Condition

Shared memory is powerful because all threads can see the same variables.

It is dangerous for the same reason.

Consider:

```c
counter++;
```

This looks atomic, but it is not. It is roughly:

```text
read counter
add 1
write counter
```

Two threads can read the same old value and overwrite each other.

This is a race condition.

The example `02_race_condition.c` intentionally demonstrates the problem. The result may be smaller than expected.
