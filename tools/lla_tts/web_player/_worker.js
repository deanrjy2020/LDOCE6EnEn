// One public playback record. No account, token or device identifiers.
function reply(data,status=200){
    return Response.json(data,{status,headers:{'Cache-Control':'no-store'}});
}

async function read(db){
    const sql='SELECT revision, payload FROM playback WHERE id=1';
    let row;
    try {
        row=await db.prepare(sql).first();
    } catch(error){
        if(!String(error).includes('no such table'))throw error;
        await db.prepare('CREATE TABLE IF NOT EXISTS playback (id INTEGER PRIMARY KEY CHECK(id=1), revision INTEGER NOT NULL, payload TEXT NOT NULL)').run();
        row=await db.prepare(sql).first();
    }
    return row?{revision:row.revision,state:JSON.parse(row.payload)}:{revision:0,state:null};
}

async function progressCatalog(env,url){
    const response=await env.ASSETS.fetch(new URL('/playlist.json',url).href);
    if(!response.ok)throw Error('Playlist unavailable');
    const text=await response.text();
    const hash=await crypto.subtle.digest('SHA-256',new TextEncoder().encode(text));
    return {groups:JSON.parse(text).groups,version:Array.from(new Uint8Array(hash),n=>n.toString(16).padStart(2,'0')).join('')};
}

function playbackForCatalog(remote,catalog){
    const s=remote.state;
    if(!s)return {...remote,catalog:catalog.version};
    const marks=Object.create(null);
    for(const group of catalog.groups){
        const mark=s.progress?.[group.folder];
        if(mark&&group.tracks.some(t=>t.base===mark.base))marks[group.folder]=mark;
    }
    const folder=marks[s.folder]?s.folder:Object.keys(marks)[0];
    return {revision:remote.revision,catalog:catalog.version,state:folder?{...s,folder,progress:marks}:null};
}

function validate(state,groups){
    if(!state || !state.progress || typeof state.progress!=='object')return null;
    const settings=state.settings===undefined?{}:state.settings;
    if(!settings||typeof settings!=='object'||Array.isArray(settings) ||
        Object.keys(settings).some(k=>k!=='rate'&&k!=='continuous') ||
        ('rate' in settings && ![0.5,0.75,1,1.25,1.5,1.75,2].includes(settings.rate)) ||
        ('continuous' in settings && typeof settings.continuous!=='boolean'))return null;
    const progress=Object.create(null);
    for(const [folder,mark] of Object.entries(state.progress)){
        const group=groups.find(g=>g.folder===folder);
        if(!group || !mark || !group.tracks.some(t=>t.base===mark.base) ||
            !Number.isFinite(mark.time) || mark.time<0 || mark.time>86400)return null;
        progress[folder]={base:mark.base,time:mark.time};
        if(typeof mark.round==="string" && /^[0-9a-f]{32}$/.test(mark.round)){
            progress[folder].round=mark.round;
            if(typeof mark.listenGeneration==="string"&&/^[0-9a-f]{32}$/.test(mark.listenGeneration))progress[folder].listenGeneration=mark.listenGeneration;
        }
    }
    if(typeof state.folder!=='string' || !progress[state.folder])return null;
    return {folder:state.folder,progress,settings};
}

const listenSchemas=new WeakMap();
function ensureListenSchema(db){
    if(!listenSchemas.has(db)){
        listenSchemas.set(db,initializeListenSchema(db).catch(error=>{
            listenSchemas.delete(db);
            throw error;
        }));
    }
    return listenSchemas.get(db);
}

async function initializeListenSchema(db){
    // Retain completion IDs for deduplication, but count only listens after the latest reset.
    await db.batch([
        db.prepare("CREATE TABLE IF NOT EXISTS listen_completions (track_id TEXT NOT NULL, round_id TEXT NOT NULL, PRIMARY KEY(track_id, round_id))"),
        db.prepare("CREATE TABLE IF NOT EXISTS listen_resets (track_id TEXT NOT NULL, reset_id TEXT NOT NULL, previous_total INTEGER NOT NULL, PRIMARY KEY(track_id, reset_id))")
    ]);
    await db.batch([
        db.prepare("DROP TRIGGER IF EXISTS favorite_on_third_completion"),
        db.prepare("CREATE TRIGGER IF NOT EXISTS favorite_on_third_since_reset AFTER INSERT ON listen_completions WHEN (SELECT COUNT(*) FROM listen_completions WHERE track_id=NEW.track_id)-COALESCE((SELECT MAX(previous_total) FROM listen_resets WHERE track_id=NEW.track_id),0)=3 BEGIN INSERT OR IGNORE INTO favorites (track_id) VALUES (NEW.track_id); END"),
        db.prepare("CREATE TRIGGER IF NOT EXISTS unstar_on_reset AFTER INSERT ON listen_resets BEGIN DELETE FROM favorites WHERE track_id=NEW.track_id; END")
    ]);
}

async function favorites(request,env,url){
    if(!["GET","PUT","POST"].includes(request.method))return reply({error:"Method not allowed"},405);
    let input,ids;
    if(request.method!=="GET"){
        if(request.headers.get("Content-Type")!=="application/json")return reply({error:"Expected JSON"},415);
        const length=Number(request.headers.get("Content-Length"));
        if(!length || length>2048)return reply({error:"Invalid size"},413);
        input=await request.json().catch(()=>null);
        ids=request.method==="PUT"&&Array.isArray(input?.ids)?input.ids:[input?.id];
        if(!ids.length || ids.length>100 || ids.some(id=>typeof id!=="string" || !/^[0-9]{1,8}$/.test(id)) ||
            (request.method==="PUT"?(typeof input?.starred!=="boolean" || (input.reset!==undefined && (typeof input.reset!=="string" || !/^[0-9a-f]{32}$/.test(input.reset)))):typeof input?.round!=="string" || !/^[0-9a-f]{32}$/.test(input.round))){
            return reply({error:"Invalid favorite"},400);
        }
        ids=[...new Set(ids)];
        if(request.method==="POST"&&input.generation!==undefined&&
            (typeof input.generation!=="string"||!(/^(0|[0-9a-f]{32})$/.test(input.generation))))return reply({error:"Invalid listening generation"},400);
        const catalog=await env.ASSETS.fetch(new URL("/playlist.json",url).href);
        const {groups}=await catalog.json();
        const known=new Set(groups.flatMap(g=>g.tracks.map(t=>String(t.id))));
        const unknownIds=ids.filter(id=>!known.has(id));
        if(unknownIds.length)return reply({error:"Unknown track",code:"unknown_track",unknownIds},400);
    }
    await env.DB.prepare("CREATE TABLE IF NOT EXISTS favorites (track_id TEXT PRIMARY KEY)").run();
    if(request.method==="GET"){
        await ensureListenSchema(env.DB);
        // Read stars, reset generations and counts from the same snapshot.
        const {results}=await env.DB.prepare(`
            WITH latest_resets AS (
                SELECT r.track_id,r.reset_id,r.previous_total FROM listen_resets r
                JOIN (SELECT MAX(rowid) AS latest FROM listen_resets GROUP BY track_id) t ON r.rowid=t.latest
            )
            SELECT 'star' AS kind,track_id,NULL AS value FROM favorites
            UNION ALL SELECT 'reset',track_id,reset_id FROM latest_resets
            UNION ALL
            SELECT 'count',c.track_id,COUNT(*)-COALESCE(r.previous_total,0)
            FROM listen_completions c LEFT JOIN latest_resets r ON r.track_id=c.track_id
            GROUP BY c.track_id,r.previous_total
            HAVING COUNT(*)>COALESCE(r.previous_total,0)
            ORDER BY track_id
        `).all();
        const ids=[],generations={},counts={};
        for(const {kind,track_id,value} of results){
            if(kind==="star")ids.push(track_id);
            else if(kind==="reset")generations[track_id]=value;
            else counts[track_id]=value;
        }
        return reply({ids,generations,counts});
    }
    if(request.method==="POST"){
        await ensureListenSchema(env.DB);
        // Check the latest reset in the same statement as the insert so concurrent resets are safe.
        await env.DB.prepare("INSERT OR IGNORE INTO listen_completions (track_id, round_id) SELECT ?,? WHERE COALESCE((SELECT reset_id FROM listen_resets WHERE track_id=? ORDER BY rowid DESC LIMIT 1),'0')=?")
            .bind(input.id,input.round,input.id,input.generation??"0").run();
        return reply({id:input.id,round:input.round});
    }
    const writes=[];
    const tracks=JSON.stringify(ids);
    if(!input.starred || input.reset){
        await ensureListenSchema(env.DB);
        const reset=input.reset||crypto.randomUUID().replace(/-/g,"");
        writes.push(env.DB.prepare("INSERT OR IGNORE INTO listen_resets (track_id,reset_id,previous_total) SELECT value,?,(SELECT COUNT(*) FROM listen_completions WHERE track_id=j.value) FROM json_each(?) AS j").bind(reset,tracks));
    }
    if(input.starred)writes.push(env.DB.prepare("INSERT OR IGNORE INTO favorites (track_id) SELECT value FROM json_each(?)").bind(tracks));
    if(writes.length===1)await writes[0].run();
    else await env.DB.batch(writes);
    return reply(Array.isArray(input.ids)?{ids,starred:input.starred}:{id:input.id,starred:input.starred});
}

// Keep the existing playlist URLs; use the old Pages assets as a migration fallback.
function mediaKey(pathname){
    let parts;
    try{parts=pathname.slice(1).split("/").map(decodeURIComponent)}catch{return null}
    if(parts.length!==2 || parts.some(s=>!s || s==="." || s===".." || /[/\\\x00-\x1f\x7f]/.test(s)))return null;
    if(!/\.(mp3|lrc)$/i.test(parts[1]))return null;
    return parts.join("/");
}

function mediaRange(header,size){
    const match=/^bytes=(\d*)-(\d*)$/i.exec(header);
    if(!match || (!match[1]&&!match[2]))return null; // Unrecognized or multi-range requests use the full object.
    if(!size)return false;
    if(!match[1]){
        const suffix=Number(match[2]);
        if(!suffix)return false;
        const length=Math.min(suffix,size);
        return {offset:size-length,length};
    }
    const offset=Number(match[1]);
    const end=match[2]?Math.min(Number(match[2]),size-1):size-1;
    if(offset>=size || end<offset)return false;
    return {offset,length:end-offset+1};
}

function nestedMediaKey(key){
    const match=/^(\d{4})-(\d{4})\//.exec(key);
    if(!match)return null;
    const start=Number(match[1]),end=Number(match[2]),last=4953;
    if(start<1 || start>last || (start-1)%10!==0 || end!==Math.min(start+9,last))return null;
    const first=Math.floor((start-1)/100)*100+1;
    const padded=n=>String(n).padStart(4,"0");
    return padded(first)+"-"+padded(Math.min(first+99,last))+"/"+key;
}

async function fromMediaBucket(request,env,url){
    const key=mediaKey(url.pathname);
    if(!env.MEDIA || !key || !["GET","HEAD"].includes(request.method))return null;
    const nested=nestedMediaKey(key);
    if(nested){
        const response=await readMediaObject(request,env.MEDIA,nested);
        if(response){
            response.headers.set("X-LLA-Media-Layout","nested");
            return response;
        }
    }
    return readMediaObject(request,env.MEDIA,key);
}

async function readMediaObject(request,bucket,key){
    const requestedRange=request.method==="GET"?request.headers.get("Range"):null;
    const head=request.method==="HEAD" || requestedRange?await bucket.head(key):null;
    if((requestedRange || request.method==="HEAD")&&!head)return null;
    const ifRange=request.headers.get("If-Range");
    const range=requestedRange && (!ifRange || ifRange===head.httpEtag)?mediaRange(requestedRange,head.size):null;
    if(range===false)return new Response(null,{status:416,headers:{"Content-Range":"bytes */"+head.size,"Accept-Ranges":"bytes"}});
    const obj=request.method==="HEAD"?head:await bucket.get(key,range?{range,onlyIf:{etagMatches:head.etag}}:undefined);
    if(!obj)return null;
    // If this object was replaced between HEAD and GET, fetch the new version in full.
    if(request.method==="GET" && !("body" in obj)){
        const full=await bucket.get(key);
        return full?mediaReply(full,key,null,false):null;
    }
    return mediaReply(obj,key,range,request.method==="HEAD");
}

function mediaReply(obj,key,range,head){
    const headers=new Headers({
        "Content-Type":/\.mp3$/i.test(key)?"audio/mpeg":"text/plain; charset=utf-8",
        "Content-Length":String(range?range.length:obj.size),
        "Accept-Ranges":"bytes",
        "ETag":obj.httpEtag,
        "Cache-Control":"no-cache"
    });
    if(range)headers.set("Content-Range","bytes "+range.offset+"-"+(range.offset+range.length-1)+"/"+obj.size);
    return new Response(head?null:obj.body,{status:range?206:200,headers});
}

export default {
    async fetch(request,env){
        const url=new URL(request.url);
        if(url.pathname!=='/api/progress' && url.pathname!=='/api/favorites'){
            const media=await fromMediaBucket(request,env,url);
            return media||env.ASSETS.fetch(request);
        }
        if(!env.DB)return reply({error:'Missing DB binding'},503);
        try {
            if(url.pathname==='/api/favorites')return await favorites(request,env,url);
            if(request.method==='GET')return reply(playbackForCatalog(await read(env.DB),await progressCatalog(env,url)));
            if(request.method!=='PUT')return reply({error:'Method not allowed'},405);
            if(request.headers.get('Content-Type')!=='application/json')return reply({error:'Expected JSON'},415);
            const length=Number(request.headers.get('Content-Length'));
            if(!length || length>49152)return reply({error:'Invalid size'},413);
            const input=await request.json().catch(()=>null);
            if(!Number.isSafeInteger(input?.revision) || input.revision<0)return reply({error:'Invalid revision'},400);
            const catalog=await progressCatalog(env,url);
            if(input.catalog!==catalog.version)return reply({error:'Playlist changed; please refresh',code:'playlist_changed'},412);
            const state=validate(input.state,catalog.groups);
            if(!state || Object.keys(state.progress).length>12)return reply({error:'Invalid progress'},400);
            const existing=await read(env.DB);
            if(existing.revision!==input.revision)return reply(playbackForCatalog(existing,catalog),409);
            // Only replace marks named in this patch; other groups stay intact, even if temporarily unlisted.
            // Legacy clients sent these values on every progress write. Only explicit setting changes apply.
            const settings={rate:state.settings.rate??existing.state?.rate??1,
                continuous:state.settings.continuous??existing.state?.continuous??true};
            const payload=JSON.stringify({folder:state.folder,progress:{...existing.state?.progress,...state.progress},...settings});
            const updated=input.revision===0
                ? await env.DB.prepare('INSERT OR IGNORE INTO playback VALUES (1,1,?) RETURNING revision').bind(payload).first()
                : await env.DB.prepare('UPDATE playback SET revision=revision+1,payload=? WHERE id=1 AND revision=? RETURNING revision').bind(payload,input.revision).first();
            if(!updated)return reply(playbackForCatalog(await read(env.DB),catalog),409);
            return reply({revision:updated.revision,catalog:catalog.version,settings});
        } catch(error){
            console.error('Playback sync unavailable',error.message);
            return reply({error:'Sync unavailable'},503);
        }
    }
};
