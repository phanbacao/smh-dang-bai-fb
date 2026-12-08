(async()=>{const P=window.__P;const sl=ms=>new Promise(r=>setTimeout(r,ms));
const vis=e=>e&&e.offsetParent;
const wait=async(f,ms,msg)=>{const t0=Date.now();while(Date.now()-t0<ms){try{const v=f();if(v)return v}catch(e){}await sl(400)}throw new Error('qua gio: '+msg)};
const all=s=>[...document.querySelectorAll(s)].filter(vis);
const L=all('*').filter(e=>e.innerText&&e.innerText.trim()==='Lựa chọn lịch đăng').pop();(L.closest('[role=button],[tabindex]')||L).click();
await wait(()=>all('*').find(e=>e.innerText&&e.innerText.trim()==='Lên lịch đăng sau'),8000,'hop lich');await sl(600);
const sau=all('*').filter(e=>e.innerText&&e.innerText.trim()==='Lên lịch đăng sau').pop();(sau.closest('[role=radio],label,[role=button],[tabindex]')||sau).click();await sl(800);
const ngayO=await wait(()=>all('*').filter(e=>e.innerText&&/^Ngày\s*\n/.test(e.innerText.trim())&&e.innerText.length<40).pop(),5000,'o ngay');(ngayO.closest('[role=combobox],[role=button],[tabindex]')||ngayO).click();
const want=', '+P.d+' Tháng '+P.m+', 2026';
const c=await wait(()=>all('[role=gridcell]').find(e=>(e.getAttribute('aria-label')||e.innerText).includes(want)),5000,'o lich ngay');(c.querySelector('[role=button],div')||c).click();await sl(700);
const gioO=await wait(()=>all('*').filter(e=>e.innerText&&/^Thời gian\s*\n/.test(e.innerText.trim())&&e.innerText.length<40).pop(),5000,'o gio');(gioO.closest('[role=combobox],[role=button],[tabindex]')||gioO).click();
const o=await wait(()=>all('[role=option]').find(e=>e.innerText.trim()===P.gio),5000,'gio '+P.gio);o.scrollIntoView();o.click();await sl(700);
const x=all('[role=button]').filter(e=>e.innerText.trim()==='Xong').pop();x.click();await sl(1200);
const lab=P.d+' Tháng '+P.m+' lúc '+P.gio;
const chk=await wait(()=>all('[role=button]').find(e=>e.innerText.includes(lab)),5000,'nut ghi '+lab);
const lb=all('[role=button]').filter(e=>e.innerText.trim()==='Lên lịch').pop(); if(!lb) throw new Error('khong thay Len lich');
lb.click();await sl(9000);
const con=!!all('[role=dialog]').find(d=>/Cài đặt thước phim/.test(d.innerText));
return {da:lab, conHop:con, url:location.href}})()
