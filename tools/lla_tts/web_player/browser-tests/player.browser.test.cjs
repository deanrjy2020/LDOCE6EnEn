'use strict';
const {test,before,after}=require('node:test');
const assert=require('node:assert/strict');
const {readFileSync}=require('node:fs');
const {join}=require('node:path');
const {chromium}=require('playwright-core');
const {database}=require('../test-database.cjs');

const origin='http://localhost:45111';
const cdn='https://cdn.jsdelivr.net/npm/aplayer@1.10.1/dist/APlayer.min.js';
const html=readFileSync(join(__dirname,'..','index.html'));
const mp3=readFileSync(join(__dirname,'silence.mp3'));
const playerScript=readFileSync(require.resolve('aplayer/dist/APlayer.min.js'));
const workerSource=readFileSync(join(__dirname,'..','_worker.js'));
const worker=import('data:text/javascript;base64,'+workerSource.toString('base64'));
const tracks=['First sample','Second sample','Third sample'].map((name,i)=>{
    const id=String(i+1).padStart(4,'0');
    return {id,name,base:id+'-fixture'};
});
const folder='0001-0010';
const media=new Map();
for(const track of tracks){
    const base='0001-0100/'+folder+'/'+track.base;
    media.set(base+'.mp3',mp3);
    media.set(base+'.lrc',Buffer.from('[00:00.00]'+track.name+' intro\n[00:01.00]'+
        track.name+' middle\n[00:06.50]'+track.name+' ending\n'));
}

let browser;
before(async()=>{
    const channel=process.env.LLA_BROWSER_CHANNEL||(process.platform==='win32'?'msedge':'chromium');
    browser=await chromium.launch(channel==='chromium'?{}:{channel});
});
after(async()=>{await browser?.close()});

async function setup(t,availableTracks=tracks){
    const playlist=JSON.stringify({groups:[{folder,tracks:availableTracks}]});
    const {default:handler}=await worker;
    const db=database(),context=await browser.newContext({reducedMotion:'reduce'});
    const errors=[];
    const env={DB:db,ASSETS:{fetch(request){
        switch(new URL(request.url??request,origin).pathname){
        case '/':return new Response(html,{headers:{'Content-Type':'text/html; charset=utf-8'}});
        case '/playlist.json':return new Response(playlist,{headers:{'Content-Type':'application/json'}});
        default:return new Response(null,{status:404});
        }
    }},MEDIA:{
        head(key){
            const bytes=media.get(key);
            return bytes?{size:bytes.length,etag:key,httpEtag:'"'+key+'"'}:null;
        },
        get(key,options){
            const obj=this.head(key),range=options?.range;
            if(!obj)return null;
            const bytes=media.get(key);
            return {...obj,body:range?bytes.subarray(range.offset,range.offset+range.length):bytes};
        }
    }};
    async function request(method,url,headers,body){
        if(body)headers.set('Content-Length',String(body.length));
        return handler.fetch(new Request(url,{method,headers,body}),env);
    }
    // Playwright fulfills local test traffic in-process; no actual network or production credentials.
    await context.route('**/*',async route=>{
        try{
            const req=route.request(),url=req.url();
            if(url===cdn){
                return await route.fulfill({contentType:'application/javascript',body:playerScript});
            }
            if(new URL(url).origin!==origin)return await route.abort();
            const result=await request(req.method(),url,new Headers(req.headers()),req.postDataBuffer()||undefined);
            await route.fulfill({status:result.status,headers:Object.fromEntries(result.headers),
                body:Buffer.from(await result.arrayBuffer())});
        }catch(error){
            errors.push(error.message);
            await route.abort().catch(()=>{});
        }
    });
    const page=await context.newPage();
    page.on('pageerror',error=>errors.push(error.message));
    page.setDefaultTimeout(7000);
    t.after(async()=>{
        await context.close();
        db.sqlite.close();
        assert.deepEqual(errors,[],'Unexpected browser or local request errors');
    });
    await page.goto(origin);
    await page.locator('#play:enabled').waitFor();
    assert.equal(await page.locator('#engine .aplayer-body').count(),1,
        'The test must exercise an initialized APlayer, not the native fallback');
    return {page,completionCount:id=>db.sqlite.prepare("SELECT COUNT(*) AS n FROM listen_completions WHERE track_id=?").get(id).n,
        api:async resource=>{
        const result=await request('GET',origin+'/api/'+resource,new Headers());
        assert.equal(result.status,200);
        return result.json();
    }};
}

const trackButton=page=>page.locator('#menu');
const heart=page=>page.locator('#current-favorite');
const isPaused=async page=>await page.locator('#play').getAttribute('aria-label')==='Play';
const time=async page=>Number(await page.locator('#seek').inputValue());
const selected=(page,id)=>page.waitForFunction(id=>document.querySelector('#menu').textContent===id,id);
const active=(page,text)=>page.locator('#words .active').filter({hasText:text}).waitFor();
const ready=page=>page.locator('#seek:enabled').waitFor();
async function choose(page,i){
    await trackButton(page).click();
    await page.locator('#track-rows .picker-option').filter({hasText:tracks[i].name}).click();
    await selected(page,tracks[i].id);
    await ready(page);
}
async function eventually(check){
    const deadline=Date.now()+5000;
    for(;;){
        try{return await check()}catch(e){if(Date.now()>=deadline)throw e}
        await new Promise(resolve=>setTimeout(resolve,50));
    }
}

test('browser: select an MP3, play and pause, highlight and seek by transcript',{timeout:25000},async t=>{
    const {page}=await setup(t);
    await choose(page,1);
    await active(page,'Second sample middle');
    assert.equal(await isPaused(page),false);
    assert.ok(await time(page)>=1);
    await page.getByRole('button',{name:'Pause',exact:true}).click();
    await page.getByRole('button',{name:'Play',exact:true}).waitFor();
    await page.getByRole('button',{name:'Second sample ending',exact:true}).click();
    await active(page,'Second sample ending');
    await eventually(async()=>assert.ok(Math.abs(await time(page)-6.5)<0.25));
    await page.getByRole('button',{name:'Play',exact:true}).waitFor();
    await page.getByRole('button',{name:'Play',exact:true}).click();
    await eventually(async()=>assert.ok(await time(page)>6.65 && !await isPaused(page)));
});

test('browser: after refreshing, resume the selected track at its saved position',{timeout:25000},async t=>{
    const {page,api}=await setup(t);
    await choose(page,1);
    await active(page,'Second sample middle');
    await page.getByRole('button',{name:'Pause',exact:true}).click();
    const pausedAt=await time(page);
    await eventually(async()=>{
        const {state}=await api('progress'),saved=state?.progress[folder];
        assert.equal(saved?.base,tracks[1].base);
        assert.ok(Math.abs(saved.time-pausedAt)<0.25);
    });
    await page.reload();
    await selected(page,'0002');
    await ready(page);
    await eventually(async()=>assert.ok(Math.abs(await time(page)-pausedAt)<0.25));
    await page.getByRole('button',{name:'Play',exact:true}).waitFor();
    await page.getByRole('button',{name:'Play',exact:true}).click();
    await eventually(async()=>assert.ok(await time(page)>pausedAt+0.15 && !await isPaused(page)));
});

test('browser: persist favorite and unfavorite, skip favorites automatically but allow manual play',{timeout:30000},async t=>{
    const {page,api}=await setup(t);
    await choose(page,1);
    await page.getByRole('button',{name:'Pause',exact:true}).click();
    await heart(page).click();
    await eventually(async()=>assert.deepEqual((await api('favorites')).ids,['0002']));
    await page.reload();
    await selected(page,'0002');
    await page.locator('#current-favorite[aria-pressed="true"]').waitFor();

    await choose(page,0);
    await page.getByRole('button',{name:'First sample ending',exact:true}).click();
    await selected(page,'0003'); // The first MP3 ends naturally after the seek; the starred second is skipped.
    await eventually(async()=>assert.equal(await isPaused(page),false));
    await choose(page,1);
    await eventually(async()=>assert.equal(await isPaused(page),false));
    await page.getByRole('button',{name:'Pause',exact:true}).click();
    await heart(page).click();
    await eventually(async()=>assert.deepEqual((await api('favorites')).ids,[]));
    await page.reload();
    await selected(page,'0002');
    await page.locator('#current-favorite[aria-pressed="false"]').waitFor();
});

test('browser: one device counts three uninterrupted plays and auto-stars only on the third',{timeout:40000},async t=>{
    const {page,api,completionCount}=await setup(t,tracks.slice(0,1));
    const track=tracks[0],play=page.getByRole('button',{name:'Play',exact:true});
    await ready(page);
    await selected(page,track.id);
    await trackButton(page).click();
    await page.getByLabel('Playback speed').selectOption('2');
    await trackButton(page).click();
    const option=page.locator('#track-rows .track-favorite');
    const count=option.locator('.track-listen-count');
    const icon=option.locator('svg');
    await trackButton(page).click();
    assert.equal(await count.innerText(),'(0)');
    assert.equal(await icon.isVisible(),false);
    assert.equal(await option.evaluate(el=>el.getBoundingClientRect().width),44);
    const idPosition=()=>page.locator("#track-rows .picker-number").evaluate(el=>el.getBoundingClientRect().left);
    const alignedAt=await idPosition();
    await trackButton(page).click();

    for(let round=1;round<=3;round++){
        assert.ok(await time(page)<0.05,'each round must start at the beginning');
        await play.click();
        await page.getByRole('button',{name:'Pause',exact:true}).waitFor();
        // Let the MP3 end naturally: no seeking, synthetic media events, or injected count.
        await active(page,'First sample ending');
        await play.waitFor();
        await eventually(()=>assert.equal(completionCount(track.id),round));
        await page.waitForFunction(()=>Number(document.querySelector('#seek').value)<0.05);
        const snapshot=await api('favorites');
        assert.deepEqual(snapshot.ids,round===3?[track.id]:[]);
        assert.deepEqual(snapshot.counts,{[track.id]:round});
        await page.locator('#current-favorite[aria-pressed="'+(round===3)+'"]').waitFor();
        await trackButton(page).click();
        await eventually(async()=>{
            assert.equal(await count.isVisible(),round<3);
            assert.equal(await icon.isVisible(),round===3);
            assert.equal(await idPosition(),alignedAt);
            if(round<3)assert.equal(await count.innerText(),"("+round+")");
        });
        await trackButton(page).click();
    }
    await trackButton(page).click();
    await option.click();
    await eventually(async()=>assert.equal(await count.innerText(),'(0)'));
    await eventually(async()=>assert.deepEqual((await api('favorites')).counts,{}));
    await option.click();
    await eventually(async()=>assert.equal(await icon.isVisible(),true));
    assert.equal(await count.isVisible(),false);
});

test('browser: tapping a subtitle to dismiss any picker does not seek or discard the listen',{timeout:30000},async t=>{
    const {page,completionCount}=await setup(t,tracks.slice(0,1));
    const id=tracks[0].id;
    const play=page.getByRole('button',{name:'Play',exact:true});
    await ready(page);
    await trackButton(page).click();
    await page.getByLabel('Playback speed').selectOption('2');
    await trackButton(page).click();
    await play.click();
    await active(page,'First sample middle');
    await page.getByRole('button',{name:'Pause',exact:true}).click();
    await play.waitFor();
    const before=await time(page);
    const ending=page.getByRole('button',{name:'First sample ending',exact:true});
    for(const selector of ['#major','#group','#menu']){
        const menu=page.locator(selector);
        await menu.click();
        assert.equal(await menu.getAttribute('aria-expanded'),'true');
        await ending.click({position:{x:8,y:12}});
        assert.equal(await menu.getAttribute('aria-expanded'),'false');
        assert.ok(Math.abs(await time(page)-before)<0.1,'dismissing the '+selector+' picker must not seek');
    }
    await play.click();
    await play.waitFor();
    await eventually(()=>assert.equal(completionCount(id),1,'a dismissed menu must not discard the round'));
    await page.waitForFunction(()=>Number(document.querySelector('#seek').value)<0.05);

    await ending.click({position:{x:8,y:12}});
    await active(page,'First sample ending');
    await eventually(async()=>assert.ok(Math.abs(await time(page)-6.5)<0.25,'a subtitle still seeks with no menu open'));
});
