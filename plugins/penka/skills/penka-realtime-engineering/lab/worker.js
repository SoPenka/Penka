importScripts('/queue.js');
self.addEventListener('sync',event=>{
  if(!event.tag.startsWith('board:'))return;
  event.waitUntil((async()=>{
    await flush(event.tag.slice(6));
    for(const c of await clients.matchAll({includeUncontrolled:true}))c.postMessage('queue');
  })());
});
self.addEventListener('push',event=>event.waitUntil(self.registration.showNotification('Penka',{body:'تغییر تازه‌ای ثبت شده است',tag:'board'})));
self.addEventListener('notificationclick',event=>{event.notification.close();event.waitUntil(clients.openWindow('/'))});
