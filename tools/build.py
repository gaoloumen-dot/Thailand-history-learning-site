"""Build geo.json for the Thailand history map.

Usage (from the repository root):
    bash tools/fetch_data.sh          # downloads Natural Earth GeoJSON into data/
    pip install shapely
    python3 tools/build.py            # writes ./geo.json

Era territories are unions of Natural Earth admin-1 provinces (see G[...] and E below).
They are schematic, not surveyed historical borders.
"""
import json, sys, os
from shapely.geometry import shape, box, mapping, Polygon
from shapely.ops import unary_union
ROOT=os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
DL=os.environ.get('NE_DIR',os.path.join(ROOT,'data'))+'/'
BB=box(91.5,0.5,110.5,24.8)
def rnd(o,n=2):
    if isinstance(o,float): return round(o,n)
    if isinstance(o,(list,tuple)): return [rnd(x,n) for x in o]
    if isinstance(o,dict): return {k:rnd(v,n) for k,v in o.items()}
    return o
adm=json.load(open(DL+'ne_10m_admin_1_states_provinces.geojson'))
P={}
for f in adm['features']:
    p=f['properties']
    if p['adm0_a3'] in ('THA','LAO','KHM','MYS','MMR','VNM'):
        P[p['name']]=(p['adm0_a3'],shape(f['geometry']).buffer(0))
def country(a3): return [n for n,(c,g) in P.items() if c==a3 and n not in ('Sabah','Sarawak','Labuan')]
G={}
G['LANNA']=['Chiang Mai','Lamphun','Lampang','Chiang Rai','Phayao','Phrae','Nan','Mae Hong Son']
G['LOWN']=['Sukhothai','Uttaradit','Phitsanulok','Kamphaeng Phet','Phichit','Tak']
G['CEN']=['Nakhon Sawan','Uthai Thani','Chai Nat','Sing Buri','Ang Thong','Lop Buri','Saraburi','Phra Nakhon Si Ayutthaya','Pathum Thani','Nonthaburi','Bangkok Metropolis','Nakhon Pathom','Samut Sakhon','Samut Prakan','Samut Songkhram','Nakhon Nayok','Prachin Buri','Chachoengsao']
G['W']=['Suphan Buri','Kanchanaburi','Ratchaburi','Phetchaburi']
G['EAST']=['Chon Buri','Rayong','Chanthaburi','Trat','Sa Kaeo']
G['NES']=['Nakhon Ratchasima','Buri Ram','Surin','Si Sa Ket','Ubon Ratchathani','Chaiyaphum','Yasothon','Amnat Charoen','Roi Et','Maha Sarakham']
G['NEN']=['Khon Kaen','Udon Thani','Nong Khai','Bueng Kan','Loei','Sakon Nakhon','Nakhon Phanom','Mukdahan','Kalasin','Nong Bua Lam Phu']
G['PHB']=['Phetchabun']
G['UPS']=['Prachuap Khiri Khan','Chumphon','Ranong','Surat Thani']
G['NST']=['Nakhon Si Thammarat','Phatthalung','Songkhla','Trang','Krabi','Phangnga','Phuket','Satun']
G['DEEP']=['Pattani','Yala','Narathiwat']
G['THA']=country('THA')
used=set(sum([G[k] for k in G if k!='THA'],[]))
miss=[n for n in G['THA'] if n not in used]
if miss: print('UNASSIGNED THA',miss,file=sys.stderr)
G['MYN']=['Kedah','Perlis','Kelantan','Terengganu']
G['MYR']=['Perak','Pulau Pinang','Selangor','Negeri Sembilan','Melaka','Johor','Pahang','Kuala Lumpur','Putrajaya']
G['KH']=country('KHM')
G['KHW']=['Batdâmbâng','Krong Pailin','Siemréab','Bântéay Méanchey','Otdar Mean Chey']
G['KHE']=[n for n in G['KH'] if n not in G['KHW']]
G['LAN']=['Phôngsali','Oudômxai','Louang Namtha','Bokeo','Louangphrabang','Houaphan','Xaignabouri','Xiangkhoang']
G['LAC']=['Vientiane','Vientiane [prefecture]','Bolikhamxai','Khammouan','Savannakhét']
G['LAS']=['Saravan','Champasak','Xékong','Attapu']
G['LA']=country('LAO')
G['MMUP']=['Mandalay','Magway','Sagaing']
G['MMLO']=['Bago','Yangon','Ayeyarwady','Mon']
G['MMK']=['Kayin']; G['MMT']=['Tanintharyi']; G['MMS']=['Shan','Kayah']; G['MMF']=['Kachin','Chin','Rakhine']
G['MM']=country('MMR')
G['VCN']=['Quảng Bình','Quảng Trị','Thừa Thiên - Huế','Đà Nẵng','Quàng Nam','Quảng Ngãi']
G['VCS']=['Bình Định','Phú Yên','Khánh Hòa','Ninh Thuận','Bình Thuận']
G['VHI']=['Kon Tum','Gia Lai','Đắk Lắk','Đắk Nông','Lâm Đồng']
G['VSO']=['Long An','Ðong Tháp','An Giang','Kiên Giang','Sóc Trăng','Tiền Giang','Bà Rịa - Vũng Tàu','Hồ Chí Minh city','Cà Mau','Bạc Liêu','Hau Giang','Vĩnh Long','Trà Vinh','Bến Tre','Đông Nam Bộ','Bình Dương','Can Tho','Tây Ninh','Bình Phước']
G['VN']=country('VNM')
G['VNO']=[n for n in G['VN'] if n not in G['VCN']+G['VCS']+G['VHI']+G['VSO']]
for k,v in G.items():
    for n in v:
        if n not in P: print('MISSING',k,n,file=sys.stderr)
def U(*items):
    names=[]
    for it in items:
        names+= G[it] if it in G else [it]
    return names
WESTMEKONG=Polygon([(100,13),(105.86,13),(105.86,16.2),(100,16.2)])
def geom(spec):
    names,clip,sub=spec.get('p',[]),spec.get('clip'),spec.get('sub',[])
    g=unary_union([P[n][1] for n in names])
    if sub: g=g.difference(unary_union([P[n][1] for n in sub]))
    if clip=='westmekong': g=g.intersection(WESTMEKONG)
    return g
# colour keys are resolved in the page
E=[]
def era(a,b,title,pols): E.append(dict(a=a,b=b,title=title,pols=pols))
def pol(id,name,c,p,v=None,**kw):
    d=dict(id=id,name=name,c=c,p=p); 
    if v: d['v']=v
    d.update(kw); return d
era(-2000,100,'史前',[])
era(100,550,'扶南时代',[
 pol('funan','扶南','fun',U('KH','VSO')),
 pol('champa','林邑/占婆','cham',U('VCN','VCS')),
 pol('jiaozhi','交州（中国治下）','chn',U('VNO')),
 pol('pyu','骠国','bur',U('Magway','Mandalay')),
])
era(550,800,'堕罗钵底与真腊',[
 pol('dva','堕罗钵底','dva',U('CEN','W','PHB')),
 pol('chenla','真腊','khm',U('KH','VSO','NES','LAS')),
 pol('mon','孟人诸国','mon',U('MMLO','MMK')),
 pol('srivijaya','室利佛逝势力范围','sri',U('UPS','NST','DEEP','MYN','MYR')),
 pol('champa','占婆','cham',U('VCN','VCS')),
 pol('annan','安南（唐朝治下）','chn',U('VNO')),
 pol('pyu','骠国','bur',U('Magway','Mandalay','Sagaing')),
])
era(800,1000,'吴哥兴起',[
 pol('khmer','吴哥王朝','khm',U('KH','VSO','NES','LAS','Sa Kaeo','Prachin Buri')),
 pol('dva','堕罗钵底/罗斛','dva',[n for n in U('CEN','W','PHB') if n!='Prachin Buri']),
 pol('hari','哈里奔猜','hari',U('Lamphun','Chiang Mai','Lampang')),
 pol('srivijaya','室利佛逝/单马令','sri',U('UPS','NST','DEEP','MYN','MYR')),
 pol('pagan','蒲甘','bur',U('Mandalay','Magway')),
 pol('mon','孟人诸国','mon',U('MMLO','MMK')),
 pol('champa','占婆','cham',U('VCN','VCS')),
 pol('viet','大瞿越（939年独立）','viet',U('VNO')),
])
era(1000,1180,'吴哥西扩',[
 pol('khmer','吴哥王朝','khm',U('KH','VSO','NES','NEN','LAS','Sa Kaeo','Prachin Buri','EAST')),
 pol('lavo','罗斛（吴哥属地）','khm',[n for n in U('CEN','W','PHB') if n!='Prachin Buri'],v='吴哥'),
 pol('hari','哈里奔猜','hari',U('Lamphun','Chiang Mai','Lampang')),
 pol('tambra','单马令','tam',U('UPS','NST','DEEP')),
 pol('srivijaya','室利佛逝','sri',U('MYN','MYR')),
 pol('pagan','蒲甘王朝','bur',U('MMUP','MMLO','MMK','MMT')),
 pol('viet','大越（李朝）','viet',U('VNO','Quảng Bình','Quảng Trị')),
 pol('champa','占婆','cham',[n for n in U('VCN','VCS') if n not in ('Quảng Bình','Quảng Trị')]),
])
era(1180,1240,'吴哥鼎盛',[
 pol('khmer','吴哥王朝（阇耶跋摩七世）','khm',U('KH','VSO','NES','NEN','LAS','LAC','CEN','W','EAST','PHB','Sa Kaeo')),
 pol('khmerv','吴哥外围据点','khm',U('Sukhothai','Phitsanulok','Phichit'),v='吴哥'),
 pol('champa','占婆（1203–1220年被吴哥占领）','cham',[n for n in U('VCN','VCS') if n not in ('Quảng Bình','Quảng Trị')],v='吴哥'),
 pol('hari','哈里奔猜','hari',U('Lamphun','Chiang Mai','Lampang')),
 pol('tambra','单马令','tam',U('UPS','NST','DEEP')),
 pol('pagan','蒲甘王朝','bur',U('MMUP','MMLO','MMK','MMT')),
 pol('viet','大越（李/陈朝）','viet',U('VNO','Quảng Bình','Quảng Trị')),
])
era(1240,1351,'素可泰与兰纳',[
 pol('sukhothai','素可泰','suk',U('LOWN','PHB','Nakhon Sawan')),
 pol('lanna','兰纳（1292年起）','lan',U('Chiang Mai','Lamphun','Lampang','Chiang Rai','Mae Hong Son','Phrae')),
 pol('phayao','帕尧','pha',U('Phayao','Nan')),
 pol('lavo','罗斛与素攀','lavo',[n for n in U('CEN','W') if n!='Nakhon Sawan']),
 pol('nst','洛坤（单马令）','tam',U('UPS','NST')),
 pol('khmer','吴哥（衰落）','khm',U('KH','VSO','NES','LAS','EAST')),
 pol('ava','上缅甸诸邦','bur',U('MMUP')),
 pol('hanth','汉达瓦底（勃固）','mon',U('MMLO','MMK','MMT')),
 pol('viet','大越（陈朝）','viet',U('VNO','Quảng Bình','Quảng Trị','Thừa Thiên - Huế')),
 pol('champa','占婆','cham',U('Đà Nẵng','Quàng Nam','Quảng Ngãi','VCS')),
])
AYU_CORE=U('CEN','W','EAST','UPS','Nakhon Ratchasima')
era(1351,1438,'阿瑜陀耶建国',[
 pol('ayut','阿瑜陀耶','ayu',AYU_CORE),
 pol('sukhothai','素可泰（1378年起称臣）','suk',U('LOWN','PHB'),v='阿瑜陀耶'),
 pol('nst','洛坤','tam',U('NST','DEEP'),v='阿瑜陀耶'),
 pol('lanna','兰纳','lan',U('LANNA')),
 pol('lanxang','澜沧','lx',U('LA','NEN')),
 pol('khmer','吴哥/柬埔寨（1431年南迁）','khm',[n for n in U('KH','VSO','NES') if n!='Nakhon Ratchasima']),
 pol('ava','阿瓦','bur',U('MMUP')),
 pol('hanth','汉达瓦底（勃固）','mon',U('MMLO','MMK','MMT')),
 pol('viet','大越（陈/黎朝）','viet',U('VNO','Quảng Bình','Quảng Trị','Thừa Thiên - Huế')),
 pol('champa','占婆','cham',U('Đà Nẵng','Quàng Nam','Quảng Ngãi','VCS')),
])
AYU2=AYU_CORE+U('LOWN','PHB','NST','Chaiyaphum')
era(1438,1558,'阿瑜陀耶扩张',[
 pol('ayut','阿瑜陀耶','ayu',AYU2+U('MMT')),
 pol('pattani','北大年','pat',U('DEEP'),v='阿瑜陀耶'),
 pol('malay','马来属邦（吉打等）','pat',U('MYN'),v='阿瑜陀耶'),
 pol('malacca','马六甲（1511年后葡萄牙）','mal',U('MYR')),
 pol('lanna','兰纳','lan',U('LANNA')),
 pol('lanxang','澜沧','lx',U('LA','NEN')),
 pol('khmer','柬埔寨','khm',[n for n in U('KH','VSO','NES') if n not in ('Nakhon Ratchasima','Chaiyaphum')]),
 pol('ava','阿瓦','bur',U('MMUP')),
 pol('toungoo','东吁（1510年起）/汉达瓦底','mon',U('MMLO','MMK')),
 pol('shan','掸邦诸国','shan',U('MMS')),
 pol('viet','大越（黎朝）','viet',U('VNO','VCN','Bình Định')),
 pol('champa','占婆残余','cham',U('Phú Yên','Khánh Hòa','Ninh Thuận','Bình Thuận')),
])
era(1558,1584,'东吁霸权',[
 pol('toungoo','东吁帝国（莽应龙）','bur',U('MMUP','MMLO','MMK','MMS','MMT','Kachin')),
 pol('lanna','兰纳（东吁属国）','bur',U('LANNA'),v='东吁'),
 pol('ayut','阿瑜陀耶（1569–1584东吁属国）','ayu',AYU2,v='东吁'),
 pol('lanxang','澜沧（一度为东吁属国）','lx',U('LA','NEN'),v='东吁'),
 pol('pattani','北大年','pat',U('DEEP')),
 pol('malay','马来属邦','pat',U('MYN')),
 pol('malacca','葡属马六甲与柔佛','mal',U('MYR')),
 pol('khmer','柬埔寨','khm',[n for n in U('KH','VSO','NES') if n not in ('Nakhon Ratchasima','Chaiyaphum')]),
 pol('viet','大越（黎/莫）','viet',U('VNO','VCN','Bình Định')),
 pol('champa','占婆残余','cham',U('Phú Yên','Khánh Hòa','Ninh Thuận','Bình Thuận')),
])
era(1584,1767,'阿瑜陀耶复兴',[
 pol('ayut','阿瑜陀耶','ayu',AYU2+U('MMT')),
 pol('pattani','北大年','pat',U('DEEP'),v='阿瑜陀耶'),
 pol('malay','马来属邦','pat',U('MYN'),v='阿瑜陀耶'),
 pol('malacca','马六甲（葡、荷）与柔佛','mal',U('MYR')),
 pol('lanna','兰纳（缅甸属地）','lan',U('LANNA'),v='缅甸'),
 pol('lanxang','澜沧（1707年分裂为三国）','lx',U('LA','NEN','Ubon Ratchathani','Yasothon','Amnat Charoen')),
 pol('khmer','柬埔寨','khm',U('KH','VSO','Buri Ram','Surin','Si Sa Ket')),
 pol('burma','缅甸（东吁/良渊王朝）','bur',U('MMUP','MMLO','MMK','MMS','Kachin')),
 pol('viet','大越（郑阮分治）','viet',U('VNO','VCN','Bình Định','Phú Yên','Khánh Hòa')),
 pol('champa','占婆残余','cham',U('Ninh Thuận','Bình Thuận')),
])
SIAM_CORE=U('CEN','W','EAST','UPS','NST','LOWN','PHB','NES')
era(1767,1782,'吞武里王朝',[
 pol('thon','吞武里','ayu',[n for n in SIAM_CORE if n not in ('Ubon Ratchathani','Yasothon','Amnat Charoen','Si Sa Ket','Surin','Buri Ram')]),
 pol('lanna','兰纳（1775年归附暹罗）','lan',U('LANNA'),v='吞武里'),
 pol('laos','老挝三国（1778年起暹罗属国）','lx',U('LA','NEN','Ubon Ratchathani','Yasothon','Amnat Charoen'),v='吞武里'),
 pol('pattani','北大年','pat',U('DEEP')),
 pol('malay','马来属邦','pat',U('MYN')),
 pol('khmer','柬埔寨','khm',U('KH','Buri Ram','Surin','Si Sa Ket')),
 pol('burma','缅甸（贡榜王朝）','bur',U('MM')),
 pol('viet','越南（西山之乱）','viet',U('VN')),
 pol('johor','柔佛与荷属马六甲','mal',U('MYR')),
])
era(1782,1867,'曼谷王朝前期',[
 pol('siam','暹罗（曼谷王朝）','ayu',SIAM_CORE+U('NEN','KHW')),
 pol('lanna','清迈（兰纳）','lan',U('LANNA'),v='暹罗'),
 pol('lp','琅勃拉邦','lx',U('LAN'),v='暹罗'),
 pol('vte','万象（1828年被灭）','lx',U('LAC'),v='暹罗'),
 pol('cps','占巴塞','lx',U('LAS','Stœng Trêng'),v='暹罗'),
 pol('khmer','柬埔寨（暹越共同宗主）','khm',[n for n in U('KHE') if n!='Stœng Trêng'],v='暹罗、越南'),
 pol('pattani','北大年','pat',U('DEEP'),v='暹罗'),
 pol('malay','马来属邦（吉打、吉兰丹、登嘉楼）','pat',U('MYN'),v='暹罗'),
 pol('maly','马来诸苏丹国与英属海峡殖民地','brit',U('MYR')),
 pol('burma','缅甸（贡榜王朝）','bur',U('MM')),
 pol('viet','越南（阮朝）','viet',U('VN')),
])
era(1867,1893,'殖民压力',[
 pol('siam','暹罗','ayu',SIAM_CORE+U('NEN','KHW','LANNA')),
 pol('laos','老挝诸邦（暹罗属国）','lx',U('LA','Stœng Trêng'),v='暹罗'),
 pol('pattani','北大年','pat',U('DEEP'),v='暹罗'),
 pol('malay','马来属邦','pat',U('MYN'),v='暹罗'),
 pol('fr','法属柬埔寨与交趾支那','fra',[n for n in U('KHE','VSO') if n!='Stœng Trêng']),
 pol('viet','越南（1883年起法国保护）','viet',U('VNO','VCN','VCS','VHI')),
 pol('burma','缅甸（1885年全境英属）','brit',U('MM')),
 pol('maly','英属马来（逐步扩展）','brit',U('MYR')),
])
era(1893,1909,'割地与改革',[
 pol('siam','暹罗','ayu',U('THA')),
 pol('lost1904','1904年割让','ayu',U('Xaignabouri')+[],v='暹罗'),
 pol('lost1904b','1904年割让','ayu',U('Champasak'),v='暹罗',clip='westmekong'),
 pol('lost1907','1907年割让','ayu',U('KHW'),v='暹罗'),
 pol('lost1909','1909年割让','ayu',U('MYN'),v='暹罗'),
 pol('fr','法属印度支那','fra',[n for n in U('VN','LA','KH') if n not in U('KHW','Xaignabouri','Champasak')]),
 pol('frc','法属印度支那','fra',U('Champasak'),sub=[],clip=None,east=True),
 pol('burma','英属缅甸','brit',U('MM')),
 pol('maly','英属马来','brit',U('MYR')),
])
era(1909,1940,'现代国界',[
 pol('siam','暹罗（1939年改名泰国）','ayu',U('THA')),
 pol('fr','法属印度支那','fra',U('VN','LA','KH')),
 pol('burma','英属缅甸','brit',U('MM')),
 pol('maly','英属马来','brit',U('MYR','MYN')),
])
era(1940,1946,'战争与扩张',[
 pol('thai','泰国','ayu',U('THA')),
 pol('occ','泰国暂占区（1941–1946）','ayu',U('Xaignabouri','KHW'),v='泰国'),
 pol('occ3','泰国暂占区（1943–1945）','ayu',U('MYN'),v='泰国'),
 pol('occ2','泰国暂占区（1941–1946）','ayu',U('Champasak'),v='泰国',clip='westmekong'),
 pol('fr','法属印支（日军控制）','jap',[n for n in U('VN','LA','KH') if n not in U('KHW','Xaignabouri','Champasak')]),
 pol('frc','法属印支（日军控制）','jap',U('Champasak'),east=True),
 pol('burma','缅甸（日军占领）','jap',U('MM')),
 pol('maly','马来亚（日军占领）','jap',U('MYR')),
])
era(1946,2026,'当代',[
 pol('thai','泰国','ayu',U('THA')),
 pol('mm','缅甸','bur',U('MM')),
 pol('la','老挝','lx',U('LA')),
 pol('kh','柬埔寨','khm',U('KH')),
 pol('vn','越南','viet',U('VN')),
 pol('my','马来西亚','mal',U('MYR','MYN')),
])
def mod(pols,ch):
    r=[]
    for p in pols:
        if p['id'] in ch:
            c=ch[p['id']]
            if c is None: continue
            p=dict(p); p.update(c)
            if p.get('v') is None: p.pop('v',None)
        r.append(p)
    return r
def ph(i,*items):
    base=E[i]['pols']; E[i]['phases']=[(y,mod(base,ch)) for y,ch in items]
ph(7,(1351,{'sukhothai':{'v':None,'name':'素可泰'}}),(1378,{}))
ph(9,(1558,{'ayut':{'v':None,'name':'阿瑜陀耶'}}),(1569,{}))
ph(11,(1767,{'lanna':{'name':'兰纳（缅甸属地）','v':'缅甸'},'laos':{'name':'老挝三国','v':None}}),(1775,{'laos':{'name':'老挝三国','v':None}}),(1778,{}))
SI={'v':None,'name':'暹罗'}; FR={'c':'fra','v':None,'name':'法属印度支那'}
ph(14,(1893,{'lost1904':SI,'lost1904b':SI,'lost1907':SI,'lost1909':SI}),(1904,{'lost1904':FR,'lost1904b':FR,'lost1907':SI,'lost1909':SI}),(1907,{'lost1904':FR,'lost1904b':FR,'lost1907':FR,'lost1909':SI}))
JF={'c':'jap','v':None,'name':'法属印支（日军控制）'}
ph(16,(1940,{'occ':JF,'occ2':JF,'occ3':{'c':'brit','v':None,'name':'英属马来'},'maly':{'c':'brit','name':'英属马来'},'burma':{'c':'brit','name':'英属缅甸'}}),(1941,{'occ3':{'c':'brit','v':None,'name':'英属马来'},'maly':{'c':'brit','name':'英属马来'},'burma':{'c':'brit','name':'英属缅甸'}}),(1942,{'occ3':{'c':'jap','v':None,'name':'马来亚（日军占领）'}}),(1943,{}))
EASTMEKONG=Polygon([(105.86,13),(108,13),(108,16.2),(105.86,16.2)])
out=[]
def feats_of(pols):
    feats=[]
    for p in pols:
        g=geom(p)
        if p.get('east'): g=g.intersection(EASTMEKONG)
        g=g.simplify(0.03,preserve_topology=True).buffer(0)
        if g.is_empty: print('EMPTY',p['id'],file=sys.stderr); continue
        big=max(g.geoms,key=lambda x:x.area) if g.geom_type=='MultiPolygon' else g
        lp=big.representative_point()
        props={k:v for k,v in p.items() if k not in('p','clip','sub','east')}
        props['lp']=[round(lp.x,2),round(lp.y,2)]
        props['area']=round(g.area,2)
        feats.append(dict(type='Feature',properties=props,geometry=rnd(mapping(g),2)))
    return feats
for e in E:
    d=dict(a=e['a'],b=e['b'],title=e['title'],features=feats_of(e['pols']))
    if 'phases' in e: d['phases']=[dict(a=y,features=feats_of(pp)) for y,pp in e['phases']]; d['features']=[]
    out.append(d)
# land & rivers & modern borders
cn=json.load(open(DL+'ne_50m_admin_0_countries.geojson'))
land=[];borders=[]
for f in cn['features']:
    g=shape(f['geometry']).buffer(0)
    if g.intersects(BB):
        gg=g.intersection(BB).simplify(0.015,preserve_topology=True)
        land.append(gg)
landu=unary_union(land).simplify(0.01)
for f in cn['features']:
    g=shape(f['geometry']).buffer(0)
    if g.intersects(BB) and f['properties']['ADM0_A3'] in ('THA','LAO','KHM','MMR','VNM','MYS','CHN','SGP','IDN','IND','BGD'):
        b=g.boundary.intersection(BB).simplify(0.015)
        borders.append(dict(type='Feature',properties={'a3':f['properties']['ADM0_A3']},geometry=rnd(mapping(b),2)))
rv=json.load(open(DL+'ne_10m_rivers_lake_centerlines.geojson'))
rivers=[]
for f in rv['features']:
    g=shape(f['geometry'])
    if g.intersects(BB) and (f['properties'].get('scalerank') or 99)<=8:
        rivers.append(dict(type='Feature',properties={'n':f['properties'].get('name'),'r':f['properties'].get('scalerank')},geometry=rnd(mapping(g.intersection(BB).simplify(0.01)),2)))
lk=json.load(open(DL+'ne_50m_lakes.geojson'))
lakes=[dict(type='Feature',properties={},geometry=rnd(mapping(shape(f['geometry']).simplify(0.01)),2)) for f in lk['features'] if shape(f['geometry']).intersects(BB)]
REGS=[('n',['LANNA']),('ne',['NES','NEN']),('c',['CEN','W','EAST','LOWN','PHB']),('s',['UPS','NST']),('deep',['DEEP'])]
regions=[]
for rid,gs in REGS:
    g=unary_union([P[n][1] for n in U(*gs)]).buffer(0.02).buffer(-0.02).simplify(0.03,preserve_topology=True)
    regions.append(dict(type='Feature',properties={'id':rid},geometry=rnd(mapping(g),2)))
geo=dict(land=dict(type='Feature',properties={},geometry=rnd(mapping(landu),2)),borders=borders,rivers=rivers,lakes=lakes,eras=out,regions=regions)
json.dump(geo,open(os.path.join(ROOT,'geo.json'),'w'),ensure_ascii=False,separators=(',',':'))
print('ok',[ (e['title'],len(e['features'])) for e in out])
