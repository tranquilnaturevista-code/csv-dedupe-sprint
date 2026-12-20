// One-pass CSV dedupe: exact lines, first occurrence wins.
import{readdirSync,readFileSync,writeFileSync,mkdirSync}from'node:fs';
const inDir=process.env.MAKEFUN_INPUT_DIR??'/input';
const outDir=process.env.MAKEFUN_OUTPUT_DIR??'/output';
mkdirSync(outDir,{recursive:true});
for(const name of readdirSync(inDir)){
 if(!name.endsWith('.in'))continue;
 // latin1: bytes map 1:1 to chars, so rows compare exactly.
 const text=readFileSync(`${inDir}/${name}`,'latin1');
 const seen=new Set(),kept=[]; // header first: printed once
 let start=0;
 while(start<text.length){
  const nl=text.indexOf('\n',start),end=nl<0?text.length:nl;
  const line=text.slice(start,end),size=seen.size;
  seen.add(line); // one Set probe per row; growth = first occurrence
  if(seen.size>size)kept.push(line);
  if(nl<0)break;
  start=nl+1; // final newline ends loop: no trailing empty row
 }
 writeFileSync(`${outDir}/${name.slice(0,-3)}.out`,
  kept.length?kept.join('\n')+'\n':'','latin1');
}
