const fs=require('fs'),vm=require('vm');
function load(){let c=['a_data.js','b_events.js','c_engine.js'].map(f=>fs.readFileSync(__dirname+'/'+f,'utf8')).join('\n').replace(/@LAY@|@RECT@|@PAR@/g,'{}');
const names='B BK EV TEC RK RN CAP NEED NB PRICE AW advance newGame flows goals ready advise build canBuild lockOf priceOf lv cap housing alloc weatherAt net awards contract tecLock tecCost can pay power foe odds sellP buyP lot arrive okEv fx seasonOf slots prosTo cost note land known hoursOf buildSpeed'.split(' ');
return vm.runInNewContext(c+';({'+names.join(',')+'})',{console,Intl,Date,Math});}
module.exports=load;
