'use strict';
const fs = require('fs');
const BIN = process.env.B4N1BOOST_BIN || '/home/b4n1/B4N1-Frameworks/private-repos/b4n1-boost/target/release/b4n1-boost';
console.log('binary exists:', fs.existsSync(BIN));
console.assert(fs.existsSync(BIN));
console.log('OK');
