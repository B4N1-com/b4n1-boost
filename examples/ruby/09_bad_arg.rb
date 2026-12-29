# frozen_string_literal: true
BIN = "/home/b4n1/B4N1-Frameworks/private-repos/b4n1-boost/target/release/b4n1-boost"
system("#{BIN} nonexistent-verb-xyz > /dev/null 2>&1")
status = $?.exitstatus
puts "exit (expect !=0): #{status}"
raise "expected non-zero" if status == 0
puts "OK"
