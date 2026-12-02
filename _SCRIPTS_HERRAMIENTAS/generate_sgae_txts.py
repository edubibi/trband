# -*- coding: utf-8 -*-
import os
import sys

output_dir = r"C:\Users\Usuario\Desktop\AUDACITy MIX\DISCO CHINO\LETRAS_SGAE_UTF8"
os.makedirs(output_dir, exist_ok=True)

# 14 Tracks Data
tracks = [
    {
        "num": "01",
        "title_en": "Dreams and Other Things",
        "title_zh": "梦境与余事",
        "pinyin": "Mèngjìng yǔ yúshì",
        "title_es": "Sueños y otras cosas",
        "duration": "04:24",
        "tipo": "INSTRUMENTAL / VOCALIZADA",
        "genero": "Worldbeat / Ambient Fusión",
        "is_instrumental": True,
        "desc": "Obra instrumental con vocalizaciones melismáticas etéreas (sin texto lingüístico). 100% Música."
    },
    {
        "num": "02",
        "title_en": "Keep a Place for You",
        "title_zh": "为你留一席地",
        "pinyin": "Wèi nǐ liú yī xí dì",
        "title_es": "Guardo un lugar para ti",
        "duration": "04:55",
        "tipo": "CANCIÓN CON LETRA",
        "genero": "Folk-Pop / Crossover Progresivo",
        "is_instrumental": False,
        "lyrics_en": """[Verse 1]
You leave your coat on the kitchen chair
A paper map folded beside the sink
I trace the road where the river bends
And name the towns that we didn’t reach

[Pre-Chorus]
The kettle clicks, the room holds still
Your old brass key turns in my hand

[Chorus]
Stay while the morning finds its shape
Stay till the dust lifts from the frame
I know the road can split in two
But I still keep a place for you

[Verse 2]
The station clock is seven minutes slow
A porter stacks the crates in rows
You tell me, “Take the southern train”
Then press a peach into my palm

[Pre-Chorus]
The platform hums beneath our shoes
I count the windows passing through

[Chorus]
Stay while the morning finds its shape
Stay till the dust lifts from the frame
I know the road can split in two
But I still keep a place for you

[Instrumental Break]

[Bridge]
No grand goodbye, no final speech
Just your blue cup beyond my reach
And in the drawer, beneath the twine
A note that says, “The choice was mine”

[Final Chorus]
Stay while the morning finds its shape
Stay till the dust lifts from the frame
The road has turned; I’m moving too
Still, I’ll keep a place for you

[Outro]
I’ll keep a place for you""",
        "lyrics_zh": """[Letra en Caracteres Chinos y Pinyin]
外套依然留在木椅上
Waitao yiran liu zai mu yi shang
水汽在窗前轻轻地荡
Shuiqi zai chuang qian qingqing de dang
看着河流拐弯的地方
Kanzhe heliu guaiwan de difang
轻声唤着有你的远方
Qingsheng huanzhe you ni de yuanfang

水壶响了，屋里很静
Shuihu xiangle, wu li hen jing
铜钥匙还握在手心
Tong yaoshi hai wo zai shouxin

留下来，直到晨光亮起
Liu xialai, zhidao chenguang liang qi
留下来，微风拂过旧画里
Liu xialai, weifeng fuguo jiu hua li
就算长路分成了两边
Jiusuan changlu fencheng le liang bian
我依然，为你留一席地
Wo yiran, wei ni liu yi xi di

为你留一席地
Wei ni liu yi xi di""",
        "lyrics_es": """[Traducción Oficial al Español para Depósito SGAE]
Dejas tu abrigo en la silla de la cocina.
Un mapa de papel doblado junto al fregadero.
Trazo el camino donde se curva el río
y nombro las ciudades a las que nunca llegamos.

La tetera hace clic, la habitación se aquieta.
Tu vieja llave de latón gira en mi mano.

Quédate mientras la mañana toma forma.
Quédate hasta que el polvo se levante del marco.
Sé que el camino puede dividirse en dos,
pero aún guardo un lugar para ti.

El reloj de la estación lleva siete minutos de retraso.
Un mozo apila las cajas en filas.
Me dices: "Toma el tren del sur",
y luego presionas un melocotón en mi palma.

El andén murmura bajo nuestros zapatos.
Cuento las ventanas que van pasando.

Quédate mientras la mañana toma forma...
Sé que el camino puede dividirse en dos,
pero aún guardo un lugar para ti.

Sin grandes adioses, sin discursos finales.
Solo tu taza azul fuera de mi alcance.
Y en el cajón, bajo la cuerda,
una nota que dice: "La elección fue mía".

Quédate mientras la mañana toma forma...
El camino ha dado un giro; yo también me muevo.
Aun así, guardaré un lugar para ti.
Guardaré un lugar para ti."""
    },
    {
        "num": "03",
        "title_en": "Oriental Pagoda",
        "title_zh": "东方宝塔",
        "pinyin": "Dōngfāng bǎotǎ",
        "title_es": "Pagoda Oriental",
        "duration": "03:53",
        "tipo": "INSTRUMENTAL / VOCALIZADA",
        "genero": "Ambient Étnico / Worldbeat",
        "is_instrumental": True,
        "desc": "Obra instrumental con Guzheng, sintetizadores y vocalizaciones femeninas melismáticas (sin texto). 100% Música."
    },
    {
        "num": "04",
        "title_en": "Hold the Measure",
        "title_zh": "持节 (把握分寸)",
        "pinyin": "Chí jié (Bǎwò fēncùn)",
        "title_es": "Mantén la medida",
        "duration": "03:51",
        "tipo": "CANCIÓN CON LETRA",
        "genero": "Art-Pop Sincopado / Sophisti-Pop",
        "is_instrumental": False,
        "lyrics_en": """[Chorus]
Hold the measure—hold it crooked
Turn the pattern, turn it loose
Keep the hinge from ever settling
Keep the hinge from ever settling

[Verse 1]
I filed a complaint against Tuesday
It keeps arriving with the same three keys
You took the form and ate the corner
Then asked me which way the numbers lean

[Verse 2]
Not yet
Not now
The clock has learned to count in fives
I take the long way through the kitchen
While you conduct the cutlery
With one small twitch of your left hand

[Chorus]
Hold the measure—hold it sideways
Turn the pattern, turn it loose
Keep the hinge from ever settling
Keep the hinge from ever settling

[Bridge]
A paper kite is running payroll
The stapler says it’s owed a week
We let the strange accounts keep growing
And never ask the sums to speak

[Outro]
Hold the measure—hold it humming
Turn the pattern, turn it loose
Then let the odd count carry on""",
        "lyrics_zh": """[Letra en Caracteres Chinos y Pinyin]
把握分寸，莫失方寸
Bǎwò fēncùn, mò shī fāngcùn
打破常规，顺其自然
Dǎpò chángguī, shùnqízìrán
莫让门轴生锈停滞
Mò ràng ménzhóu shēngxiù tíngzhì
莫让心绪凝固不前
Mò ràng xīnxù nínggù bù qián

星期二悄然又至
Xīngqī'èr qiǎorán yòu zhì
带着相同的钥匙
Dàizhe xiāngtóng de yàoshi
你微笑着撕开纸角
Nǐ wēixiàozhe sī kāi zhǐ jiǎo
问我数字向何方倾斜
Wèn wǒ shùzì xiàng héfāng qīngxié

尚未到时，莫急于此
Shàngwèi dào shí, mò jí yú cǐ
时钟以五为节拍
Shízhōng yǐ wǔ wèi jiépāi
我穿行于宁静的厅堂
Wǒ chuānxíng yú níngjìng de tīngtáng
看你指尖轻动，指挥时光
Kàn nǐ zhǐjiān qīng dòng, zhǐhuī shíguāng

把握分寸，随风而舞
Bǎwò fēncùn, suí fēng ér wǔ
让奇特的节拍悠然前行
Ràng qítè de jiépāi yōurán qiánxíng""",
        "lyrics_es": """[Traducción Oficial al Español para Depósito SGAE]
Mantén la medida, mantenla ladeada.
Gira el patrón, déjalo libre.
Evita que el gozne se asiente para siempre.
Evita que la bisagra se quede fija.

Presenté una queja contra el martes:
sigue llegando con las mismas tres llaves.
Tomaste el formulario y mordiste la esquina,
luego me preguntaste hacia dónde se inclinan los números.

Aún no.
Ahora no.
El reloj ha aprendido a contar de cinco en cinco.
Tomo el camino largo por la cocina
mientras tú diriges los cubiertos
con un leve movimiento de tu mano izquierda.

Mantén la medida, mantenla de costado.
Gira el patrón, déjalo libre.
Evita que el gozne se asiente para siempre.

Una cometa de papel gestiona las nóminas,
la grapadora dice que se le debe una semana.
Dejamos que las cuentas extrañas sigan creciendo
y nunca le pedimos a las sumas que hablen.

Mantén la medida, mantenla vibrando.
Gira el patrón, déjalo libre.
Y deja que la cuenta impar continúe."""
    },
    {
        "num": "05",
        "title_en": "Paper Lantern River",
        "title_zh": "纸灯之河",
        "pinyin": "Zhǐdēng zhī hé",
        "title_es": "El río de los farolillos de papel",
        "duration": "04:22",
        "tipo": "CANCIÓN CON LETRA",
        "genero": "Art-Pop / Rock Progresivo Lírico",
        "is_instrumental": False,
        "lyrics_en": """[Verse 1]
You keep your keys in a porcelain bowl
By the cracked blue sink, by the window frame
I watch the water cut silver paths
Through the limestone rocks where we left our names

[Pre-Chorus]
The lantern flutters, the wax runs slow
A breath of cedar from the mountain pass
I know the morning will take what it takes
And leave the gravel in the riverbed

[Chorus]
Lead me through
Lead me through
I can hear your heart in the bamboo
Lead me through
Lead me through
Don't leave me standing at the break of you

[Verse 2]
The ferryman nods with his hat pulled down
He doesn't ask what we left behind
Two copper coins on the polished wood
And the current turns with an easy mind

[Pre-Chorus]
The lantern flutters, the wax runs slow
A breath of cedar from the mountain pass
I know the morning will take what it takes
And leave the gravel in the riverbed

[Chorus]
Lead me through
Lead me through
I can hear your heart in the bamboo
Lead me through
Lead me through
Don't leave me standing at the break of you

[Bridge]
If you go, go slow
Let me learn the shape
Of the door you made
In the middle of the day

I won't call it gone
If it still has breath
I will follow that thread
Till the last note left

[Chorus]
Lead me through
Lead me through
I can hear your heart in the bamboo
Lead me through
Lead me through
Don't leave me standing at the break of you""",
        "lyrics_zh": """[Letra en Caracteres Chinos y Pinyin]
瓷碗中留着你的钥匙
Cí wǎn zhōng liúzhe nǐ de yàoshi
窗台前映着水波潋滟
Chuāngtái qián yìngzhe shuǐbō liànyàn
溪水切开青石的银光
Xīshuǐ qiē kāi qīngshí de yínguāng
那是我们刻下的名字
Nà shì wǒmen kè xià de míngzì

纸灯微摇，红蜡缓淌
Zhǐ dēng wēi yáo, hóng là huǎn tǎng
山隘吹来杉木的幽香
Shān ài chuī lái shānmù de yōuxiāng
晨光将取走当取之物
Chénguāng jiāng qǔ zǒu dāng qǔ zhī wù
唯留河床碎石安详
Wéi liú héchuáng suìshí ānxiáng

引我前行，渡我过河
Yǐn wǒ qiánxíng, dù wǒ guò hé
竹林深处听见你心跳
Zhúlín shēn chù tīngjiàn nǐ xīntiào
引我前行，随你而去
Yǐn wǒ qiánxíng, suí nǐ ér qù
莫留我独立黎明之岸
Mò liú wǒ dúlì límíng zhī àn""",
        "lyrics_es": """[Traducción Oficial al Español para Depósito SGAE]
Guardas tus llaves en un cuenco de porcelana
junto al fregadero azul agrietado, junto a la ventana.
Miro el agua abrir senderos de plata
a través de las rocas calizas donde dejamos nuestros nombres.

El farolillo tiembla, la cera corre despacio.
Un soplo de cedro desde el paso de montaña.
Sé que la mañana se llevará lo que tenga que llevarse
y dejará la grava en el cauce del río.

Guíame a través.
Guíame a través.
Puedo oír tu corazón en el bambú.
Guíame a través.
No me dejes varado en el punto donde te quiebras.

El barquero asiente con el sombrero calado,
no pregunta qué dejamos atrás.
Dos monedas de cobre sobre la madera pulida
y la corriente gira con calma sosegada.

Si te vas, ve despacio.
Déjame aprender la forma
de la puerta que abriste
en mitad del día.

No diré que se ha ido
mientras aún conserve el aliento.
Seguiré ese hilo
hasta la última nota que quede.

Guíame a través...
Puedo oír tu corazón en el bambú."""
    },
    {
        "num": "06",
        "title_en": "In the Warmth of the Yangtze River",
        "title_zh": "长江温存",
        "pinyin": "Chángjiāng de wēncún",
        "title_es": "La calidez del Río Yangtsé",
        "duration": "04:12",
        "tipo": "INSTRUMENTAL / VOCALIZADA",
        "genero": "Worldbeat Ceremonial / Fusión Étnica",
        "is_instrumental": True,
        "desc": "Obra instrumental ceremonial con Guzheng, EWI, percusión y coros vocales rítmicos en staccato (sin texto). 100% Música."
    },
    {
        "num": "07",
        "title_en": "I Remain",
        "title_zh": "我依然在 (我心犹在)",
        "pinyin": "Wǒ yīrán zài",
        "title_es": "Yo permanezco",
        "duration": "06:16",
        "tipo": "CANCIÓN CON LETRA",
        "genero": "Crossover Prog / Balada Reflexiva",
        "is_instrumental": False,
        "lyrics_en": """[Verse 1]
You left your blue coat on the stair
The rain kept tapping at the pane
I found your note beneath the chair
Folded once, then folded again

[Pre-Chorus]
I read the words, I let them land
No grand excuse, no last demand

[Chorus]
I won’t wear your leaving like a name
I won’t make a home inside the blame
You can take the key, you can take the frame
I’m still here, and I remain

[Verse 2]
The kettle clicked at half past five
Your coffee cup was rinsed and dry
I watched the morning bus arrive
And let it carry one more goodbye

[Pre-Chorus]
The truth is plain, the room is still
I keep my heart; I keep my will

[Chorus]
I won’t wear your leaving like a name
I won’t make a home inside the blame
You can take the key, you can take the frame
I’m still here, and I remain

[Bridge]
If every door can close behind me
I can choose the road ahead
No need to turn your silence into
Something I must keep instead

[Final Chorus]
I won’t wear your leaving like a name
I won’t make a home inside the blame
You can take the key, you can take the frame
I’m still here, and I remain
I’m still here, and I remain""",
        "lyrics_zh": """[Letra en Caracteres Chinos y Pinyin]
蓝大衣留在楼梯旁
Lán dàyī liú zài lóutī páng
雨点敲打着窗玻璃
Yǔdiǎn qiāodǎzhe chuāng bōlí
椅子下找到你的信
Yǐzi xià zhǎodào nǐ de xìn
折了一次，又折一次
Zhéle yīcì, yòu zhéle yīcì

读完字句，任其沉淀
Dú wán zìjù, rèn qí chéndiàn
无需借口，亦无奢求
Wúxū jièkǒu, yì wú shēqiú

我不会将离别当作名字
Wǒ bù huì jiāng líbié dàngzuò míngzì
不会在自责中筑起高墙
Bù huì zài zìzé zhōng zhù qǐ gāo qiáng
你可以带走钥匙与镜框
Nǐ kěyǐ dài zǒu yàoshi yǔ jìngkuāng
我仍在此，我心犹在
Wǒ réng zài cǐ, wǒ xīn yóu zài

我仍在此，我依然在
Wǒ réng zài cǐ, wǒ yīrán zài""",
        "lyrics_es": """[Traducción Oficial al Español para Depósito SGAE]
Dejaste tu abrigo azul en la escalera.
La lluvia siguió golpeando el cristal.
Encontré tu nota debajo de la silla,
doblada una vez, y vuelta a doblar.

Leí las palabras, dejé que reposaran.
Sin grandes excusas, sin últimas exigencias.

No llevaré tu partida como si fuera mi nombre.
No construiré un hogar dentro de la culpa.
Puedes llevarte la llave, puedes llevarte el marco:
yo sigo aquí, y permanezco.

La tetera hizo clic a las cinco y media.
Tu taza de café estaba enjuagada y seca.
Vi llegar el autobús de la mañana
y dejé que se llevara un adiós más.

La verdad es clara, la habitación está en calma.
Conservo mi corazón; conservo mi voluntad.

No llevaré tu partida como si fuera mi nombre.
No construiré un hogar dentro de la culpa.
Puedes llevarte la llave, puedes llevarte el marco:
yo sigo aquí, y permanezco.

Si cada puerta puede cerrarse tras de mí,
puedo elegir el camino que tengo por delante.
No hay necesidad de convertir tu silencio
en algo que deba guardar en mi interior.

Yo sigo aquí, y permanezco.
Yo sigo aquí, y permanezco."""
    },
    {
        "num": "08",
        "title_en": "Angular A Minor",
        "title_zh": "稜角a小调",
        "pinyin": "Léngjiǎo A xiǎodiào",
        "title_es": "La menor angular",
        "duration": "04:12",
        "tipo": "INSTRUMENTAL / VOCALIZADA",
        "genero": "Ethno-Ambient / Prog Contemplativo",
        "is_instrumental": True,
        "desc": "Obra instrumental con Guzheng, EWI solista, teclados atmosféricos y capas vocales melismáticas. 100% Música."
    },
    {
        "num": "09",
        "title_en": "Spanish Misty Guzheng",
        "title_zh": "西班牙迷雾古筝",
        "pinyin": "Xībānyá mǐwù gǔzhēng",
        "title_es": "Guzheng en la bruma española",
        "duration": "04:27",
        "tipo": "INSTRUMENTAL / VOCALIZADA",
        "genero": "Ambient Chillout / Coda Meditativa",
        "is_instrumental": True,
        "desc": "Obra instrumental meditativa con Guzheng, EWI y percusión vocal rítmica downtempo. 100% Música."
    },
    {
        "num": "10",
        "title_en": "Li Ann, My Sunshine",
        "title_zh": "丽安，我的阳光",
        "pinyin": "Lì'ān, wǒ de yángguāng",
        "title_es": "Li Ann, mi rayo de sol",
        "duration": "05:34",
        "tipo": "CANCIÓN CON LETRA",
        "genero": "Sophisti-Pop / Crossover Optimista",
        "is_instrumental": False,
        "lyrics_en": """[Verse 1]
Li Ann walks in
And the room gets gold
Morning on her skin
Like a story told
When she smiles at me
My whole world leans
Like the day said yes
Before it had seen

[Pre-Chorus]
And I don’t need much
Just that look in her eyes
One little touch
And the dark feels light

[Chorus]
Li Ann, my sunshine
You pull me through
Li Ann, my sunshine
That’s all you do
Bright as the first light
Soft as the sea
Li Ann, my sunshine
You shine on me (you shine on me)

[Verse 2]
She leaves pink traces
On my worried mind
Makes the hard days easy
And the hard times kind
Even rainy streets
Turn warm and new
When she laughs out loud
Like she always do

[Pre-Chorus]
And I don’t need much
Just that look in her eyes
One little touch
And the dark feels light

[Chorus]
Li Ann, my sunshine
You pull me through
Li Ann, my sunshine
That’s all you do
Bright as the first light
Soft as the sea
Li Ann, my sunshine
You shine on me (you shine on me)

[Outro]
You shine on me
Li Ann, my sunshine
You shine on me""",
        "lyrics_zh": """[Letra en Caracteres Chinos y Pinyin]
丽安款款走来
Lì'ān kuǎnkuǎn zǒu lái
满室洒满金色光彩
Mǎn shì sǎ mǎn jīnsè guāngcǎi
晨光落在她的肌肤
Chénguāng luò zài tā de jīfū
如动人的诗篇展开
Rú dòngrén de shīpiān zhǎnkāi
当她对我微笑
Dāng tā duì wǒ wēixiào
整个世界为之倾倒
Zhěnggè shìjiè wéi zhī qīngdǎo

我所求不多
Wǒ suǒ qiú bù duō
只愿见她眼中的光芒
Zhǐ yuàn jiàn tā yǎnzhōng de guāngmáng
轻轻一触
Qīng qīng yī chù
黑暗便化作光明
Hēi'àn biàn huà zuò guāngmíng

丽安，我的阳光
Lì'ān, wǒ de yángguāng
你伴我渡过长夜
Nǐ bàn wǒ dùguò chángyè
丽安，我的阳光
Lì'ān, wǒ de yángguāng
如初升曙光般灿烂
Rú chū shēng shǔguāng bān cànlàn
如大海般温柔
Rú dàhǎi bān wēnróu
你照耀着我
Nǐ zhàoyàozhe wǒ""",
        "lyrics_es": """[Traducción Oficial al Español para Depósito SGAE]
Li Ann entra
y la habitación se vuelve dorada.
La mañana sobre su piel
es como una historia contada.
Cuando me sonríe,
todo mi mundo se inclina,
como si el día hubiera dicho que sí
antes de haber visto nada.

Y no necesito mucho,
solo esa mirada en sus ojos.
Un pequeño toque
y la oscuridad se vuelve luz.

Li Ann, mi rayo de sol,
tú me sacas adelante.
Li Ann, mi rayo de sol,
eso es todo lo que haces.
Brillante como la primera luz,
suave como el mar.
Li Ann, mi rayo de sol,
brillas sobre mí.

Ella deja huellas rosadas
en mi mente preocupada.
Hace fáciles los días difíciles
y amables los tiempos duros.
Incluso las calles lluviosas
se vuelven cálidas y nuevas
cuando se ríe a carcajadas
como siempre hace.

Tú brillas sobre mí,
Li Ann, mi rayo de sol."""
    },
    {
        "num": "11",
        "title_en": "Pause Before the Rain",
        "title_zh": "雨前伫足",
        "pinyin": "Yǔ qián zhùzú",
        "title_es": "Pausa antes de la lluvia",
        "duration": "05:41",
        "tipo": "CANCIÓN CON LETRA",
        "genero": "Art-Pop / Prog Pastoral",
        "is_instrumental": False,
        "lyrics_en": """[Verse 1]
You leave the kettle by the sink
A chipped blue cup beside the note
The morning gathers at the glass
I read your careful, slanted quote

[Pre-Chorus]
One small mark beside the date
One door left open, one held breath
I count the steps from room to room
And find your coat still keeping shape

[Chorus]
Stay where the road bends out of sight
Stay while the compass turns again
I know the measure of your stride
I know the pause before the rain

[Verse 2]
The train pulls silver through the fields
A paper ticket warms my hand
You named the station on the back
In ink that blurs but still can stand

[Pre-Chorus]
One small mark beside the date
One door left open, one held breath
I count the steps from room to room
And find your coat still keeping shape

[Chorus]
Stay where the road bends out of sight
Stay while the compass turns again
I know the measure of your stride
I know the pause before the rain

[Bridge]
If distance is a measured line
Then let it bend around the years
I’ll keep the place beside the door
And leave the kettle where it was

[Final Chorus]
Stay where the road bends out of sight
Stay while the compass turns again
I know the measure of your stride
I know the pause before the rain
The window holds the changing sky
The cup is waiting by the sink

[Outro]
I leave the porch light where it is
And let the morning take its time""",
        "lyrics_zh": """[Letra en Caracteres Chinos y Pinyin]
水壶留在水槽旁
Shuǐhú liú zài shuǐcáo páng
青花小杯挨着字条
Qīnghuā xiǎo bēi āizhe zìtiáo
晨光凝聚在玻璃窗上
Chénguāng níngjù zài bōlí chuāng shàng
我轻读你工整的字句
Wǒ qīng dú nǐ gōngzhěng de zìjù

日期旁有淡淡的印记
Rìqī páng yǒu dàndàn de yìnjì
门儿微敞，屏息静气
Mén ér wēi chǎng, bǐngxī jìngqì
丈量着房间的步子
Zhàngliángzhe fángjiān de bùzi
你大衣依然留存模样
Nǐ dàyī yīrán liúcún múyàng

停在长路拐弯的尽头
Tíng zài cháng lù guǎi wān de jìntóu
等那罗盘再次回转
Děng nà luópán zàicì huízhuǎn
我深知你步伐的节奏
Wǒ shēnzhī nǐ bùfá de jiézòu
我懂得暴雨前的静默
Wǒ dǒngdé bàoyǔ qián de jìngmò""",
        "lyrics_es": """[Traducción Oficial al Español para Depósito SGAE]
Dejas la tetera junto al fregadero,
una taza azul desportillada junto a la nota.
La mañana se reúne en el cristal;
leo tu cita inclinada y cuidadosa.

Una pequeña marca junto a la fecha,
una puerta entreabierta, un aliento contenido.
Cuento los pasos de habitación en habitación
y encuentro tu abrigo aún conservando su forma.

Quédate donde el camino se pierde de vista.
Quédate mientras la brújula vuelve a girar.
Conozco la medida de tu zancada;
conozco la pausa antes de la lluvia.

El tren avanza plateado entre los campos,
un billete de papel calienta mi mano.
Escribiste el nombre de la estación al dorso
con tinta que se borra pero que aún resiste.

Si la distancia es una línea medida,
déjala curvarse alrededor de los años.
Guardaré el lugar junto a la puerta
y dejaré la tetera donde estaba.

Quédate donde el camino se pierde de vista...
Conozco la pausa antes de la lluvia.
Dejo la luz del porche encendida
y dejo que la mañana se tome su tiempo."""
    },
    {
        "num": "12",
        "title_en": "Where the Pieces Fell",
        "title_zh": "碎片散落之处",
        "pinyin": "Suìpiàn sànluò zhī chù",
        "title_es": "Donde cayeron los pedazos",
        "duration": "04:53",
        "tipo": "CANCIÓN CON LETRA",
        "genero": "Art-Pop Progresivo / Catarsis Rítmica",
        "is_instrumental": False,
        "lyrics_en": """[Verse 1]
You left your coat beside the stairs,
A silver button caught the light.
I held the silence in my hands
And named it something close to right.

[Pre-Chorus]
But every careful word I saved
Was just a lock without a key.
I won't keep shrinking to the shape
You said was easiest to see.

[Chorus]
I can stand where the pieces fell,
I can tell my own truth well.
Take your version, take your spell—
I am more than what you tell.

[Verse 2]
The kitchen clock skipped half a beat,
Your note was folded into four.
I read it once, then let it lie;
I don't live there anymore.

[Pre-Chorus]
No grand apology can turn
A closed hand into something kind.
I kept the lesson, left the blame,
And took my name back from your mind.

[Chorus]
I can stand where the pieces fell,
I can tell my own truth well.
Take your version, take your spell—
I am more than what you tell.

[Bridge]
If you meet me in the doorway,
You will find me standing straight.
I can wish you well and still refuse
To call your leaving fate.

[Final Chorus]
I can stand where the pieces fell,
I can tell my own truth well.
Take your version, take your spell—
I am more than what you tell.
I am more than what you tell.""",
        "lyrics_zh": """[Letra en Caracteres Chinos y Pinyin]
楼梯旁留着你的大衣
Lóutī páng liúzhe nǐ de dàyī
银色纽扣在晨光中闪耀
Yínsè niǔkòu zài chénguāng zhōng shǎnyào
我将静默捧在手心
Wǒ jiāng jìngmò pěng zài shǒuxīn
为它寻一个心安的名字
Wèi tā xún yīgè xīn'ān de míngzì

我悉心珍藏的字字句句
Wǒ xīxīn zhēncáng de zì zì jù jù
不过是没有钥匙的铁锁
Bùguò shì méiyǒu yàoshi de tiě suǒ
我不再蜷缩于你眼中
Wǒ bù zài quánsuō yú nǐ yǎnzhōng
那最容易被看透的模样
Nà zuì róngyì bèi kàntòu de múyàng

我立于碎片散落之处
Wǒ lì yú suìpiàn sànluò zhī chù
我能坦然倾诉自己的真实
Wǒ néng tǎnrán qīngsù zìjǐ de zhēnshí
带走你的版本，带走你的咒语
Dài zǒu nǐ de bǎnběn, dài zǒu nǐ de zhòuyǔ
我远比你口中所言更为辽阔
Wǒ yuǎn bǐ nǐ kǒuzhōng suǒ yán gèng wéi liáokuò""",
        "lyrics_es": """[Traducción Oficial al Español para Depósito SGAE]
Dejaste tu abrigo junto a las escaleras,
un botón plateado atrapó la luz.
Sostuve el silencio en mis manos
y lo llamé algo cercano a lo correcto.

Pero cada palabra cuidadosa que guardé
era solo una cerradura sin llave.
No seguiré encogiéndome a la forma
que decías que era la más fácil de ver.

Puedo ponerme en pie donde cayeron los pedazos,
puedo contar bien mi propia verdad.
Llévate tu versión, llévate tu hechizo:
yo soy mucho más de lo que tú cuentas.

El reloj de la cocina se saltó medio latido,
tu nota estaba doblada en cuatro.
La leí una vez, y luego la dejé estar;
yo ya no vivo allí.

Ninguna gran disculpa puede convertir
una mano cerrada en algo amable.
Me quedé con la lección, dejé la culpa,
y recuperé mi nombre de tu mente.

Puedo ponerme en pie donde cayeron los pedazos,
puedo contar bien mi propia verdad.
Si me encuentras en el umbral,
me encontrarás erguido.
Puedo desearte lo mejor y aun así negarme
a llamar destino a tu partida.

Yo soy mucho más de lo que tú cuentas."""
    },
    {
        "num": "13",
        "title_en": "The Turning of the Tide",
        "title_zh": "潮汐回转",
        "pinyin": "Cháoxī huízhuǎn",
        "title_es": "El cambio de la marea",
        "duration": "05:51",
        "tipo": "CANCIÓN CON LETRA",
        "genero": "Sophisti-Prog / Canción de Transición",
        "is_instrumental": False,
        "lyrics_en": """[Verse 1]
You left your coat beside the door
The rain still darkens one sleeve
I keep the kettle on too long
And count the cups we didn’t leave

[Pre-Chorus]
The old clock skips a beat at noon
Your note is folded by the spoon

[Chorus]
Stay for the turning of the tide
Stay till the first train clears the bay
I’ve got a room with room to spare
And one more honest thing to say

[Verse 2]
The market shutters rattle down
A red scarf catches on the rail
I take the long way past the pier
And let the harbor tell its tale

[Pre-Chorus]
The old clock skips a beat at noon
Your note is folded by the spoon

[Chorus]
Stay for the turning of the tide
Stay till the first train clears the bay
I’ve got a room with room to spare
And one more honest thing to say

[Bridge]
If all we held was borrowed time
Then let it end without a lie
No grand goodbye, no final scene
Just leave the key where it has been

[Final Chorus]
Stay for the turning of the tide
Stay till the first train clears the bay
I’ve got a room with room to spare
And one more honest thing to say

[Outro]
The kettle cools, the clocks move on
Your coat is dry; the day is gone""",
        "lyrics_zh": """[Letra en Caracteres Chinos y Pinyin]
门旁留着你的外套
Mén páng liúzhe nǐ de wàitào
雨水依然浸湿半边衣袖
Yǔshuǐ yīrán jìn shī bànbiān yīxiù
水壶在炉上煮了太久
Shuǐhú zài lú shàng zhǔle tài jiǔ
数着我们未曾留下的茶杯
Shùzhe wǒmen wèicéng liú xià de chábēi

老钟在正午漏走了一拍
Lǎo zhōng zài zhèngwǔ lòu zǒule yī pāi
字条叠好放在茶匙边
Zìtiáo dié hǎo fàng zài cháchí biān

留下来，等待潮汐回转
Liú xiàlái, děngdài cháoxī huízhuǎn
留下来，直到晨班列车驶过海湾
Liú xiàlái, zhídào chén bān lièchē shǐguò hǎiwān
我这屋里尚有余裕
Wǒ zhè wū li shàng yǒu yúyù
尚有一句由衷的话向你倾诉
Shàng yǒu yījù yóuzhōng de huà xiàng nǐ qīngsù""",
        "lyrics_es": """[Traducción Oficial al Español para Depósito SGAE]
Dejaste tu abrigo junto a la puerta,
la lluvia todavía oscurece una manga.
Dejo la tetera encendida demasiado tiempo
y cuento las tazas que no dejamos.

El viejo reloj se salta un latido al mediodía,
tu nota está doblada junto a la cuchara.

Quédate para el cambio de la marea.
Quédate hasta que el primer tren despeje la bahía.
Tengo una habitación con espacio de sobra
y una cosa honesta más que decir.

Las persianas del mercado se bajan con estruendo,
una bufanda roja se engancha en la barandilla.
Tomo el camino largo pasando el muelle
y dejo que el puerto cuente su historia.

Si todo lo que tuvimos fue tiempo prestado,
entonces que termine sin una mentira.
Sin grandes adioses, sin escena final:
solo deja la llave donde ha estado siempre.

Quédate para el cambio de la marea...
La tetera se enfría, los relojes siguen su marcha.
Tu abrigo está seco; el día se ha ido."""
    },
    {
        "num": "14",
        "title_en": "A Single Spanish Step",
        "title_zh": "一步西风 (西班牙一步)",
        "pinyin": "Xībānyá yī bù",
        "title_es": "Un solo paso español",
        "duration": "03:32",
        "tipo": "INSTRUMENTAL / VOCALIZADA",
        "genero": "Worldbeat Ambiental / Prog Meditativo",
        "is_instrumental": True,
        "desc": "Obra instrumental de cierre inspirada en el Tao Te Ching ('千里之行 始于足下'). Guzheng, EWI lírico, bajo y vocalizaciones suspendidas. 100% Música."
    }
]

# Write individual files and master file
master_lines = [
    "=" * 80,
    "SGAE — REPOSITORIO OFICIAL DE TEXTOS Y FICHAS DE REGISTRO",
    "Álbum: A Journey of a Thousand Miles Begins with a Single Step (千里之行 始于足下)",
    "Autor, Compositor y Productor: Eduardo Ramírez de Cartagena (SGAE Nº 29.751)",
    "Sello: Khem Aura Records | Artista: The Research Band (TRBAND)",
    "Formato: Archivo de texto plano UTF-8 (Compatible 100% con Bloc de notas y Portal SGAE)",
    "=" * 80,
    ""
]

for t in tracks:
    filename = f"Track_{t['num']}_{t['title_en'].replace(' ', '_').replace(',', '').replace('(', '').replace(')', '')}.txt"
    filepath = os.path.join(output_dir, filename)
    
    lines = [
        "=" * 80,
        f"FICHA DE REGISTRO SGAE — PISTA {t['num']}: {t['title_en'].upper()}",
        "=" * 80,
        f"- TÍTULO PRINCIPAL (SGAE): {t['title_en']}",
        f"- TÍTULO EN MANDARÍN: {t['title_zh']} ({t['pinyin']})",
        f"- TÍTULO EN ESPAÑOL: {t['title_es']}",
        f"- TIPO DE OBRA: {t['tipo']}",
        f"- GÉNERO / ESTILO: {t['genero']}",
        f"- DURACIÓN: {t['duration']}",
        "- AUTOR DE LA MÚSICA: Eduardo Ramírez de Cartagena (100%)",
        f"- AUTOR DE LA LETRA: {'Eduardo Ramírez de Cartagena (100%)' if not t['is_instrumental'] else 'NO APLICA (Obra 100% Instrumental)'}",
        "-" * 80,
        ""
    ]
    
    if t["is_instrumental"]:
        lines.append("[OBSERVACIONES PARA EL REGISTRO EN SGAE]")
        lines.append(t["desc"])
        lines.append("")
        lines.append("En el portal de autores SGAE, selecciona: 'Obra Instrumental' (100% Derechos de Música).")
        lines.append("No requiere depósito de texto lingüístico.")
    else:
        lines.append("================================================================================")
        lines.append("1. LETRA ORIGINAL EN INGLÉS (Tal como está cantada en el álbum)")
        lines.append("================================================================================")
        lines.append(t["lyrics_en"])
        lines.append("")
        lines.append("================================================================================")
        lines.append("2. LETRA EN CARACTERES CHINOS Y FONÉTICA PINYIN (Para SGAE / Taihe / China)")
        lines.append("================================================================================")
        lines.append(t["lyrics_zh"])
        lines.append("")
        lines.append("================================================================================")
        lines.append("3. TRADUCCIÓN OFICIAL AL ESPAÑOL (Para depósito legal en SGAE)")
        lines.append("================================================================================")
        lines.append(t["lyrics_es"])
        
    lines.append("")
    lines.append("=" * 80)
    lines.append("Autor: Eduardo Ramírez de Cartagena (SGAE Nº 29.751)")
    lines.append("=" * 80)
    
    content = "\n".join(lines)
    
    # Save individual file in UTF-8 with BOM for 100% flawless Windows Notepad compatibility
    with open(filepath, "w", encoding="utf-8-sig") as f:
        f.write(content)
        
    master_lines.append(content)
    master_lines.append("\n\n" + "#" * 80 + "\n\n")

# Save Master File
master_path = os.path.join(output_dir, "00_TODAS_LAS_LETRAS_DISCO_CHINO_SGAE.txt")
with open(master_path, "w", encoding="utf-8-sig") as f:
    f.write("\n".join(master_lines))

print(f"OK: Generados los 14 archivos individuales + el archivo maestro en:\n{output_dir}")

