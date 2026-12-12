# `make check-cpu-sets`: the ohtaka-cpu rows against the L3 topology (colmat-benchmark#143), on the
# checked-in synthetic sysfs, so it runs anywhere. On the node itself drop --sysfs-root.
.PHONY: check-cpu-sets
check-cpu-sets:
	python3 scripts/cpu_sets.py check ohtaka-cpu --sysfs-root tests/fixtures/sysfs-ohtaka-cpu
	python3 scripts/test_cpu_sets.py -v
