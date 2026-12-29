'use strict';
const { execFileSync } = require('child_process');
const BIN = process.env.B4N1BOOST_BIN || '/home/b4n1/B4N1-Frameworks/private-repos/b4n1-boost/target/release/b4n1-boost';
const out = execFileSync(BIN, ['--help'], { encoding: 'utf8' });
console.log('help lines:', out.trim().split('\n').length);
console.log('OK');
