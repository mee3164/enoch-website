import { chromium } from '/opt/node22/lib/node_modules/playwright/index.mjs';
import path from 'path';
const dir=decodeURIComponent(path.dirname(new URL(import.meta.url).pathname));
const b=await chromium.launch({executablePath:'/opt/pw-browsers/chromium-1243/chrome-linux64/chrome'});
const p=await b.newPage({viewport:{width:1080,height:1350}});
await p.goto('file://'+dir+'/poster2.html');await p.waitForTimeout(700);
await p.locator('#p').screenshot({path:dir+'/poster2.png'});await b.close();
