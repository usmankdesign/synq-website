// Makes src/data/dot-maps.json: countries as rows of dots, for <LocationMap>. Run in a scratch folder after: npm i world-atlas topojson-client d3-geo
// Outlines: Natural Earth (public domain).
import {readFileSync,writeFileSync} from 'fs';import {feature} from 'topojson-client';import {geoContains,geoMercator,geoAlbers,geoPath} from 'd3-geo';
const w=JSON.parse(readFileSync('node_modules/world-atlas/countries-50m.json'));const F=feature(w,w.objects.countries).features;
const get=n=>F.find(f=>f.properties.name===n);
const main=(f,keep)=>f.geometry.type==='Polygon'?f:{type:'Feature',geometry:{type:'MultiPolygon',coordinates:f.geometry.coordinates.filter(keep)}};
const us=main(get('United States of America'),p=>{const[x,y]=p[0][0];return x>-128&&x<-60&&y>23});
const pk=get('Pakistan');
function map(f,proj,cols,city,r){const P=proj.fitWidth(cols-1,f);const [[,y0],[,y1]]=geoPath(P).bounds(f);const rows=Math.ceil(y1-y0)+1;const out=[];const c=P(city);
for(let j=0;j<rows;j++){let s='';for(let i=0;i<cols;i++){const ll=P.invert([i,j+y0+.2]);const inn=geoContains(f,ll);s+=!inn?'.':Math.hypot(i-c[0],j+y0*0+.2-(c[1]-y0))<=r?'#':'o'}out.push(s)}
return{rows:out,city:[+c[0].toFixed(2),+(c[1]-y0).toFixed(2)]}}
const d={us:map(us,geoAlbers(),58,[-74.6,41],1.9),pk:map(pk,geoMercator(),40,[72.9,33.6],1.9)};
writeFileSync('maps.json',JSON.stringify(d));for(const k in d){console.log(k,d[k].city,d[k].rows.length);console.log(d[k].rows.join('\n'))}
