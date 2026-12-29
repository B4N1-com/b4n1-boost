<?php
$bin = "/home/b4n1/B4N1-Frameworks/private-repos/b4n1-boost/target/release/b4n1-boost";
$out = trim(shell_exec(escapeshellarg($bin) . " demo --json 2>&1"));
echo "json: " . substr($out, 0, 120) . "\n";
echo "OK\n";
