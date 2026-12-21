# Gera o songs.json a partir das pastas em songs/<musica>/
# Cada pasta: os stems (mp3/m4a/wav/ogg) + o arquivo .trilha.json exportado do app.
import json,os,urllib.parse
EXT=('.mp3','.m4a','.wav','.ogg','.aac')
NOTES=['C','C#','D','Eb','E','F','F#','G','Ab','A','Bb','B']
root='songs';out=[]
for d in sorted(os.listdir(root)):
    p=os.path.join(root,d)
    if not os.path.isdir(p):continue
    fs=sorted(os.listdir(p));tr=[f for f in fs if f.lower().endswith(EXT)]
    if not tr:continue
    q=lambda f:urllib.parse.quote(f'{root}/{d}/{f}')
    e={'id':d,'name':d.replace('-',' ').title(),'tracks':[q(f) for f in tr],
       'ver':int(max(os.path.getmtime(os.path.join(p,f)) for f in fs))}
    ms=[f for f in fs if f.endswith('.json')]
    if ms:
        e['meta']=q(ms[0]);m=json.load(open(os.path.join(p,ms[0]),encoding='utf-8'))
        if m.get('name'):e['name']=m['name']
        k=m.get('key')
        if isinstance(k,int):e['key']=NOTES[k%12]+('m' if k>=12 else '')
        if m.get('ref'):e['bpm']=m['ref']
    out.append(e)
json.dump({'songs':out},open('songs.json','w',encoding='utf-8'),ensure_ascii=False,indent=1)
print(len(out),'m\u00fasicas no cat\u00e1logo')
