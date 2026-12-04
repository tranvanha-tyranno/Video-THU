import {staticFile} from 'remotion';
export const C={navy:'#0b1726',ink:'#172a3b',paper:'#f5f2e9',cream:'#e9e4d9',gold:'#edc559',blue:'#326d8c',red:'#cf6851',green:'#639e89'};
export const sf=(file:string)=>staticFile('vingroup-clarity-film/'+file);
export const clamp=(p:number)=>Math.max(0,Math.min(1,p));
export const ease=(p:number)=>{const x=clamp(p);return x*x*(3-2*x)};
export type Asset={file:string;kind:'photo'|'video'|'cutout';label:string;duration?:number;width?:number;height?:number;sourceURL?:string;license?:string;creator?:string;sha256?:string};
export type Evidence={src:string;ratio:number;boxes:number[][];value:string;label:string;page:number;printedPage:number;unit:string;rawValues?:string[];source?:string;notes?:{src:string;ratio:number;boxes:number[][]}};
export type DocScene={id:string;chapter:number;title:string;kind:string;text:string;asset:string;secondary?:string;source?:string;start:number;duration:number;cues:{text:string;time:number}[];poses:{time:number;pose:string}[];captions:{text:string;start:number;end:number}[];wordTimes:number[];evidence?:Evidence};
export type DocPlan={title:string;fps:number;width:number;height:number;durationFrames:number;scenes:DocScene[];assets:Record<string,Asset>};
export function at(scene:DocScene,phrase:string,fallback=.5){return scene.cues.find(x=>x.text===phrase)?.time??scene.duration*fallback}

export function cue(scene:DocScene,phrase:string,fallback=.5){const c=scene.cues.find(c=>c.text===phrase);if(c)return c.time;const words=scene.text.toLocaleLowerCase('vi').replace(/[.,;:!?]/g,'').split(/\s+/),target=phrase.toLocaleLowerCase('vi').replace(/[.,;:!?]/g,'').split(/\s+/);const i=words.findIndex((_,i)=>target.every((w,k)=>words[i+k]===w));return i>=0&&scene.wordTimes[i]!=null?scene.wordTimes[i]:scene.duration*fallback;}
