cd /tmp/claude-0/s/625403941794/scratchpad/story
for pair in "$@"; do w=${pair%%:*}; o=${pair#*:}; node engine.js $w.js out/$o.mp4 > log-$w.txt 2>&1; done
