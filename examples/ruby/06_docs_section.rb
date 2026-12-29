# frozen_string_literal: true
BIN = "/home/b4n1/B4N1-Frameworks/private-repos/b4n1-boost/target/release/b4n1-boost"
out = `#{BIN} docs --section quickstart 2>&1`.strip
puts "section lines: #{out.lines.size}"
puts "OK"
