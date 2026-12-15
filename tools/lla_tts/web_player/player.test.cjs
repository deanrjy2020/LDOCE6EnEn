'use strict';
const test=require('node:test');
const assert=require('node:assert/strict');
const fs=require('node:fs');
const path=require('node:path');
const vm=require('node:vm');
const {database}=require('./test-database.cjs');

const html=fs.readFileSync(path.join(__dirname,'index.html'),'utf8').replace(/\r\n/g,'\n');
const workerSource=fs.readFileSync(path.join(__dirname,'_worker.js'),'utf8');
const worker=import('data:text/javascript;base64,'+Buffer.from(workerSource).toString('base64'));
const pad=n=>String(n).padStart(4,'0');
const groups=Array.from({length:496},(_,i)=>{
    const first=i*10+1,id=pad(first);
    return {folder:id+'-'+pad(Math.min(4953,first+9)),tracks:[{id,base:id+'-a long name for the generated LLA track media'}]};
});
const catalog=JSON.stringify({groups});
const digest=text=>require('node:crypto').createHash('sha256').update(text).digest('hex');
const version=digest(catalog);
const mark=(g,time)=>({base:g.tracks[0].base,time,round:'a'.repeat(32)});

function section(start,end){
    const i=html.indexOf(start),j=html.indexOf(end,i+1);
    assert.ok(i>=0&&j>i,start);
    return html.slice(i,j);
}
async function api(DB,asset='/api/progress',method='GET',data){
    const body=data&&JSON.stringify(data);
    const {default:handler}=await worker;
    const env={DB,ASSETS:{fetch:async()=>new Response(catalog)}};
    const request=new Request('https://local.invalid'+asset,{method,...(body?{body,headers:{'Content-Type':'application/json','Content-Length':Buffer.byteLength(body)}}:{})});
    const r=await handler.fetch(request,env);
    return [r.status,await r.json()];
}

test('reject old and conflicting writes without erasing progress; cap a 496-group library to a 12-group patch',async()=>{
    const db=database(),all=Object.fromEntries(groups.map(g=>[g.folder,mark(g,100)]));
    const first=groups[0].folder,last=groups.at(-1).folder;
    const saved={folder:first,progress:all,rate:1,continuous:true};
    await api(db);
    db.sqlite.prepare('INSERT INTO playback VALUES (1,8,?)').run(JSON.stringify(saved));

    const incoming={folder:last,progress:{[last]:mark(groups.at(-1),12)},rate:1,continuous:true};
    assert.equal((await api(db,'/api/progress','PUT',{revision:8,state:incoming}))[0],412);
    assert.equal((await api(db,'/api/progress','PUT',{revision:8,catalog:'old',state:incoming}))[0],412);
    assert.equal((await api(db,'/api/progress','PUT',{revision:7,catalog:version,state:incoming}))[0],409);
    assert.deepEqual((await api(db))[1].state,saved);
    assert.equal((await api(db,'/api/progress','PUT',{revision:8,catalog:version,state:incoming}))[0],200);
    const remote=(await api(db))[1];
    assert.equal(Object.keys(remote.state.progress).length,496);
    assert.equal(remote.state.progress[first].time,100);
    assert.equal(remote.state.progress[last].time,12);
    assert.equal(remote.catalog,version);

    const ctx=vm.createContext({pendingGroups:new Map(groups.map(g=>[g.folder,Symbol()]))});
    vm.runInContext(section('function progressDelta(', 'async function exchange('),ctx);
    const delta=ctx.progressDelta(saved);
    assert.equal(Object.keys(delta).length,12);
    assert.ok(Buffer.byteLength(JSON.stringify({revision:9,catalog:version,state:{...saved,progress:delta}}))<49152);
});

test('a device with an unknown cloud track does not adopt its revision or cancel local pending marks',()=>{
    const first=groups[0],clock={cleared:false};
    const context=vm.createContext({revision:4,dirty:true,pendingGroups:new Map([[first.folder,Symbol()]]),
        groupByFolder:new Map([[first.folder,first]]),seekTimer:7,clearTimeout(){clock.cleared=true},
        blockProgress(){clock.blocked=true}});
    vm.runInContext(section('function knowsPlayback(', 'async function requestProgress(')+section('function restore(', 'function queueGroup('),context);
    for(const remote of [
        {revision:5,state:{folder:groups[1].folder,progress:{[groups[1].folder]:mark(groups[1],12)}}},
        {revision:5,state:{folder:first.folder,progress:{[first.folder]:{base:'a deleted track',time:1}}}}
    ]){
        assert.equal(context.restore(remote),false);
        assert.equal(context.revision,4);
        assert.equal(context.dirty,true);
        assert.equal(context.pendingGroups.size,1);
        assert.equal(clock.cleared,false);
        assert.equal(clock.blocked,true);
    }
});

test('removed tracks do not block valid favorites or completions; transient failures retain the queue',async()=>{
    const db=database(),track=groups[0].tracks[0].id;
    const invalid='9999',round='1'.repeat(32),record=(starred)=>({starred});
    const ctx=vm.createContext({
        pendingFavorites:new Map([[invalid,record(true)],[track,record(true)]]),
        pendingCompletions:new Map([['2'.repeat(32),{id:invalid,generation:'0'}],[round,{id:track,generation:'0'}]]),
        favorites:new Set(),favoriteGenerations:new Map(),listenCounts:{},validGeneration:()=>true,rememberFavorites(){},paintFavorite(){},
        async favoriteRequest(options){
            const [status,data]=await api(db,'/api/favorites',options.method||'GET',options.body&&JSON.parse(options.body));
            return {status,ok:status===200,json:async()=>data};
        }
    });
    vm.runInContext(section('async function exchangeFavorites(', 'function setFavorites('),ctx);
    await ctx.exchangeFavorites();
    assert.equal(ctx.pendingFavorites.size,0);
    assert.equal(ctx.pendingCompletions.size,0);
    assert.deepEqual([...ctx.favorites],[track]);
    assert.ok(db.sqlite.prepare('SELECT 1 FROM listen_completions WHERE track_id=? AND round_id=?').get(track,round));
    ctx.pendingFavorites.set(track,record(false));
    ctx.favoriteRequest=async()=>({status:503,ok:false});
    await ctx.exchangeFavorites();
    assert.equal(ctx.pendingFavorites.size,1);
});

test('a completed position saves at zero and a legacy end marker starts a new eligible round',()=>{
    const g=groups[0],t=g.tracks[0],progress={[g.folder]:mark(g,60)};
    const total={};
    const ctx=vm.createContext({gi:0,index:0,groups:[g],tracks:g.tracks,progress,resume:60,audio:{duration:60,currentTime:60,ended:true,paused:true},
        speed:{value:'1'},continuous:{checked:true},$(){return total},seek:{},clock:String,sync(){},
        localStorage:{setItem(){}},revision:1,dirty:false,pendingGroups:new Map(),cloudProgress:{},pendingFavorites:new Map(),favoriteGenerations:new Map(),favoriteGenerationsReady:true,validGeneration:()=>true,crypto});
    vm.runInContext("let listenRound='a'.repeat(32),listenGeneration='0',startRoundAtZero=false,expectedResume=null;"+
      section('const validRound=', 'audio.addEventListener("play",startListenRound);')+
      section('function save(', 'function restore(')+section('function metadata(', 'function state('),ctx);
    const snapshot=ctx.save();
    assert.equal(snapshot.progress[g.folder].time,0);
    assert.equal(snapshot.progress[g.folder].round,undefined);
    ctx.audio.ended=false;ctx.audio.currentTime=0;
    ctx.metadata();
    assert.equal(ctx.resume,0);
    vm.runInContext("startListenRound(); if (!validRound(listenRound)) throw Error('Fresh play did not count');",ctx);
});

test('offline progress for A is rebased and retried after another device advances B',async()=>{
    const [A,B]=groups;
    const baseline={[A.folder]:mark(A,10),[B.folder]:mark(B,15)};
    const localProgress={...baseline,[A.folder]:mark(A,120)};
    const remoteProgress={...baseline,[B.folder]:mark(B,65)};
    const remote={revision:2,state:{folder:B.folder,progress:remoteProgress,rate:1,continuous:true}};
    const writes=[];
    let done;
    const ack=new Promise(resolve=>{done=resolve});
    const ctx=vm.createContext({
        groups,gi:0,groupByFolder:new Map(groups.map(x=>[x.folder,x])),progress:localProgress,cloudProgress:baseline,
        catalogVersion:version,revision:1,dirty:true,busy:false,progressBlocked:false,seekTimer:null,
        pendingGroups:new Map([[A.folder,Symbol()]]),pendingSettings:new Map(),cloud:{},clearTimeout(){},applySharedSettings(){},
        save(){return {folder:A.folder,progress:localProgress,rate:1,continuous:true}},
        blockProgress(){throw Error('Catalog should be compatible')},
        async requestProgress(payload){
            writes.push(payload);
            if(writes.length===1)return {...remote,conflict:true};
            done();
            return {revision:3};
        }
    });
    vm.runInContext(section('function sameProgressMark(', 'async function requestProgress(')+
        section('function restore(', 'function publish('),ctx);
    await ctx.exchange();
    await ack;
    await new Promise(resolve=>setImmediate(resolve));
    assert.equal(writes.length,2);
    assert.equal(writes[0].revision,1);
    assert.equal(writes[1].revision,2);
    assert.deepEqual(Object.keys(writes[1].state.progress),[A.folder]);
    assert.equal(writes[1].state.progress[A.folder].time,120);
    assert.equal(localProgress[B.folder].time,65);
    assert.equal(ctx.pendingGroups.size,0);
    assert.equal(ctx.dirty,false);

    // Startup uses this same merge: overlapping edits keep the cloud mark even if smaller.
    const pending=new Map([[A.folder,Symbol()],[B.folder,Symbol()]]);
    const restored=ctx.mergeProgress(baseline,{[A.folder]:mark(A,120),[B.folder]:mark(B,400)},remoteProgress,pending);
    assert.equal(restored[A.folder].time,120);
    assert.equal(restored[B.folder].time,65);
    assert.deepEqual([...pending.keys()],[A.folder]);
});

test('reset ignores late completions from the old generation and three new rounds re-star',async()=>{
    const db=database(),id=groups[0].tracks[0].id, reset='f'.repeat(32);
    const favorite=(method,input)=>api(db,'/api/favorites',method,input);
    const listen=(n,generation)=>favorite('POST',{id,round:n.toString(16).padStart(32,'0'),generation});
    await listen(6,'0');
    assert.deepEqual((await favorite('GET'))[1].counts,{[id]:1});
    await favorite('PUT',{id,starred:true});
    await favorite('PUT',{id,starred:false,reset});
    assert.equal((await favorite('GET'))[1].generations[id],reset);
    assert.deepEqual((await favorite('GET'))[1].counts,{});
    await listen(1,'0');await listen(2,undefined);
    await listen(3,reset);
    assert.deepEqual((await favorite('GET'))[1].ids,[]);
    assert.deepEqual((await favorite('GET'))[1].counts,{[id]:1});
    assert.equal(db.sqlite.prepare('SELECT COUNT(*) AS n FROM listen_completions').get().n,2);
    await listen(4,reset);await listen(5,reset);
    assert.deepEqual((await favorite('GET'))[1].ids,[id]);
    await favorite('PUT',{id,starred:false,reset}); // Retried reset must not delete the new favorite.
    assert.deepEqual((await favorite('GET'))[1].ids,[id]);
});

test('a click during GET gets an immediate trailing PUT, not a retry loop on network failure',async()=>{
    let releaseGet;
    const firstGet=new Promise(resolve=>{releaseGet=resolve});
    const calls=[];
    const ctx=vm.createContext({location:{protocol:'https:'},favoriteSyncJob:null,favoriteMutation:0,
        pendingFavorites:new Map(),pendingCompletions:new Map(),favorites:new Set(),favoriteGenerations:new Map(),listenCounts:{},
        validGeneration:x=>x==='0'||/^[0-9a-f]{32}$/.test(x),favoriteSnapshotConfirmed:false,
        rememberFavorites(){},paintFavorite(){},crypto,
        async favoriteRequest(o){
            const type=o.method||'GET';calls.push(type);
            if(calls.length===1)await firstGet;
            if(calls.length===4)return {ok:false,status:503};
            return {ok:true,json:async()=>({ids:[],generations:{}})};
        }
    });
    vm.runInContext(section('function syncFavorites(', 'function favoriteRequest(')+section('async function exchangeFavorites(', 'window.addEventListener("online",syncFavorites);'),ctx);
    const read=ctx.syncFavorites();
    ctx.setFavorites(['0001'],true);
    releaseGet();
    await read;
    assert.deepEqual(calls,['GET','PUT','GET']);
    assert.equal(ctx.pendingFavorites.size,0);
    ctx.setFavorites(['0001'],false);
    await ctx.syncFavorites();
    assert.deepEqual(calls,['GET','PUT','GET','PUT']);
    assert.equal(ctx.pendingFavorites.size,1);
});

test('a different next track starts without waiting for a stalled favorites request',async()=>{
    const interrupted=[];
    const ctx=vm.createContext({
        audio:{ended:true,addEventListener(name,fn){this[name]=fn}},
        generation:1,gi:0,index:0,groups,continuous:{checked:true},
        finishedRound:'active', pendingCompletions:new Map([['active',{}]]),
        finishListenRound(){return 'active'},queueGroup(){},save(){},
        syncFavorites(){return new Promise(()=>{})},
        nextUnstarred(){return [0,1]},
        choose(...args){interrupted.push(args)},
        navigator:{onLine:true},isFavorite(){return false}
    });
    vm.runInContext(section("audio.addEventListener('ended',async event=>{","const pickers=["),ctx);
    const ending=ctx.audio.ended; // The fake event listener stores its callback by name.
    ctx.audio.ended=true;
    const done=ending({stopImmediatePropagation(){}});
    assert.deepEqual(interrupted,[[0,1]]);
    await done;
});

test('unknown generation cannot create a round; first start uses the loaded reset token',()=>{
    const first=groups[0].tracks[0],gen='c'.repeat(32);
    const ctx=vm.createContext({audio:{seeking:false,currentTime:0},tracks:[first],index:0,
        startRoundAtZero:true,listenRound:null,listenGeneration:"0",
        pendingFavorites:new Map(),favoriteGenerations:new Map(),favoriteGenerationsReady:false,crypto});
    vm.runInContext(section('function startListenRound(){','function spoilListenRound(){'),ctx);
    ctx.startListenRound();
    assert.equal(ctx.listenRound,null);
    assert.equal(ctx.startRoundAtZero,true);
    ctx.favoriteGenerations.set(first.id,gen);
    ctx.favoriteGenerationsReady=true;
    ctx.startListenRound();
    assert.match(ctx.listenRound,/^[0-9a-f]{32}$/);
    assert.equal(ctx.listenGeneration,gen);
    assert.match(html,/await waitForInitialFavorites\(launchFavorites\)[\s\S]+disabled=false/);
});

test('ordinary or legacy progress writes never overwrite independently changed cloud settings',async()=>{
    const db=database(),A=groups[0],B=groups[1];
    const put=(revision,folder,settings,legacy={})=>api(db,'/api/progress','PUT',{revision,catalog:version,state:{
        folder:folder.folder,progress:{[folder.folder]:mark(folder,12)},settings,...legacy
    }});
    assert.equal((await put(0,B,{rate:1.5,continuous:false}))[0],200);
    const [status,result]=await put(1,A,undefined,{rate:1,continuous:true});
    assert.equal(status,200);
    assert.deepEqual(result.settings,{rate:1.5,continuous:false});
    assert.equal((await put(2,A,{rate:1.25}))[0],200);
    assert.equal((await api(db))[1].state.rate,1.25);
    assert.equal((await api(db))[1].state.continuous,false);

    const opts=[{value:'1',selected:true},{value:'1.5',selected:false}];
    const ctx=vm.createContext({pendingSettings:new Map([['continuous',Symbol()]]),
        continuous:{checked:true},speed:{options:opts,get value(){return opts.find(x=>x.selected).value}},audio:{playbackRate:1}});
    vm.runInContext(section('function applySharedSettings(', 'function restore('),ctx);
    ctx.applySharedSettings({rate:1.5,continuous:false});
    assert.equal(ctx.audio.playbackRate,1.5);
    assert.equal(ctx.continuous.checked,true);
});

test('cross-device resume counts one full listen, auto-stars on the third, and deduplicates retries',async()=>{
    const db=database(),group=groups[0],track=group.tracks[0];
    const id=track.id,reset='f'.repeat(32);
    const favorite=(method,input)=>api(db,'/api/favorites',method,input);
    const count=()=>db.sqlite.prepare('SELECT COUNT(*) AS n FROM listen_completions WHERE track_id=?').get(id).n;
    try {
        assert.equal((await favorite('PUT',{id,starred:true}))[0],200);
        assert.equal((await favorite('PUT',{id,starred:false,reset}))[0],200);
        for(const token of ['1','2']){
            assert.equal((await favorite('POST',{id,round:token.repeat(32),generation:reset}))[0],200);
        }
        assert.equal(count(),2);
        const [favoritesStatus,initial]=await favorite('GET');
        assert.equal(favoritesStatus,200);
        assert.deepEqual(initial.ids,[]);
        assert.equal(initial.generations[id],reset);

        const submissions=[];
        function device(){
            const events=new Map(),elements=new Map();
            const audio={currentTime:0,duration:80,seeking:false,paused:true,ended:false,load(){},
                addEventListener(name,fn){events.set(name,fn)}};
            const ctx=vm.createContext({
                audio,groups:[group],tracks:group.tracks,gi:0,index:0,resume:0,progress:{},generation:0,
                groupByFolder:new Map([[group.folder,group]]),cloudProgress:{},pendingGroups:new Map(),pendingSettings:new Map(),
                revision:0,dirty:false,seekTimer:null,clearTimeout,seek:{},clock:String,speed:{value:'1',options:[]},
                continuous:{checked:true},sync(){},localStorage:{setItem(){}},crypto,document:{},trackRows:{children:[]},
                $(name){if(!elements.has(name))elements.set(name,{});return elements.get(name)},
                showTrackHeading(){},transcript(){},paintFavorite(){},renderList(){},url(){return './test.mp3'},
                blockProgress(){throw Error('Incompatible progress')},
                favorites:new Set(initial.ids),favoriteGenerations:new Map(Object.entries(initial.generations)),
                favoriteGenerationsReady:true,pendingFavorites:new Map(),pendingCompletions:new Map(),
                favoriteMutation:0,rememberFavorites(){},listenCounts:{},validatedListenCounts:x=>x,
                async favoriteRequest(options){
                    const method=options.method||'GET',input=options.body&&JSON.parse(options.body);
                    if(method==='POST')submissions.push(input);
                    const [status,data]=await favorite(method,input);
                    return {status,ok:status===200,json:async()=>data};
                }
            });
            for(const source of [
                section('function sameProgressMark(', 'async function requestProgress('),
                section('function position(', 'let [index,resume]'),
                section('let listenRound=', 'function queueGroup('),
                section('const validGeneration=', 'let favorites='),
                section('async function exchangeFavorites(', 'function setFavorites('),
                section('function display(', 'function start('),
                section('function metadata(', 'function state(')
            ])vm.runInContext(source,ctx);
            return {ctx,audio,emit:name=>events.get(name)()};
        }

        const a=device();
        a.ctx.display(0);
        a.audio.paused=false;
        a.emit('play');
        a.audio.currentTime=40;
        a.audio.paused=true;
        const snapshot=a.ctx.save(),mark=snapshot.progress[group.folder];
        assert.equal(mark.time,40);
        assert.match(mark.round,/^[0-9a-f]{32}$/);
        assert.equal(mark.listenGeneration,reset);
        assert.equal((await api(db,'/api/progress','PUT',{revision:0,catalog:version,state:snapshot}))[0],200);
        assert.equal(count(),2,'pausing halfway must not count');

        const [progressStatus,remote]=await api(db);
        assert.equal(progressStatus,200);
        const b=device();
        assert.equal(b.ctx.restore(remote),true);
        b.ctx.metadata();
        assert.equal(b.audio.currentTime,40);
        b.emit('seeking'); // Applying the synchronized position is not a user skip.
        b.emit('seeked');
        b.audio.paused=false;
        b.emit('play');
        b.audio.currentTime=80;
        b.audio.ended=true;
        assert.equal(b.ctx.finishListenRound(),mark.round);
        await b.ctx.exchangeFavorites();
        assert.deepEqual(submissions,[{id,round:mark.round,generation:reset}]);
        assert.equal(b.ctx.pendingCompletions.size,0);
        assert.equal(count(),3);
        assert.deepEqual([...b.ctx.favorites],[id]);

        assert.equal((await favorite('POST',submissions[0]))[0],200);
        assert.equal(count(),3,'replaying a completion must be idempotent');
        assert.deepEqual((await favorite('GET'))[1].ids,[id]);
    } finally {
        db.sqlite.close();
    }
});

function wakeHarness(userAgent,request){
    const notice={hidden:true,textContent:''};
    const document=Object.assign(new EventTarget(),{visibilityState:'visible'});
    const window=new EventTarget(),timers=new Map();
    let sequence=0,now=0;
    const ctx=vm.createContext({document,window,performance:{now:()=>now},navigator:{userAgent,wakeLock:request?{request}:undefined},
        $:()=>notice,setTimeout(fn){timers.set(++sequence,fn);return sequence},clearTimeout(id){timers.delete(id)}});
    vm.runInContext(section('// Keep the screen awake','function majorIndex('),ctx);
    return {notice,timers,document,window,advance(ms){now+=ms},interact(){
        const click=new Event('click');
        Object.defineProperty(click,'isTrusted',{value:true});
        document.dispatchEvent(click);
    },tick(){
        const [id,fn]=timers.entries().next().value;
        timers.delete(id);
        fn();
        return new Promise(resolve=>setImmediate(resolve));
    }};
}
function fakeWakeLock(){
    return Object.assign(new EventTarget(),{released:false,async release(){
        this.released=true;
        this.dispatchEvent(new Event('release'));
    }});
}
test('iPhone wake lock retries twice after a foreground release and only reports failure when exhausted',async()=>{
    const lock=fakeWakeLock();
    let requests=0;
    const setup=wakeHarness('Mobile iPhone',async type=>{
        assert.equal(type,'screen');
        if(++requests===1)return lock;
        if(requests<=3)throw Object.assign(new Error(),{name:'NotAllowedError'});
        return fakeWakeLock();
    });
    setup.interact();
    await new Promise(resolve=>setImmediate(resolve));
    await lock.release();
    assert.equal(setup.timers.size,1);
    assert.equal(setup.notice.hidden,true);
    await setup.tick();
    assert.equal(setup.notice.hidden,true);
    await setup.tick();
    assert.equal(requests,3);
    assert.equal(setup.timers.size,0);
    assert.match(setup.notice.textContent,/released/);
    setup.interact();
    await new Promise(resolve=>setImmediate(resolve));
    assert.equal(requests,4);
    assert.equal(setup.notice.hidden,true);
});
test('wake lock reports denial or lack of support on iPhone and never requests on desktop',async()=>{
    let calls=0;
    const deny=async()=>{calls++;throw Object.assign(new Error(),{name:'NotAllowedError'})};
    const desktop=wakeHarness('Windows NT',deny);
    const unsupported=wakeHarness('iPhone',undefined);
    desktop.interact();
    assert.equal(desktop.notice.hidden,true);
    assert.equal(unsupported.notice.hidden,true);
    unsupported.interact();
    assert.match(unsupported.notice.textContent,/not available/);
    assert.equal(calls,0);
    const phone=wakeHarness('iPhone',deny);
    phone.interact();
    await new Promise(resolve=>setImmediate(resolve));
    await phone.tick();
    await phone.tick();
    assert.equal(calls,3);
    assert.match(phone.notice.textContent,/denied/);
});
test('leaving the player cancels scheduled wake retries and ignores a stale foreground request',async()=>{
    let requests=0,resolveOld;
    const old=fakeWakeLock(),latest=fakeWakeLock();
    const setup=wakeHarness('iPhone',()=>{
        if(++requests===1)return new Promise(resolve=>{resolveOld=resolve});
        return Promise.resolve(latest);
    });
    setup.interact();
    setup.window.dispatchEvent(new Event('pagehide'));
    setup.window.dispatchEvent(new Event('pageshow'));
    resolveOld(old);
    await new Promise(resolve=>setImmediate(resolve));
    assert.equal(old.released,true);
    assert.equal(latest.released,false);
    assert.equal(requests,2);
    await latest.release();
    assert.equal(setup.timers.size,1);
    setup.document.visibilityState='hidden';
    setup.document.dispatchEvent(new Event('visibilitychange'));
    assert.equal(setup.timers.size,0);
    assert.equal(setup.notice.hidden,true);
});

test('a sustained iPhone wake lock restores its retry allowance, but a brief recovery does not',async()=>{
    for(const [elapsed,expectedRetries] of [[100,0],[30000,1]]){
        const locks=[];
        const setup=wakeHarness('iPhone',async()=>{
            const held=fakeWakeLock();
            locks.push(held);
            return held;
        });
        setup.interact();
        await new Promise(resolve=>setImmediate(resolve));
        await locks[0].release();
        await setup.tick();
        await locks[1].release();
        await setup.tick();
        assert.equal(locks.length,3);
        setup.advance(elapsed);
        await locks[2].release();
        assert.equal(setup.timers.size,expectedRetries);
        assert.equal(setup.notice.hidden,expectedRetries>0);
        if(expectedRetries){
            await setup.tick();
            assert.equal(locks.length,4);
        }
    }
});

test('iPhone does not request wake lock until the first real page interaction',async()=>{
    let calls=0;
    const setup=wakeHarness('iPhone',async()=>{calls++;return fakeWakeLock()});
    setup.window.dispatchEvent(new Event('pageshow'));
    setup.document.visibilityState='hidden';
    setup.document.dispatchEvent(new Event('visibilitychange'));
    setup.document.visibilityState='visible';
    setup.document.dispatchEvent(new Event('visibilitychange'));
    setup.document.dispatchEvent(new Event('click')); // A programmatic click is not a user gesture.
    await new Promise(resolve=>setImmediate(resolve));
    assert.equal(calls,0);
    assert.equal(setup.notice.hidden,true);
    assert.equal(setup.timers.size,0);
    setup.interact();
    assert.equal(calls,1,'the request must start inside the click handler');
    await new Promise(resolve=>setImmediate(resolve));
    assert.equal(setup.notice.hidden,true);
});
