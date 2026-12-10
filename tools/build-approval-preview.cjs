/* Isolated approval build. Shares the catalogue, editorial data, review sources,
   logo symbols and variant engine with the storefront; never writes NN-*.html. */
const fs = require('node:fs');
const path = require('node:path');
const root = path.resolve(__dirname, '..');
const source = path.join(root, '_src/approval-preview');
const out = path.join(root, 'approval-preview');
const read = p => fs.readFileSync(path.join(root, p), 'utf8');
const json = p => JSON.parse(read(p));
const catalogue = json('_src/data/products.json');
const products = catalogue.products.filter(p => ['clubs','wedges','putters','hybrid','polos','hats'].includes(p.collection));
const copy = Object.fromEntries(products.map(p => [p.id, json('_src/data/copy/'+p.id+'.json')]));
const reviews = json('_src/data/reviews/lgw01-gold.json');
const data = JSON.stringify({products,copy,reviews,sourceDate:catalogue._pulled}).replace(/</g,'\\u003c');
const shell = read('_src/approval-preview/shell.html');
const css = read('_src/approval-preview/style.css')+'\n'+read('_src/approval-preview/direction.css');
const js = read('_src/variants.js')+'\n'+read('_src/approval-preview/model.js')+'\n'+read('_src/approval-preview/app.js');
fs.mkdirSync(out,{recursive:true});
for (const [page,title] of [['index','Lucky Golf | A little louder'],['carver','Carver 01 | Lucky Golf'],['polos','Polos | Lucky Golf']]) {
  const replacements={title,page,css,js,data,symbols:read('_src-logo-symbols.svg'),content:read('_src/approval-preview/'+page+'.html')};
  const html=shell.replace(/\[\[([a-z]+)\]\]/g,(_,key)=>replacements[key]);
  fs.writeFileSync(path.join(out,page+'.html'),html);
}
console.log('Built approval-preview/index.html, carver.html and polos.html');
