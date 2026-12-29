'use strict';
const { execFileSync } = require('child_process');
const BIN = process.env.B4N1BOOST_BIN || '/home/b4n1/B4N1-Frameworks/private-repos/b4n1-boost/target/release/b4n1-boost';
try {
  const out = execFileSync(BIN, ['demo'], { encoding: 'utf8', timeout: 120000 });
  console.log('demo:', out.trim().slice(0, 120));
} catch (e) {
  console.log('demo:', (e.stdout || e.stderr || '').trim().slice(0, 120));
}
console.log('OK');
