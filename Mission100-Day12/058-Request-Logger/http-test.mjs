import assert from 'node:assert/strict';
import {createApp} from './app.mjs';
const server=createApp().listen(0,'127.0.0.1');
await new Promise(resolve=>server.once('listening',resolve));
try {
const base=`http://127.0.0.1:${server.address().port}`;
const response=await fetch(base+'/ping',{method:'GET'});
assert.equal(response.status,200);
assert.deepEqual(await response.json(),{"ok":true});
assert.equal((await fetch(base+'/missing')).status,404);
console.log('HTTP checks passed');
} finally {await new Promise(resolve=>server.close(resolve));}

