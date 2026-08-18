const fs = require('fs');
const path = require('path');

const walkSync = function(dir, filelist) {
  const files = fs.readdirSync(dir);
  filelist = filelist || [];
  files.forEach(function(file) {
    if (fs.statSync(dir + '/' + file).isDirectory()) {
      filelist = walkSync(dir + '/' + file, filelist);
    }
    else {
      if (file.endsWith('.tsx') || file.endsWith('.ts')) {
        filelist.push(dir + '/' + file);
      }
    }
  });
  return filelist;
};

const files = walkSync('./src');

files.forEach(file => {
  if (file.endsWith('mockData.ts')) return;

  let content = fs.readFileSync(file, 'utf8');
  let original = content;

  // Replace standard space + ( $ ... $ )
  content = content.replace(/ \(\$.*?\$\)/g, '');
  
  // Replace standard ( $ ... $ ) without preceding space just in case
  content = content.replace(/\(\$.*?\$\)/g, '');

  // Replace special case for >= 30
  content = content.replace(/\$\\ge 30\$/g, '>= 30');

  if (content !== original) {
    fs.writeFileSync(file, content, 'utf8');
    console.log('Updated', file);
  }
});
