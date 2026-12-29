// Companion Yjs example for free text. Authorize the document before exchanging updates.
import * as Y from 'yjs';
export function documentSession(){
  const doc=new Y.Doc();
  const text=doc.getText('notes');
  return {
    text,
    version:()=>Y.encodeStateVector(doc),
    changes:vector=>Y.encodeStateAsUpdate(doc,vector),
    accept:update=>{
      if(!(update instanceof Uint8Array)||update.length>1048576)throw Error('invalid update');
      Y.applyUpdate(doc,update,'remote');
    },
    close:()=>doc.destroy()
  };
}
