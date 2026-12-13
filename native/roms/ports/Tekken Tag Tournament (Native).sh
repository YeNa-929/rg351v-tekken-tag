#!/bin/sh
# Run outside EmulationStation's cgroup, which is stopped for direct DRM/KMS.
exec systemd-run --unit=rg351v-tekken-native --collect --no-block --property=TimeoutStopSec=15s /bin/sh /storage/ttt/ns12-native/rg351v-native/launch.sh
