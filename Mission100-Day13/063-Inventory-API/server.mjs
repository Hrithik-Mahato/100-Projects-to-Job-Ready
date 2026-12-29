import {createApp} from './app.mjs';
import {store} from './db.mjs';
createApp(store).listen(3000,'127.0.0.1',()=>console.log('API on port 3000'));
