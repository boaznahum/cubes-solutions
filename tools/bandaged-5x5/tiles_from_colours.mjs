// Do the colours alone show where the 16 long tiles of a scrambled bandaged 5x5 lie? For the cube entered by hand in the app (#188). 3000 scrambles; 0 not found = yes.
//   node tools/bandaged-5x5/tiles_from_colours.mjs
import { Cube, CELLS, FACES, pieceOf, kind, PLACE } from '../../apps/bandaged-5x5-step2/src/cube.js';
const COL={F:'B',R:'R',B:'G',L:'O',U:'Y',D:'W'}, S=Object.fromEntries(CELLS.map(id=>[id,COL[id[0]]]));
const T=[...'FRBL'].flatMap(f=>['1','2','3','4','5'].map(c=>[`${f}1${c}`,`${f}2${c}`]));
// corner tiles once: a tile is two pieces
const seen=new Set(), tiles=T.filter(t=>{const k=t.map(x=>pieceOf(x).slice().sort().join()).sort().join('|'); if(seen.has(k))return false; seen.add(k); return true;});
console.log('tiles',tiles.length);
const lay=c=>Object.entries(c.long()).map(p=>p.join()).sort().join(' ');
const M=[...'UDFBRL'].flatMap(f=>[f,f+'w',f.toLowerCase()].flatMap(m=>[m,m+"'",m+'2']));
let clash=0,n=0; 
const near=(a,b)=>a[0]===b[0]&&Math.abs(a[1]-b[1])+Math.abs(a[2]-b[2])===1;
const homes=new Map(); // piece name by colour + chirality -> solved piece
const AX={U:[0,1,0],D:[0,-1,0],F:[0,0,1],B:[0,0,-1],R:[1,0,0],L:[-1,0,0]};
const det=(a,b,c)=>a[0]*(b[1]*c[2]-b[2]*c[1])-a[1]*(b[0]*c[2]-b[2]*c[0])+a[2]*(b[0]*c[1]-b[1]*c[0]);
function name(sq,col){ // ordered so that it is the same in any place
  if(sq.length===3){const o=det(...sq.map(x=>AX[x[0]]))>0?sq:[sq[0],sq[2],sq[1]];const t=o.map(x=>col[x]);return [0,1,2].map(i=>t[i]+t[(i+1)%3]+t[(i+2)%3]).sort()[0];}
  if(kind(sq[0])==='midge')return sq.map(x=>col[x]).sort().join('');
  const d=det(AX[sq[0][0]],AX[sq[1][0]],PLACE[sq[0]])>0;return 'h'+(d?col[sq[0]]+col[sq[1]]:col[sq[1]]+col[sq[0]]);}
const PIECES=[...new Map(CELLS.filter(x=>pieceOf(x).length>1).map(x=>[pieceOf(x).slice().sort().join(),pieceOf(x)])).values()];
for(const p of PIECES){const k=name(p,S);if(homes.has(k))console.log('NOT UNIQUE',k);homes.set(k,p);}
console.log('pieces',homes.size);
function derive(col){const at={};for(const p of PIECES)at[name(p,col)]=p;const L=[];
  for(const [a,b] of tiles){const ka=kind(a),pa=at[name(pieceOf(a),S)];
    if(kind(b)==='x'||kind(b)==='t'){const s=pa.find(x=>col[x]===S[a]);const c=CELLS.filter(y=>kind(y)===kind(b)&&near(s,y));if(c.length!==1)return 'partners '+c.length;L.push([s,c[0]]);}
    else{const pb=at[name(pieceOf(b),S)];for(const x of pa)for(const y of pb)if(near(x,y)&&col[x]===col[y])L.push([x,y]);}
  }return L.flatMap(([a,b])=>[a+','+b,b+','+a]).sort().join(' ');}
let r=1;const rnd=k=>(r=(r*48271)%2147483647)%k;
for(let t=0;t<3000;t++){const c=new Cube(S,tiles);for(let k=0;k<60;){const m=M[rnd(M.length)];if(!c.blocked(m)){c.turn(m);k++;}}
  n++;if(derive(c.colours)!==lay(c)){if(!clash)console.log('first clash',derive(c.colours).slice(0,200),'|',lay(c).slice(0,200));clash++;}}
console.log(n,'scrambles, layout not found from the colours:',clash);
