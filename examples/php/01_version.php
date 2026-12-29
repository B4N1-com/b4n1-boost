<?php
$bin = "/home/b4n1/B4N1-Frameworks/private-repos/b4n1-boost/target/release/b4n1-boost";
$out = trim(shell_exec(escapeshellarg($bin) . " --version 2>&1"));
if ($out === "") $out = trim(shell_exec(escapeshellarg($bin) . " --help 2>&1"));
echo "version: " . explode("\n", $out)[0] . "\n";
echo "OK\n";
