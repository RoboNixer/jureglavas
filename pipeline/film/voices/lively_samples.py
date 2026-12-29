import sys;sys.path.insert(0,'/home/claude/jureglavas/pipeline/film')
import narr,numpy as np,soundfile as sf
EN=[('a',"You know what my mum did last year? She baked her own birthday cake. Her own cake!",'hook'),
('b',"She laid the table for all of us, she even put the little party hats out, and then she just sat there and waited.",'tell'),
('c',"Nobody came.",'low',.45),
('d',"And the worst part? Every single one of us thought somebody else had called her!",'up'),
('e',"So this year I sent one message to Memopai: remind me, Tom and Lily, it's Mum's birthday.",'tell'),
('f',"Nine in the morning, all three phones go off. And guess who didn't have to bake a thing?",'up')]
HR=[('a',"Znaš što je moja mama napravila prošle godine? Sama si je ispekla rođendansku tortu! Sama sebi!",'hook'),
('b',"Postavila je stol za sve nas, stavila je čak i šarene šeširiće, i onda je samo sjedila i čekala.",'tell'),
('c',"Nitko nije došao.",'low',.45),
('d',"A znaš što je najgore? Svatko od nas je mislio da ju je nazvao netko drugi!",'up'),
('e',"Zato sam ove godine poslao samo jednu poruku. Memopai, podsjeti mene, Ivana i Lanu na mamin rođendan.",'tell'),
('f',"U devet ujutro zazvone sva tri telefona. I pogodi tko ove godine nije morao ispeći baš ništa?",'up')]
for n,L,lang,vo in (('LEN_1',EN,'en','af_heart'),('LEN_2',EN,'en','af_heart*0.6+bf_emma*0.4'),('LHR_1',HR,'hr',6),('LHR_2',HR,'hr',5)):
    x,m=narr.narrate(L,lang,vo);sf.write(n+'.wav',x,44100)
    e=np.sqrt(np.convolve(x**2,np.ones(441)/441,'same'))[::441];print('==',n,round(len(x)/44100,1),'s, silent',round(100*(e<.008).mean()),'%',flush=True)
for n in('EN_0_now','HR_0_now'):
    x,_=sf.read(n+'.wav');e=np.sqrt(np.convolve(x**2,np.ones(441)/441,'same'))[::441];print('== before',n,round(len(x)/44100,1),'silent',round(100*(e<.008).mean()),'% melody',round(narr.spread(x),1))
