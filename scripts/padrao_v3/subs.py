T0=1071.28
H='\\c&H3DC8FF&'  # #FFC83D in BGR
C=[ # text, src start, src end ; *word* = highlight
('Deixa eu responder',1071.33,1072.19),('duas delas, Ava.',1072.19,1073.75),
('Um foi olhar',1073.75,1075.09),('a Terra à noite',1075.09,1075.89),('pela primeira vez.',1075.89,1076.55),
('Achei que estava vendo',1076.67,1077.43),('*vagalumes* na Terra...',1077.43,1079.05),
('mas, na verdade,',1079.05,1081.29),('eram *tempestades.*',1081.29,1083.63),
('Quando é noite',1083.63,1084.55),('lá embaixo,',1084.55,1085.17),
('às vezes, tempestades',1085.89,1086.67),('cobrem a Terra toda',1086.67,1088.75),
('e dá pra ver',1088.75,1090.03),('uns *flashes*',1090.03,1090.67),('pulando de lado a lado',1090.67,1091.67),
('igual vagalume',1091.67,1093.25),('no mato,',1093.25,1093.83),('se você já viu.',1093.83,1094.45),
('O outro momento marcante',1094.87,1096.39),
('foi ver a',1096.39,1097.43),('*Estação Espacial*',1097.43,1098.39),('pela primeira vez,',1098.39,1099.27),
('de dentro',1099.27,1100.05),('da cápsula do foguete.',1100.05,1101.77),
('Olhei pela janela',1101.77,1103.03),('e ela estava lá,',1103.03,1104.63),
('brilhando,',1104.63,1105.71),('com o sol',1105.71,1106.35),('refletindo nela.',1106.35,1107.61),
('Eu não acreditava',1107.61,1108.97),('que ela estava ali.',1108.97,1109.91),
('Acho que',1110.43,1112.99),('gritei pros colegas:',1112.99,1114.87),
('Uau, é a',1115.51,1116.23),('Estação Espacial!',1116.23,1116.91),
('Lembro como',1116.91,1119.75),('ela era complexa',1119.75,1121.31),('e bonita,',1121.31,1122.75),
('e de todo o trabalho',1122.75,1124.07),('que tiveram pra construir',1124.07,1125.99),
('esse lugar lindo',1125.99,1128.19),('pra gente pesquisar',1128.19,1129.49),('e trabalhar.',1129.49,1131.15),
]
def ts(t):
    t=max(t,0); return f'{int(t//3600)}:{int(t%3600//60):02d}:{t%60:05.2f}'
L=['[Script Info]','ScriptType: v4.00+','PlayResX: 1080','PlayResY: 1920','WrapStyle: 2','ScaledBorderAndShadow: yes','',
'[V4+ Styles]',
'Format: Name, Fontname, Fontsize, PrimaryColour, SecondaryColour, OutlineColour, BackColour, Bold, Italic, Underline, StrikeOut, ScaleX, ScaleY, Spacing, Angle, BorderStyle, Outline, Shadow, Alignment, MarginL, MarginR, MarginV, Encoding',
'Style: Cap,Montserrat,78,&H00FFFFFF,&H00FFFFFF,&H00101010,&H78000000,-1,0,0,0,100,100,0,0,1,5,3,2,60,60,370,1',
'Style: Cred,Inter,34,&H50FFFFFF,&H50FFFFFF,&H60000000,&H00000000,-1,0,0,0,100,100,0.5,0,1,2.5,1,7,60,60,110,1',
'Style: Seal,Inter,22,&H80FFFFFF,&H80FFFFFF,&H70000000,&H00000000,-1,0,0,0,100,100,1,0,1,2,1,9,60,60,118,1',
'','[Events]','Format: Layer, Start, End, Style, Name, MarginL, MarginR, MarginV, Effect, Text']
for k,(t,a,b) in enumerate(C):
    nxt=C[k+1][1] if k+1<len(C) else 1e9
    end=nxt if nxt-b<0.4 else b+0.15
    txt=t
    while '*' in txt:
        i=txt.index('*'); j=txt.index('*',i+1)
        txt=txt[:i]+'{'+H+'}'+txt[i+1:j]+'{\\c&HFFFFFF&}'+txt[j+1:]
    L.append(f'Dialogue: 0,{ts(a-T0)},{ts(end-T0)},Cap,,0,0,0,,{{\\fad(50,0)}}{txt}')
L.append('Dialogue: 1,0:00:00.00,0:01:01.00,Cred,,0,0,0,,Vídeo: NASA')
L.append('Dialogue: 1,0:00:00.00,0:01:01.00,Seal,,0,0,0,,TESTE · NÃO PUBLICAR')
open('legendas.ass','w').write('\n'.join(L)+'\n')
