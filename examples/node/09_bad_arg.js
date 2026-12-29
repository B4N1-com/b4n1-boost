'use strict';
const { execFileSync } = require('child_process');
const BIN = process.env.B4N1BOOST_BIN || '/home/b4n1/B4N1-Frameworks/private-repos/b4n1-boost/target/release/b4n1-boost';
try {
  execFileSync(BIN, ['nonexistent-verb-xyz'], { encoding: 'utf8' });
  console.log('unexpected success');
  process.exit(1);
} catch (e) {
  console.log('exit (expect !=0):', e.status);
  console.log('OK');
}
