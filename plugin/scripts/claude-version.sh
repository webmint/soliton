#!/bin/bash
# Names an installed Claude Code that is older than Soliton supports. Prints nothing when it is new enough or cannot be asked,
# and always succeeds: an old version never blocks. Called by /soliton:setup.
MINIMUM=2.1.352   # the plugin's README.md states the same number
found="$(claude --version < /dev/null 2>/dev/null | grep -oE '[0-9]+\.[0-9]+\.[0-9]+' | head -n 1)"
older="$(printf '%s\n%s\n' "$found" "$MINIMUM" | sort -t. -k1,1n -k2,2n -k3,3n | head -n 1)"
if [ -n "$found" ] && [ "$found" != "$MINIMUM" ] && [ "$older" = "$found" ]; then
  echo "Claude Code $found is older than $MINIMUM, the oldest version Soliton supports. Update it: claude update"
fi
exit 0
