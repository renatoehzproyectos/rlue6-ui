const fs=require("fs"),path=require("path");
const root=process.cwd(),out=path.join(root,"dist");
fs.rmSync(out,{recursive:true,force:true});fs.mkdirSync(out,{recursive:true});
for(const name of ["index.html","style.css","app.js","public","source-library"]){
 const src=path.join(root,name);if(fs.existsSync(src))fs.cpSync(src,path.join(out,name),{recursive:true});
}
console.log("Built independent component UI to dist/");
