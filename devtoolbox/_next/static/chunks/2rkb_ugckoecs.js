(globalThis.TURBOPACK||(globalThis.TURBOPACK=[])).push(["object"==typeof document?document.currentScript:void 0,41519,a=>{"use strict";var b=a.i(43476),c=a.i(71645);a.s(["f",0,function({text:a,label:d="Copy"}){let[e,f]=(0,c.useState)(!1);return(0,b.jsx)("button",{onClick:async()=>{await async function(a){try{return await navigator.clipboard.writeText(a),!0}catch{let b=document.createElement("textarea");b.value=a,b.style.position="fixed",b.style.opacity="0",document.body.appendChild(b),b.select();try{return document.execCommand("copy"),!0}catch{return!1}finally{document.body.removeChild(b)}}}(a)&&(f(!0),setTimeout(()=>f(!1),2e3))},disabled:!a,className:"px-3 py-1 text-sm border rounded hover:bg-gray-100 dark:hover:bg-gray-700 dark:border-gray-600 transition disabled:opacity-50",children:e?"Copied!":d})}],41519)},47453,a=>{"use strict";var b=a.i(43476),c=a.i(71645),d=a.i(41519);a.s(["default",0,function(){let[a,e]=(0,c.useState)({forceHttps:!1,forceWww:"none",redirects:[],errorPages:[],enableCors:!1,corsOrigin:"*",enableCaching:!1,cacheDays:30,enableGzip:!1,directoryIndex:"",denyDotFiles:!1}),f=function(a){let b=[];if(a.forceHttps&&b.push(`# Force HTTPS
RewriteEngine On
RewriteCond %{HTTPS} off
RewriteRule ^(.*)$ https://%{HTTP_HOST}%{REQUEST_URI} [L,R=301]`),"www"===a.forceWww?b.push(`# Force www
RewriteEngine On
RewriteCond %{HTTP_HOST} !^www\\. [NC]
RewriteRule ^(.*)$ https://www.%{HTTP_HOST}%{REQUEST_URI} [L,R=301]`):"non-www"===a.forceWww&&b.push(`# Force non-www
RewriteEngine On
RewriteCond %{HTTP_HOST} ^www\\.(.*)$ [NC]
RewriteRule ^(.*)$ https://%1%{REQUEST_URI} [L,R=301]`),a.redirects.length>0){let c=a.redirects.filter(a=>a.from&&a.to).map(a=>`Redirect ${a.type} ${a.from} ${a.to}`);c.length>0&&b.push(`# Redirects
${c.join("\n")}`)}if(a.errorPages.length>0){let c=a.errorPages.filter(a=>a.code&&a.page).map(a=>`ErrorDocument ${a.code} ${a.page}`);c.length>0&&b.push(`# Custom Error Pages
${c.join("\n")}`)}if(a.enableCors&&b.push(`# CORS Headers
<IfModule mod_headers.c>
    Header set Access-Control-Allow-Origin "${a.corsOrigin}"
    Header set Access-Control-Allow-Methods "GET, POST, PUT, DELETE, OPTIONS"
    Header set Access-Control-Allow-Headers "Content-Type, Authorization"
</IfModule>`),a.enableCaching){let c=86400*a.cacheDays;b.push(`# Browser Caching
<IfModule mod_expires.c>
    ExpiresActive On
    ExpiresByType image/jpeg "access plus ${a.cacheDays} days"
    ExpiresByType image/png "access plus ${a.cacheDays} days"
    ExpiresByType image/gif "access plus ${a.cacheDays} days"
    ExpiresByType image/svg+xml "access plus ${a.cacheDays} days"
    ExpiresByType image/webp "access plus ${a.cacheDays} days"
    ExpiresByType text/css "access plus ${a.cacheDays} days"
    ExpiresByType application/javascript "access plus ${a.cacheDays} days"
    ExpiresByType application/font-woff2 "access plus ${a.cacheDays} days"
    ExpiresByType font/woff2 "access plus ${a.cacheDays} days"
</IfModule>

<IfModule mod_headers.c>
    <FilesMatch "\\.(ico|jpe?g|png|gif|svg|webp|css|js|woff2?)$">
        Header set Cache-Control "max-age=${c}, public"
    </FilesMatch>
</IfModule>`)}return a.enableGzip&&b.push(`# Gzip Compression
<IfModule mod_deflate.c>
    AddOutputFilterByType DEFLATE text/html
    AddOutputFilterByType DEFLATE text/css
    AddOutputFilterByType DEFLATE text/javascript
    AddOutputFilterByType DEFLATE application/javascript
    AddOutputFilterByType DEFLATE application/json
    AddOutputFilterByType DEFLATE application/xml
    AddOutputFilterByType DEFLATE image/svg+xml
</IfModule>`),a.directoryIndex&&b.push(`# Directory Index
DirectoryIndex ${a.directoryIndex}`),a.denyDotFiles&&b.push(`# Deny access to dot files
<FilesMatch "^\\.">
    Order allow,deny
    Deny from all
</FilesMatch>`),b.join("\n\n")+"\n"}(a),g=a=>e(b=>({...b,...a})),h=(b,c,d)=>g({redirects:a.redirects.map((a,e)=>e===b?{...a,[c]:d}:a)}),i=(b,c,d)=>g({errorPages:a.errorPages.map((a,e)=>e===b?{...a,[c]:d}:a)});return(0,b.jsx)("div",{className:"space-y-4",children:(0,b.jsxs)("div",{className:"grid grid-cols-1 md:grid-cols-2 gap-4",children:[(0,b.jsxs)("div",{className:"space-y-4",children:[(0,b.jsxs)("label",{className:"flex items-center gap-2 text-sm text-gray-700 dark:text-gray-300",children:[(0,b.jsx)("input",{type:"checkbox",checked:a.forceHttps,onChange:a=>g({forceHttps:a.target.checked})}),"Force HTTPS"]}),(0,b.jsxs)("div",{children:[(0,b.jsx)("label",{className:"block text-sm font-medium mb-1 text-gray-700 dark:text-gray-300",children:"WWW Preference"}),(0,b.jsxs)("select",{value:a.forceWww,onChange:a=>g({forceWww:a.target.value}),className:"w-full p-2 border rounded bg-white dark:bg-gray-800 dark:border-gray-600 focus:ring-2 focus:ring-blue-500 focus:outline-none",children:[(0,b.jsx)("option",{value:"none",children:"No preference"}),(0,b.jsx)("option",{value:"www",children:"Force www"}),(0,b.jsx)("option",{value:"non-www",children:"Force non-www"})]})]}),(0,b.jsxs)("div",{children:[(0,b.jsxs)("div",{className:"flex justify-between items-center mb-1",children:[(0,b.jsx)("label",{className:"text-sm font-medium text-gray-700 dark:text-gray-300",children:"Redirects"}),(0,b.jsx)("button",{onClick:()=>g({redirects:[...a.redirects,{from:"",to:"",type:"301"}]}),className:"px-3 py-1 text-sm bg-blue-600 text-white rounded hover:bg-blue-700 transition",children:"Add"})]}),a.redirects.map((c,d)=>(0,b.jsxs)("div",{className:"flex gap-1 mb-1",children:[(0,b.jsxs)("select",{value:c.type,onChange:a=>h(d,"type",a.target.value),className:"p-1 text-sm border rounded bg-white dark:bg-gray-800 dark:border-gray-600",children:[(0,b.jsx)("option",{value:"301",children:"301"}),(0,b.jsx)("option",{value:"302",children:"302"})]}),(0,b.jsx)("input",{value:c.from,onChange:a=>h(d,"from",a.target.value),placeholder:"/old-path",className:"flex-1 p-1 text-sm border rounded bg-white dark:bg-gray-800 dark:border-gray-600"}),(0,b.jsx)("input",{value:c.to,onChange:a=>h(d,"to",a.target.value),placeholder:"/new-path",className:"flex-1 p-1 text-sm border rounded bg-white dark:bg-gray-800 dark:border-gray-600"}),(0,b.jsx)("button",{onClick:()=>g({redirects:a.redirects.filter((a,b)=>b!==d)}),className:"px-2 text-red-500 hover:text-red-700",children:"x"})]},d))]}),(0,b.jsxs)("div",{children:[(0,b.jsxs)("div",{className:"flex justify-between items-center mb-1",children:[(0,b.jsx)("label",{className:"text-sm font-medium text-gray-700 dark:text-gray-300",children:"Custom Error Pages"}),(0,b.jsx)("button",{onClick:()=>g({errorPages:[...a.errorPages,{code:"404",page:"/404.html"}]}),className:"px-3 py-1 text-sm bg-blue-600 text-white rounded hover:bg-blue-700 transition",children:"Add"})]}),a.errorPages.map((c,d)=>(0,b.jsxs)("div",{className:"flex gap-1 mb-1",children:[(0,b.jsx)("input",{value:c.code,onChange:a=>i(d,"code",a.target.value),placeholder:"404",className:"w-20 p-1 text-sm border rounded bg-white dark:bg-gray-800 dark:border-gray-600"}),(0,b.jsx)("input",{value:c.page,onChange:a=>i(d,"page",a.target.value),placeholder:"/404.html",className:"flex-1 p-1 text-sm border rounded bg-white dark:bg-gray-800 dark:border-gray-600"}),(0,b.jsx)("button",{onClick:()=>g({errorPages:a.errorPages.filter((a,b)=>b!==d)}),className:"px-2 text-red-500 hover:text-red-700",children:"x"})]},d))]}),(0,b.jsxs)("label",{className:"flex items-center gap-2 text-sm text-gray-700 dark:text-gray-300",children:[(0,b.jsx)("input",{type:"checkbox",checked:a.enableCors,onChange:a=>g({enableCors:a.target.checked})}),"Enable CORS Headers"]}),a.enableCors&&(0,b.jsx)("input",{value:a.corsOrigin,onChange:a=>g({corsOrigin:a.target.value}),placeholder:"* or https://example.com",className:"w-full p-2 border rounded bg-white dark:bg-gray-800 dark:border-gray-600 focus:ring-2 focus:ring-blue-500 focus:outline-none"}),(0,b.jsxs)("label",{className:"flex items-center gap-2 text-sm text-gray-700 dark:text-gray-300",children:[(0,b.jsx)("input",{type:"checkbox",checked:a.enableCaching,onChange:a=>g({enableCaching:a.target.checked})}),"Enable Browser Caching"]}),a.enableCaching&&(0,b.jsxs)("div",{className:"flex items-center gap-2",children:[(0,b.jsx)("label",{className:"text-sm text-gray-700 dark:text-gray-300",children:"Days:"}),(0,b.jsx)("input",{type:"number",min:1,value:a.cacheDays,onChange:a=>g({cacheDays:parseInt(a.target.value)||30}),className:"w-20 p-2 border rounded bg-white dark:bg-gray-800 dark:border-gray-600 focus:ring-2 focus:ring-blue-500 focus:outline-none"})]}),(0,b.jsxs)("label",{className:"flex items-center gap-2 text-sm text-gray-700 dark:text-gray-300",children:[(0,b.jsx)("input",{type:"checkbox",checked:a.enableGzip,onChange:a=>g({enableGzip:a.target.checked})}),"Enable Gzip Compression"]}),(0,b.jsxs)("label",{className:"flex items-center gap-2 text-sm text-gray-700 dark:text-gray-300",children:[(0,b.jsx)("input",{type:"checkbox",checked:a.denyDotFiles,onChange:a=>g({denyDotFiles:a.target.checked})}),"Deny Access to Dot Files"]})]}),(0,b.jsxs)("div",{children:[(0,b.jsxs)("div",{className:"flex justify-between items-center mb-1",children:[(0,b.jsx)("label",{className:"text-sm font-medium text-gray-700 dark:text-gray-300",children:"Generated .htaccess"}),(0,b.jsx)(d.f,{text:f})]}),(0,b.jsx)("textarea",{readOnly:!0,value:f,className:"w-full h-60 p-3 font-mono text-sm border rounded-lg bg-gray-50 dark:bg-gray-900 dark:border-gray-600"})]})]})})}],47453)},79750,function(a){a.n(a.i(47453))}]);