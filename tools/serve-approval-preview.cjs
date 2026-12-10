const http=require('node:http'),fs=require('node:fs'),path=require('node:path');
const root=path.resolve(__dirname,'..');
const types={'.html':'text/html; charset=utf-8','.webp':'image/webp','.png':'image/png','.svg':'image/svg+xml','.jpg':'image/jpeg','.css':'text/css','.js':'text/javascript'};
http.createServer((req,res)=>{
  if(!['GET','HEAD'].includes(req.method)){res.writeHead(405);return res.end();}
  let url;try{url=decodeURIComponent(new URL(req.url,'http://localhost').pathname);}catch{res.writeHead(400);return res.end();}
  if(url==='/')url='/approval-preview/index.html';
  const file=path.resolve(root,'.'+url);
  if(!file.startsWith(root+path.sep)||!['approval-preview','img'].includes(path.relative(root,file).split(path.sep)[0])){res.writeHead(403);return res.end();}
  fs.readFile(file,(err,body)=>{if(err){res.writeHead(404);return res.end('Not found');}res.writeHead(200,{'Content-Type':types[path.extname(file)]||'application/octet-stream','Cache-Control':'no-store'});res.end(req.method==='HEAD'?undefined:body);});
}).listen(4173,'127.0.0.1',()=>console.log('Lucky preview: http://127.0.0.1:4173/approval-preview/index.html'));
