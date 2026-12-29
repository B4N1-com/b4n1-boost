# frozen_string_literal: true
BIN = "/home/b4n1/B4N1-Frameworks/private-repos/b4n1-boost/target/release/b4n1-boost"
raise "missing" unless File.exist?(BIN)
puts "binary exists: #{BIN}"
puts "OK"
