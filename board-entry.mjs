// Existing a4 bookmarks only forward known board selectors. No automatic navigation.
const ROOT="https://moriyatakashi.github.io/a3/bbs/";
export function boardLinks(input){
 const src=new URL(input),r=new URL(ROOT),w=new URL(ROOT);
 const threads=src.searchParams.getAll("thread"),exports=src.searchParams.getAll("export");
 const thread=threads[0]??"",hash=src.hash;
 const invalidThread=threads.length>1||(thread!==""&&(!/^\d{3}$/.test(thread)||thread==="000"));
 const fixed=["","#board","#composer","#all","#latest","#latest10"];
 const post=/^#p([1-9]\d{0,3})$/.exec(hash);
 const range=/^#range-(\d{1,4})-(\d{1,4})$/.exec(hash);
 const rangeOk=range&&Number(range[1])>=1&&Number(range[1])<=901&&(Number(range[1])-1)%100===0&&Number(range[2])===Number(range[1])+99;
 const validHash=fixed.includes(hash)||(post&&Number(post[1])<=1000)||rangeOk;
 if(invalidThread||!validHash||exports.length>1)return {ok:false,read:ROOT,write:ROOT+"#composer",exportRequested:false};
 if(thread){r.searchParams.set("thread",thread);w.searchParams.set("thread",thread)}
 const exportRequested=exports[0]==="1";if(exportRequested)r.searchParams.set("export","1");
 r.hash=hash;w.hash="#composer";
 return {ok:true,read:r.href,write:w.href,exportRequested};
}
