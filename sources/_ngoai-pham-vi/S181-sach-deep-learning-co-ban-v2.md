<!-- source: S181 | 06-TAI-LIEU-THAM-KHAO/Sach-va-giao-trinh/Sách Deep Learning cơ bản - v2.pdf -->
# [S181] Sách Deep Learning cơ bản - v2.pdf

Copyright©2019NguyễnThanhTuấn
NTTUAN8.COM
TheLegrandOrangeBookTemplatebyMathiasLegrandisused
ThebookcoverisdesignedbyNguyễnThanhTú
Version2,lastupdate,August2020

3
Lời mở đầu
Giới thiệu về Deep Learning
Những năm gần đây, AI - Artificial Intelligence (Trí Tuệ Nhân Tạo), và cụ thể hơn là Machine
Learning(MáyHọc)nổilênnhưmộtminhchứngcủacuộccáchmạngcôngnghiệplầnthứtư(1-
độngcơhơinước,2-nănglượngđiện,3-côngnghệthôngtin).AIhiệndiệntrongmọilĩnhvực
củađờisốngconngười,từkinhtế,giáodục,ykhoachođếnnhữngcôngviệcnhà,giảitríhaythậm
chílàtrongquânsự.NhữngứngdụngnổibậttrongviệcpháttriểnAIđếntừnhiềulĩnhvựcđểgiải
quyếtnhiềuvấnđềkhácnhau.NhưngnhữngđộtpháphầnnhiềuđếntừDeepLearning(họcsâu)-
mộtmảngnhỏđangmởrộngdầnđếntừngloạicôngviệc,từđơngiảnđếnphứctạp.DeepLearning
đãgiúpmáytínhthựcthinhữngviệctưởngchừngnhưkhôngthểvào15nămtrước:phânloạicả
ngànvậtthểkhácnhautrongcácbứcảnh,tựtạochúthíchchoảnh,bắtchướcgiọngnóivàchữviết
củaconngười,giaotiếpvớiconngười,haythậmchícảsángtácvăn,phim,ảnh,âmnhạc.
Hình1:MốiquanhệAI,MLvàDL[3]
ChúngtacóthểthấyDeeplearningchỉlàmộtnhánhnhỏcủaMachineLearning.Tuynhiêntrong
khoảng5nămtrởlạiđâythìDeepLearningđượcnhắcđếnrấtnhiềunhưmộtxuhướngmớicủa
cuộccáchmạngAI.Cómộtsốlýdonhưsau:
• Bùngnổdữliệu:DeeplearningkhaithácđượcBigData(dữliệulớn)cùngvớiđộchínhxác
caohơnhẳnsovớicácphươngphápMachineLearningkháctrêntậpdữliệuđặcbiệtlàđối
vớiảnh.Cụthểlànăm2012,AlexKrizhevsky,IlyaSutskever,vàngườihướngdẫnlàHinton,
submitmộtmodellàmbấtngờnhữngngườilàmviệctrongngànhAI,vàsaunàylàcảthế
giớikhiđạttop-5errorlà16%trongcuộcthiILSVRC2012.Đâylàlầnđầutiênmộtmodel
ArtificialNeuralNetwork(ANN)đạtkếtquảstate-of-the-art(SOTA).

4
• Phầncứngpháttriển:SựxuấthiệncủaGPUGTX10seriescủaNVIDIAramắtnăm2014
vớihiệunăngtínhtoáncaocũngnhưgiáthànhrẻcóthểtiếpcậnvớihầuhếtvớimọingười
dẫnđếnviệcnghiêncứuDeepLearningkhôngcònlànhữngbàitoánchỉđượcnghiêncứu
trongcácphònglabđắttiềncủacáctrườngĐạihọcdanhgiávàcáccôngtylớn.
Theothốngkêtrêntrangpaperswithcodehiệncó16taskslớnmàMachineLearningcóthểthực
hiệntrongđócótớitrên8tasksDeeplearningđạtkếtquảSOTAphảikểđếnnhư:
• ComputerVision
• NaturalLanguageProcessing
• Medical
• Methodology
• Speech
• TimeSeries
• Audio
• Music
Ý tưởng và mục đích của cuốn sách
Hồiđầunăm2019,khinghiêncứuứngdụngvềDeepLearningtrongngànhY,tôinhậnralàmặc
dùbảnthânmìnhlàkỹsưcókhảnănglậptrìnhDeepLearningnhưnglạithiếukiếnthứcchuyên
mônngànhYđểpháttriểnứngdụngchuyênsâu.Ngượclại,cácbácsĩhiểuđượccácvấnđềchuyên
mônthìlạithiếucáckỹnănglậptrìnhcầnthiết.
ThếnêntôiquyếtđịnhviếtloạtbàiviếtnàyđểgiớithiệucáckiếnthứccơbảnvềDeepLearning
cũngnhưcácứngdụngcủanóđểmọingườicókiếnthứcchuyênmôn,códữliệutrongcácngành
khácnhưytế,ngânhàng,nôngnghiệp,... cóthểtựápdụngđượcDeepLearningtronglĩnhvực
củahọ.
Thêm vào đó tôi muốn cung cấp một nền tảng về toán và Deep Learning cơ bản cho các bạn
họcsinh,sinhviêncóthểlàmđượcứngdụngvàđàosâunghiêncứuvềdeeplearningtrongmôi
trườnghọcthuật.
Vì hướng tới nhiều độc giả với các background khác nhau nên khi viết tôi giải thích toán chi
tiếtnhưngđơngiảnvàdễhiểu.BêncạnhđótôicũngcócácbàiứngdụngDeepLearningtrong
thựctếxenkẽgiữacácnộidunglýthuyếtđểbạnđọcdễtiếpthuhơn.
Cuối cùng, hy vọng qua cuốn sách, bạn đọc có được những kiến thức cơ bản về Deep Learn-
ingvàthấyđượccácứngdụngcủanó.Đểrồiápdụngcácýtưởngvàostart-up,côngtyđểcócác
ứngdụnghay,thiếtthựcchoxãhội.Bêncạnhđómongrằngcuốnsáchlàbệphóngchocácbạn
sinhviênViệtNamnghiêncứuthêmvềDeepLearningđểcócácnghiêncứu,thuậttoánmới.
Yêu cầu
Vìcuốnsáchnàytôimuốnviếtchotấtcảmọingườinêntôisẽgiảithíchtấtcảmọithứchitiếtnhất
cóthể.Mộtsốyêucầuđểcóthểtheonộidungsách:
• Kiếnthứcvềtoáncơbảncấpba:hàmsố,đạohàm.
• KiếnthứccơbảnvềlậptrìnhPython:biến,vònglặp(tôicógiớithiệuởphầndưới)
• Ýthứctựhọchỏikiếnthứcmới.
Nội dung
Chương I, tôi giới thiệu về cách cài đặt môi trường với Anaconda để chạy code Python cơ bản.
NgoàiratôicũnghướngdẫnsửdụngGoogleColab,vớiGPUTeslaK80đượcGooglecungcấp

5
miễnphí.Nênbạnđọccóthểtrainmodelonlinethayvìsửdụngmáytínhcánhân.
Chương II, tôi đề cập đến Machine Learning cơ bản với hai thuật toán Linear Regerssion và
LogisticRegression.ĐồngthờitôigiớithiệuvềthuậttoánGradientdescent,rấtquantrọngtrong
DeepLearning.BêncạnhđótôigiớithiệucáckiếnthứcToáncơbảnnhư:phéptoánvớimatrận,
biểudiễnbàitoándạngmatrận,...
ChươngIII,tôigiớithiệuvềbàitoánNeuralNetworkcũngchínhlàxươngsốngcủaDeepLearning
và thuật toán Backpropagation để giải bài toán này. Ngoài ra, để hiểu rõ bản chất của Neural
NetworknêntôicũnghướngdẫnmọingườicodetừđầuNeuralNetworkvàBackpropagationbằng
Pythontrongchươngnày.
Chương IV, tôi đề cập tới Convolutional Neural Network (CNN) cho bài toán có xử lý ảnh.
SauđógiớithiệuvềthưviệnKerasvàứngdụngCNNchobàitoánphânloạiảnhvớibộdữliệuchữ
sốviếttay(MNIST).CuốichươngtôigiớithiệuvềứngdụngthựctếcủaCNNchobàitoánôtôtựlái.
ChươngV,tôigiớithiệumộtsốtipstrongDeepLearningnhưtransferlearning,dataaugmenta-
tion,mini-batchgradientdescent,dropout,non-linearactivation,...đểtăngđộhiệuquảcủamôhình.
Chương VI, tiếp nối ý tưởng từ chương IV , tôi đề cập đến hai bài toán lớn của Deep Learn-
ingtrongComputerVision.ĐólàbàitoánvềObjectDetectionvàImageSegmentation.Bêncạnh
đótôicóhướngdẫncácbướclàmbàitoándetectbiểnsốxemáy.
Chương VII, tôi giới thiệu về thuật toán Recurrent Neural Network (RNN) cho bài toán dữ liệu
dạngchuỗivàmôhìnhcảitiếncủanólàLongShortTermMemory(LSTM).Sauđótôihướngdẫn
mọingườiápdụngmôhìnhLSTMchobàitoánthêmmôtảchoảnh.Cuốicùngtôigiớithiệumạng
sequencetosequence(seq2seq)chobàitoándịchcùngcơchếattention.
Chươngcuốitôigiớithiệuvềmạnggenerativeadversarialnetworks(GAN)vớimộtsốmôhình
GANnhưdeepconvolutionalGAN(DCGAN),conditionalGAN(cGAN).
Ngoài ra trong cuối mỗi chương tôi đều đưa ra bài tập về thực hành code với Python và đặt
ranhữngcâuhỏiđểmọingườihiểurõthêmvềlýthuyếtmàtôiđãgiớithiệu.
Thông tin liên lạc
Websitecủatôi.
Facebookcánhâncủatôi.
Groupđểhỏiđáptạiđây.
PagecậpnhậttintứcmớivềAItạiđây.
Tấtcảcodetrênsáchởtrêngithub.
Vì đây là bản đầu tiên của cuốn sách nên mọi người có nhận xét, góp ý, phản ánh xin gửi về
mailnttuan8.com@gmail.com
Xincảmơnmọingườirấtnhiều!

6
Lời cảm ơn
TrướchếttôixincảmơnbạnbètrênFacebookđãnhiệttìnhủnghộvàđónggópchocácbàiviết
trongseriesDeepLearningcơbảntừnhữngngàyđầutiên.Cácbạnlàđộnglựclớnnhấtchotôiđể
hoànthànhseriesvàxuấtbảnsáchnày.
XincảmơnbạnLêVũHoàng(Nghiêncứusinhngànhthốngkê,ĐHTrinityCollegeDublin)đã
giúptôiđọcvàchỉnhsửacácbàiviếttrênblogtrướckhiđếntaybạnđọccũngnhưgiúptôichỉnh
sửanộidungkhisoạnsách.
Xin cảm ơn bạn Nguyễn Thế Hùng (Toán tin - K59 - ĐHBKHN), Nguyễn Thị Xuân Huyền
(ĐiệntửViễnthông-K60-ĐHBKHN)đãgiúptôiđọcvàchỉnhsửanộidungsách.
Cuối cùng và quan trọng nhất, tôi xin cảm ơn gia đình, người thân những người luôn động
viênvàủnghộtôitrongdựánnày.

7
Sách tái bản lần thứ hai
Trongquátrìnhđidạyvàđilàmtôithấyrấtnhiềucâuhỏihayvềmachinelearning,deeplearning
như:L1vàL2losskhácnhauthếnào,tạisaoL1tốtchooutliers?,...Nêntôicậpnhậtsáchđểcập
nhậtcáckiếnthứcchobạnđọc.Thêmvàođó,quaquátrìnhdạytôisẽsửasáchtheohướnggiải
thíchcáckiếnthứcđơngiản,dễhiểuhơnchobạnđọc.Bêncạnhđó,sáchvẫncònnhữnglỗinhỏ
nêntôimuốnsửavàcậpnhật.Cácthayđổitronglầntáibảnthứhai:
• ThêmchươngGAN.
• Viếtbàisequencetosequencevàattention.
• Viếtbàihướngdẫndùngyolođểdetectbiểnsốxe.
• ThêmphầnvisualizeCNN.
• Sosánhcáclossfunctioncholinearregression.
• Giảilinearregressionbằngđạisốtuyếntính.
• Viếtlạiphầnpythoncơbản.
• Thêmphầnwordembedding.
• Thêmphầnbatchnormalization.
• Hướngdẫnlưumodeltrongmachinelearningdùngnumpy.
• Đọcsoátlạivàsửanộidungcácphầntrongsách.
TôixincảmơnbạnđọcđãnhiệttìnhủnghộvàđónggópchosáchDeepLearningcơbảntừnhững
ngàyđầutiênxuấtbản.Cácbạnlàđộnglựclớnnhấtchotôiđểtáibảncuốnsáchnày.
XincảmơnbạnBùiThịLiên(Côngnghệthôngtin-K61-ĐHBKHN),TrầnBảoHiếu(Công
nghệthôngtinViệtNhậtHedspi-K61-ĐHBKHN),HoàngĐứcViệt(KhoaHọcMáyTính-K63
-ĐHBKHN),TrầnHữuHuy(KhoaHọcMáyTính-K63-ĐHBKHN),PhạmVănHạnh(Khoa
HọcMáyTính-K63-ĐHBKHN),NguyễnDuyĐạt(Nghiêncứusinhngànhkhoahọcmáytính,
ĐạihọcTaiwanTech),NguyễnHoàngMinh(K34ChuyênLý-THPTKHTN)đãgiúptôiviếtcác
phầnmớicũngnhưđọcvàchỉnhsửasáchtronglầntáibảnnày.
Cuối cùng và quan trọng nhất, tôi xin cảm ơn gia đình, người thân, bạn bè những người luôn
bêncạnhđộngviênvàủnghộtôi.

Hình2:ẢnhchụpởStonehenge
"Ngườivátrờilấpbể
Kẻđắpluỹxâythành
Tachỉlàchiếclá
Việccủamìnhlàxanh"
Nguồn:Tráitimngườilính(thơ),NguyễnSĩĐại,NXBThanhniên.
Từ những ngày đầu tiên viết blog tôi luôn quan niệm "chia sẻ là để học hỏi" thế nên "kiến
thứclàđểchođi".Cuốnsáchnàyđượcchiasẻmiễnphítớibạnđọcvớithôngđiệp:
"VìmộtcộngđồngAIViệtNampháttriểnbềnvững"

| Mục | lục |     |     |
| --- | --- | --- | --- |
I Giới thiệu
1 Cài đặt môi trường ........................................... 19
| 1.1 Giới   | thiệu |     | 19  |
| ---------- | ----- | --- | --- |
| 1.2 Google | Colab |     | 19  |
1.2.1 Tạofiletrêngooglecolab . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . 19
1.2.2 ChọnGPU . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . 20
1.2.3 Cácthànhphầnnhỏ. . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . 21
1.2.4 Linkvớigoogledrive . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . 22
1.2.5 Càithêmthưviện . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . 24
| 1.3 Hướng | dẫn | cài đặt anaconda | 24  |
| --------- | --- | ---------------- | --- |
1.3.1 Giớithiệu . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . 24
1.3.2 Yêucầuphầncứngvàphầnmềm . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . 25
1.3.3 Càiđặt. . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . 25
1.3.4 HướngdẫnsửdụngJupyternotebook . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . 31
2 Python cơ bản ............................................... 33
| 2.1 Kiểu | dữ liệu | cơ bản | 33  |
| -------- | ------- | ------ | --- |
2.1.1 Số . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . 33
2.1.2 Phéptínhlogic . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . 34
2.1.3 Chuỗi . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . 34
| 2.2 Containers |     |     | 35  |
| -------------- | --- | --- | --- |
2.2.1 List . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . 35
2.2.2 Dictionaries . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . 35

| 2.3 | Function       |        |     |     | 36  |
| --- | -------------- | ------ | --- | --- | --- |
| 2.4 | Thư viện trong | python |     |     | 37  |
| 2.5 | Thư viện Numpy |        |     |     | 37  |
2.5.1 Arrayindexing . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . 38
2.5.2 Cácphéptínhtrênarray . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . 38
2.5.3 Broadcasting . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . 40
| 2.6 | Matplotlib |         |          |        | 40  |
| --- | ---------- | ------- | -------- | ------ | --- |
| II  |            | Machine | learning | cơ bản |     |
3 Linear regression ............................................. 47
| 3.1 | Bài toán       |      |     |     | 47  |
| --- | -------------- | ---- | --- | --- | --- |
| 3.2 | Thiết lập công | thức |     |     | 48  |
3.2.1 Model . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . 48
3.2.2 Lossfunction . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . 48
| 3.3 | Thuật toán | gradient descent |     |     | 50  |
| --- | ---------- | ---------------- | --- | --- | --- |
3.3.1 Đạohàmlàgì . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . 50
3.3.2 Gradientdescent . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . 51
3.3.3 Ápdụngvàobàitoán . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . 54
| 3.4 | Ma trận |     |     |     | 55  |
| --- | ------- | --- | --- | --- | --- |
3.4.1 Matrậnlàgì . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . 55
3.4.2 Phépnhânmatrận . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . 56
3.4.3 Element-wisemultiplicationmatrix . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . 56
3.4.4 Biểudiễnbàitoán . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . 56
| 3.5 | So sánh các | loss function |     |     | 57  |
| --- | ----------- | ------------- | --- | --- | --- |
3.5.1 MeanAbsoluteError,L1Loss . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . 57
3.5.2 MeanSquareError,L2Loss . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . 57
3.5.3 SosánhMAEvàMSE(L1LossvàL2Loss) . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . 58
| 3.6 | Giải bằng   | đại số tuyến tính |     |     | 59  |
| --- | ----------- | ----------------- | --- | --- | --- |
| 3.7 | Python code |                   |     |     | 61  |
| 3.8 | Bài tập     |                   |     |     | 63  |
4
Logistic regression ............................................ 65
| 4.1 | Bài toán      |      |     |     | 65  |
| --- | ------------- | ---- | --- | --- | --- |
| 4.2 | Xác suất      |      |     |     | 66  |
| 4.3 | Hàm sigmoid   |      |     |     | 67  |
| 4.4 | Thiết lập bài | toán |     |     | 68  |
4.4.1 Model . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . 68
4.4.2 Lossfunction . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . 69
| 4.5 | Chain rule |     |     |     | 70  |
| --- | ---------- | --- | --- | --- | --- |
4.5.1 Ápdụnggradientdescent . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . 73
4.5.2 Biểudiễnbàitoándướimatrận . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . 75
4.5.3 Hàmsigmoidđượcchọnđểđạohàmđẹp . . . . . . . . . . . . . . . . . . . . . . . . . . . 75

| 4.6 | Quan hệ giữa | phần | trăm và | đường  | thẳng   | 76  |
| --- | ------------ | ---- | ------- | ------ | ------- | --- |
| 4.7 | Ứng dụng     |      |         |        |         | 78  |
| 4.8 | Python code  |      |         |        |         | 78  |
| 4.9 | Bài tập      |      |         |        |         | 80  |
| III |              |      |         | Neural | Network |     |
5
Neural network ............................................... 83
| 5.1 | Neural network | là  | gì  |     |     | 83  |
| --- | -------------- | --- | --- | --- | --- | --- |
5.1.1 Hoạtđộngcủacácnơ-ron . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . 83
| 5.2 | Mô hình neural | network |     |     |     | 84  |
| --- | -------------- | ------- | --- | --- | --- | --- |
5.2.1 Logisticregression . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . 84
5.2.2 Môhìnhtổngquát . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . 85
5.2.3 Kíhiệu . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . 85
| 5.3 | Feedforward |     |     |     |     | 87  |
| --- | ----------- | --- | --- | --- | --- | --- |
5.3.1 Biểudiễndướidạngmatrận . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . 88
| 5.4 | Logistic regression |     | với toán | tử XOR |     | 89  |
| --- | ------------------- | --- | -------- | ------ | --- | --- |
5.4.1 NOT . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . 90
5.4.2 AND . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . 90
5.4.3 OR . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . 92
5.4.4 XOR . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . 93
| 5.5 | Bài tập |     |     |     |     | 94  |
| --- | ------- | --- | --- | --- | --- | --- |
6 Backpropagation
|     |              |     | ............................................. |     |     | 97  |
| --- | ------------ | --- | --------------------------------------------- | --- | --- | --- |
| 6.1 | Bài toán XOR | với | neural network                                |     |     | 97  |
6.1.1 Model . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . 97
6.1.2 Lossfunction . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . 98
6.1.3 Gradientdescent . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . 99
| 6.2 | Mô hình tổng | quát |               |     |                | 103 |
| --- | ------------ | ---- | ------------- | --- | -------------- | --- |
| 6.3 | Python code  |      |               |     |                | 104 |
| 6.4 | Bài tập      |      |               |     |                | 106 |
| IV  |              |      | Convolutional |     | Neural Network |     |
7
Giới thiệu về xử lý ảnh ....................................... 109
| 7.1 | Ảnh trong | máy tính |     |     |     | 109 |
| --- | --------- | -------- | --- | --- | --- | --- |
7.1.1 HệmàuRGB . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . 109
7.1.2 Ảnhmàu . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . 110
7.1.3 Tensorlàgì . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . 112
7.1.4 Ảnhxám . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . 114
7.1.5 Chuyểnhệmàucủaảnh . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . 115

| 7.2 | Phép tính | convolution |     |     | 115 |
| --- | --------- | ----------- | --- | --- | --- |
7.2.1 Convolution . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . 115
7.2.2 Padding . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . 117
7.2.3 Stride . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . 118
7.2.4 Ýnghĩacủaphéptínhconvolution . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . 119
| 7.3 | Bài tập |     |     |     | 120 |
| --- | ------- | --- | --- | --- | --- |
8 Convolutional neural network ................................ 123
| 8.1 | Thiết lập     | bài | toán           |     | 123 |
| --- | ------------- | --- | -------------- | --- | --- |
| 8.2 | Convolutional |     | neural network |     | 124 |
8.2.1 Convolutionallayer . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . 124
8.2.2 Poolinglayer . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . 129
8.2.3 Fullyconnectedlayer . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . 130
| 8.3 | Mạng VGG    | 16            |     |                | 131 |
| --- | ----------- | ------------- | --- | -------------- | --- |
| 8.4 | Visualizing | Convolutional |     | Neural Network | 132 |
8.4.1 VisualizingFeatureMaps . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . 132
8.4.2 VisualizingConvolutionalFilters . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . 134
8.4.3 VisualizingClassOutputs . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . 135
8.4.4 VisualizingAttentionMap . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . 135
| 8.5 | Bài tập |     |     |     | 137 |
| --- | ------- | --- | --- | --- | --- |
9
Giới thiệu keras và bài toán phân loại ảnh .................... 139
| 9.1 | Giới thiệu    | về  | keras |     | 139 |
| --- | ------------- | --- | ----- | --- | --- |
| 9.2 | MNIST Dataset |     |       |     | 140 |
9.2.1 Xâydựngbàitoán . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . 140
9.2.2 Chuẩnbịdữliệu . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . 140
9.2.3 Xâydựngmodel . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . 142
9.2.4 Lossfunction . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . 143
| 9.3 | Python   | code |           |          | 145 |
| --- | -------- | ---- | --------- | -------- | --- |
| 9.4 | Ứng dụng | của  | việc phân | loại ảnh | 147 |
| 9.5 | Bài tập  |      |           |          | 147 |
10
Ứng dụng CNN cho ô tô tự lái ................................ 149
| 10.1 | Giới thiệu | mô   | phỏng ô | tô tự lái | 149 |
| ---- | ---------- | ---- | ------- | --------- | --- |
| 10.2 | Bài toán   | ô tô | tự lái  |           | 152 |
10.2.1 Xâydựngbàitoán . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . 152
10.2.2 Chuẩnbịdữliệu . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . 152
10.2.3 Tiềnxửlýdữliệu(Preprocessing) . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . 152
10.2.4 Xâydựngmodel . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . 154
10.2.5 Lossfunction . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . 155
| 10.3 | Python  | code  |       |           | 155 |
| ---- | ------- | ----- | ----- | --------- | --- |
| 10.4 | Áp dụng | model | cho ô | tô tự lái | 157 |
| 10.5 | Bài tập |       |       |           | 157 |

Deep Learning Tips
V
11 Transfer learning và data augmentation ...................... 161
| 11.1 | Transfer learning |     |     | 161 |
| ---- | ----------------- | --- | --- | --- |
11.1.1 Featureextractor . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . 162
11.1.2 Finetuning . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . 165
11.1.3 Khinàonêndùngtransferlearning . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . 170
| 11.2 | Data augmentation |     |     | 170 |
| ---- | ----------------- | --- | --- | --- |
| 11.3 | Bài tập           |     |     | 174 |
12
Các kỹ thuật cơ bản trong deep learning ..................... 177
| 12.1 | Vectorization       |         |     | 177 |
| ---- | ------------------- | ------- | --- | --- |
| 12.2 | Mini-batch gradient | descent |     | 178 |
12.2.1 Mini-batchgradientdescentlàgì . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . 178
12.2.2 Cácthôngsốtrongmini-batchgradientdescent . . . . . . . . . . . . . . . . . . . . . 180
| 12.3 | Bias và variance |     |     | 181 |
| ---- | ---------------- | --- | --- | --- |
12.3.1 Bias,variancelàgì . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . 181
12.3.2 Bias,variancetradeoff . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . 182
12.3.3 Đánhgiábiasandvariance . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . 182
| 12.4 | Dropout |     |     | 183 |
| ---- | ------- | --- | --- | --- |
12.4.1 Dropoutlàgì . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . 183
12.4.2 Dropouthạnchếviệcoverfitting . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . 183
12.4.3 Lờikhuyênkhidùngdropout . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . 183
| 12.5 | Activation function |     |     | 184 |
| ---- | ------------------- | --- | --- | --- |
12.5.1 Non-linearactivationfunction . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . 184
12.5.2 Vanishingvàexplodinggradient . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . 184
12.5.3 Mộtsốactivationthôngdụng . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . 186
| 12.6 | Batch Normalize |     |     | 188 |
| ---- | --------------- | --- | --- | --- |
12.6.1 Phântíchnguyênnhân . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . 188
12.6.2 BatchNormalizationrađời . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . 189
12.6.3 Hiệuquảcủabatchnormalization . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . 190
| 12.7 | Bài tập |          |             | 190 |
| ---- | ------- | -------- | ----------- | --- |
| VI   |         | Computer | Vision Task |     |
13
Object detection với Faster R-CNN ........................... 193
| 13.1 | Bài toán object | detection |     | 193 |
| ---- | --------------- | --------- | --- | --- |
| 13.2 | Faster R-CNN    |           |     | 194 |
13.2.1 R-CNN(RegionwithCNNfeature) . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . 194
13.2.2 FastR-CNN . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . 196
13.2.3 FasterR-CNN . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . 199
| 13.3 | Ứng dụng object | detection |     | 203 |
| ---- | --------------- | --------- | --- | --- |
| 13.4 | Bài tập         |           |     | 203 |

| 14  | Bài toán phát | hiện biển | số xe | máy Việt Nam |     |
| --- | ------------- | --------- | ----- | ------------ | --- |
.................. 205
| 14.1 | Lời mở đầu  |      |     |     | 205 |
| ---- | ----------- | ---- | --- | --- | --- |
| 14.2 | Chuẩn bị dữ | liệu |     |     | 205 |
14.2.1 Đánhgiábộdữliệu . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . 205
14.2.2 Cácphươngpháptăngsựđadạngcủabộdữliệu . . . . . . . . . . . . . . . . . . . 206
14.2.3 Gánnhãndữliệu . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . 208
| 14.3 | Huấn luyện | mô hình |     |     | 209 |
| ---- | ---------- | ------- | --- | --- | --- |
14.3.1 GiớithiệuvềYOLO-Tinyv4vàdarknet . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . 209
14.3.2 Cấuhìnhdarknet . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . 211
14.3.3 Huấnluyệnmodeltrêncolab . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . 213
| 14.4 | Dự đoán            |              |           |                                 | 215 |
| ---- | ------------------ | ------------ | --------- | ------------------------------- | --- |
| 15   | Image segmentation |              | với U-Net |                                 |     |
|      |                    |              |           | ............................... | 217 |
| 15.1 | Bài toán image     | segmentation |           |                                 | 217 |
15.1.1 Phânloạibàitoánimagesegmentation . . . . . . . . . . . . . . . . . . . . . . . . . . . . 218
15.1.2 Ứngdụngbàitoánsegmentation . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . 219
| 15.2 | Mạng U-Net | với bài toán | semantic | segmentation | 220 |
| ---- | ---------- | ------------ | -------- | ------------ | --- |
15.2.1 KiếntrúcmạngU-Net . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . 220
15.2.2 Code . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . 221
| 15.3 | Bài tập |           |     |                | 224 |
| ---- | ------- | --------- | --- | -------------- | --- |
|      |         | Recurrent |     | Neural Network |     |
VII
16
Recurrent neural network .................................... 227
| 16.1 | Recurrent Neural | Network | là gì? |     | 227 |
| ---- | ---------------- | ------- | ------ | --- | --- |
16.1.1 Dữliệudạngsequence . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . 228
16.1.2 PhânloạibàitoánRNN . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . 228
16.1.3 ỨngdụngbàitoánRNN . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . 229
| 16.2 | Mô hình bài | toán RNN |     |     | 229 |
| ---- | ----------- | -------- | --- | --- | --- |
16.2.1 MôhìnhRNN . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . 229
16.2.2 Lossfunction . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . 230
16.2.3 BackpropagationThroughTime(BPTT) . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . 231
| 16.3 | Bài tập |     |     |     | 232 |
| ---- | ------- | --- | --- | --- | --- |
17
Long short term memory (LSTM) .............................. 233
| 17.1 | Giới thiệu về | LSTM      |          |     | 233 |
| ---- | ------------- | --------- | -------- | --- | --- |
| 17.2 | Mô hình LSTM  |           |          |     | 234 |
| 17.3 | LSTM chống    | vanishing | gradient |     | 235 |
| 17.4 | Bài tập       |           |          |     | 236 |
18
Ứng dụng thêm mô tả cho ảnh ............................... 237
| 18.1 | Ứng dụng |     |     |     | 237 |
| ---- | -------- | --- | --- | --- | --- |

| 18.2 | Dataset       |          |     |     |     | 238 |
| ---- | ------------- | -------- | --- | --- | --- | --- |
| 18.3 | Phân tích bài | toán     |     |     |     | 238 |
| 18.4 | Các bước      | chi tiết |     |     |     | 239 |
18.4.1 ImageembeddingvớiInception . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . 239
18.4.2 Textpreprocessing . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . 240
18.4.3 Wordembedding . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . 240
18.4.4 Output . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . 246
18.4.5 Model . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . 246
| 18.5 | Python code |     |     |     |     | 247 |
| ---- | ----------- | --- | --- | --- | --- | --- |
19 Seq2seq và attention ........................................ 257
| 19.1 | Giới thiệu       |     |     |     |     | 257 |
| ---- | ---------------- | --- | --- | --- | --- | --- |
| 19.2 | Mô hình seq2seq  |     |     |     |     | 258 |
| 19.3 | Cơ chế attention |     |     |     |     | 260 |
19.3.1 Motivation . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . 260
19.3.2 Cáchhoạtđộng . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . 260
| VIII | Generative |     | Adversarial | Networks | (GAN) |     |
| ---- | ---------- | --- | ----------- | -------- | ----- | --- |
20 Giới thiệu về GAN ........................................... 265
| 20.1 | Ứng dụng của | GAN |     |     |     | 265 |
| ---- | ------------ | --- | --- | --- | --- | --- |
20.1.1 GeneratePhotographsofHumanFaces. . . . . . . . . . . . . . . . . . . . . . . . . . . . . 265
20.1.2 Imageediting . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . 266
20.1.3 GenerateAnimecharacters . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . 267
20.1.4 GenerateRealisticPhotographs . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . 267
20.1.5 Image-to-ImageTranslation. . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . 268
20.1.6 UnsupervisedImage-to-imagetranslation . . . . . . . . . . . . . . . . . . . . . . . . . . . 268
20.1.7 Super-resolution . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . 269
20.1.8 Texttoimage . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . 269
20.1.9 Generatenewhumanpose . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . 270
20.1.10Musicgeneration . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . 270
| 20.2 | GAN là gì?    |     |     |     |     | 270 |
| ---- | ------------- | --- | --- | --- | --- | --- |
| 20.3 | Cấu trúc mạng | GAN |     |     |     | 271 |
20.3.1 Generator . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . 272
20.3.2 Discriminator . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . 274
20.3.3 Lossfunction . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . 275
| 20.4 | Code    |     |     |     |     | 276 |
| ---- | ------- | --- | --- | --- | --- | --- |
| 20.5 | Bài tập |     |     |     |     | 279 |
21
Deep Convolutional GAN (DCGAN) ........................... 281
| 21.1 | Cấu trúc mạng |     |     |     |     | 281 |
| ---- | ------------- | --- | --- | --- | --- | --- |
21.1.1 Generator . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . 281
21.1.2 Discriminator . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . 285

| 21.2 | Tips    | 285 |
| ---- | ------- | --- |
| 21.3 | Code    | 286 |
| 21.4 | Bài tập | 290 |
22
Conditional GAN (cGAN) .................................... 291
| 22.1 | Fashion-MNIST | 291 |
| ---- | ------------- | --- |
| 22.2 | Cấu trúc mạng | 292 |
22.2.1 Generator . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . 292
22.2.2 Discriminator . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . 293
22.2.3 Lossfunction . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . 294
| 22.3 | Code    | 294 |
| ---- | ------- | --- |
| 22.4 | Bài tập | 298 |
Bibliography ................................................ 299
|     | Articles | 299 |
| --- | -------- | --- |
|     | online   | 299 |
|     | Books    | 301 |

I
Giới thiệu
1
| Cài đặt môi | trường .................. | 19  |
| ----------- | ------------------------- | --- |
1.1 Giớithiệu
1.2 GoogleColab
1.3 Hướngdẫncàiđặtanaconda
| 2 Python cơ | bản                    |     |
| ----------- | ---------------------- | --- |
|             | ...................... | 33  |
2.1 Kiểudữliệucơbản
2.2 Containers
2.3 Function
2.4 Thưviệntrongpython
2.5 ThưviệnNumpy
2.6 Matplotlib

1. Cài đặt môi trường
1.1 Giới thiệu
PythonlàngônngữđượcsửdụngphổbiếnnhấttrongDeepLearning,vậynêntấtcảcodetrong
sáchsẽđượcviếtbằngpythonvàthưviệnDeepLearningđượcchọnđểsửdụnglàKeras.Trong
phầnnàytôisẽhướngdẫncàiđặtmôitrường.Có2dạnglàchạyonlinedùnggooglecolabvàcài
trênlocaldùnganacondavàIDElàspyder,VSCodehoặcjupyternotebook.Hiểuđơngiảnthìnếu
dùnggooglecolabbạnsẽviếtcodepythonvàchạyonline,khôngcầncàigìtrênmáycảnênsẽđơn
giảnhơnvàmáycấuhìnhyếuvẫnchạyđược.
1.2 Google Colab
Huấnluyện(haycòngọilàtrain)mộtmôhìnhDeepLearning,cầnxửlýlượngphéptínhlớnhơn
nhiềusovớicácmôhìnhMachineLearningkhác.Đểcảithiệntốcđộtínhtoán,ngườitadùngGPU
(GraphicsProcessingUnit)thaychoCPU(CentralProcessingUnit)vìvới1GPUchophépxửlý
nhiềuphéptínhsongsongvớirấtnhiềucoresẽnhanhhơnnhiềusovớiCPU.Tuynhiêngiácủa
GPUthìkháđắtđỏđểmuahoặcthuêservercóGPU.ThếnênGoogleđãcungcấpGoogleColab
miễnphícóGPUđểchạycodepython(deeplearning)chomụcđíchnghiêncứu.
Ở trên môi trường Colab có cài sẵn các thư viện Deep Learning phổ biến như PyTorch, Ten-
sorFlow,Keras,..Ngoàirabạncũngcóthểcàithêmthưviệnđểchạynếucần.Thêmvàođóthìbạn
cũngcóthểliênkếtColabvớigoogledrivevàđọc,lưudữliệulêngoogledrivenênrấttiệnđểsử
dụng.
Mặc dù Ở trên Colab chỉ hỗ trợ 2 version Python là 2.7 và 3.6, chưa hỗ trợ ngôn ngữ R và
Scala,thìGoogleColabvẫnlàmôitrườngtuyệtvờiđểhọcvàthựchànhvớideeplearning.
1.2.1 Tạo file trên google colab
Đầutiênbạnvàogoogledrive,tạofoldermàbạnmuốnlưucácfilecolab,rồichọnnútNew

20 Chương 1. Cài đặt môi trường
SauđókéoxuốngchọnGoogleColaboratoryhoặcbạncóthểtruycậptrựctiếpvàođây.
TrongtrườnghợpbạnkhôngtìmthấyGoogleColaboratory,hãychọn"Connectmoreapps"ởphía
bêndưới,sauđósearchGoogleColaboratorytrênthanhtìmkiếmvàcàiđặt.
Tiếpđó,bạnclickvàophầntêntrêncùngcủafileđểđổitênfilechophùhợp
1.2.2 Chọn GPU
BướcnàyđểchọnGPUchạy,bạnchọnRuntime->Changeruntimetype

| 1.2 | Google Colab |     | 21  |
| --- | ------------ | --- | --- |
RồiclickvàodấumũitênxuốngphầnHardwareacceleratorchọnGPU
| 1.2.3 Các | thành phần | nhỏ |     |
| --------- | ---------- | --- | --- |
VìcodePythonđượcchiathànhtừngkhối(block)đểchạy,bạnnhìnhìnhbêndướicó:
• nút+Codeđểthêm1blockcodepython
• nút+Textđểthêm1khốitext(giốngnhưcommentnhưngcóthểformatđượcmàustylehơn)
• biểutượnghìnhthùngrácđểxóakhốicode/textđi
• nútmũitênxoayngangđểchạykhốicode/textđấy.Bêncạnhđócácbạncũngcóthểchạy

| 22  |     |     | Chương | 1. Cài đặt môi | trường |
| --- | --- | --- | ------ | -------------- | ------ |
khốicodebằngcácphímtắtchonhanhhơn:
– Cmd/Ctrl+Enter(CmdchoMac,CtrlchoWin):chạykhốicode/text.
– Shift+Enter:Chạyvàchuyểnđốitượngxuốngkhốicodebêndưới.
– Alt+Enter:Chạyvàthêmmộtkhốicodebêndưới.
| 1.2.4 Link | với google | drive |     |     |     |
| ---------- | ---------- | ----- | --- | --- | --- |
ĐoạncodeđểlinktớicácfiletrênGoogledrive
| from | google.colab | import drive |     |     |     |
| ---- | ------------ | ------------ | --- | --- | --- |
drive.mount('/content/gdrive')
Saukhiấnchạyđoạncodeđấy,bạnclickvàolinktrên,chọntàikhoảngooglebạnđangdùng,rồi
chọnacceptbạnsẽcómãcodenhưởdưới.
Rồibạncopymãcodeđấyvàoôtrốngởtrongphầnchạycủablockhiệntạirồiấnenter
Saukhilink(mount)thànhcôngbạnsẽthấydòngchữMountedat/content/gdrive
Sauđóbạnclickvàonútmũitên

| 1.2 Google | Colab | 23  |
| ---------- | ----- | --- |
RồichọntabFilesđểnhìnthấycácFiles,cáchtổchứcfilevàthưmụcdạngcâygiốngnhưtrong
window.
Cácfilevàthưmụctronggoogledriveđượclưuởgdrive/MyDrive

| 24  |     |     | Chương | 1. Cài đặt môi | trường |
| --- | --- | --- | ------ | -------------- | ------ |
Đểchuyểnthưmụchiệntạiđếnthưmụckhácbạndùnglệnh
| \%cd      | '/content/gdrive/My | Drive/Deep-learning' |     |     |     |
| --------- | ------------------- | -------------------- | --- | --- | --- |
| !         | ls                  |                      |     |     |     |
| 1.2.5 Cài | thêm thư            | viện                 |     |     |     |
Đểcàithêmthưviệnbạndùngcúpháp!pipinstallthưviện,vídụlệnhdướiđểcàithưviệnscipy
| !pip       | install | scipy            |     |     |     |
| ---------- | ------- | ---------------- | --- | --- | --- |
| 1.3 Hướng  | dẫn     | cài đặt anaconda |     |     |     |
| 1.3.1 Giới | thiệu   |                  |     |     |     |
AnacondalànềntảngmãnguồnmởvềKhoahọcdữliệutrênPythonthôngdụngnhấthiệnnay.
Vớihơn11triệungườidùng,AnacondalàcáchnhanhnhấtvàdễnhấtđểhọcKhoahọcdữliệuvới
PythonhoặcRtrênWindows,LinuxvàMacOSX.LợiíchcủaAnaconda:
• Dễdàngtải1500+packagesvềPython/Rchodatascience
• Quảnlýthưviện,môitrườngvàdependencygiữacácthưviệndễdàng
• Dễdàngpháttriểnmôhìnhmachinelearningvàdeeplearningvớiscikit-learn,tensorflow,
keras

| 1.3 | Hướng | dẫn cài đặt | anaconda | 25  |
| --- | ----- | ----------- | -------- | --- |
• Xửlýdữliệutốcđộcaovớinumpy,pandas
• HiểnthịkếtquảvớiMatplotlib,Bokeh
TrongkhiđóSpyderlà1trongnhữngIDE(môitrườngtíchhợpdùngđểpháttriểnphầnmềm)tốt
nhấtchodatasciencevàquangtrọnghơnlànóđượccàiđặtkhibạncàiđặtAnaconda.
| 1.3.2 Yêu | cầu phần | cứng | và phần mềm |     |
| --------- | -------- | ---- | ----------- | --- |
• Hệđiềuhành:Win7,Win8/8.1,Win10,RedHatEnterpriseLinux/CentOS6.7,7.3,7.4,
and7.5,andUbuntu12.04+.
• Ramtốithiểu4GB.
• Ổcứngtrốngtốithiểu3GBđểtảivàcàiđặt.
| 1.3.3 Cài | đặt |     |     |     |
| --------- | --- | --- | --- | --- |
Bạnclickvàođây.Saukhitảixongbạnmởfile
Hình1.1:ClickNext

| 26  | Chương | 1. Cài đặt môi | trường |
| --- | ------ | -------------- | ------ |
Hình1.2:ClickIagree
Hình1.3:ClickNext

| 1.3 Hướng | dẫn cài đặt | anaconda | 27  |
| --------- | ----------- | -------- | --- |
Hình1.4:BạncóthểchọnnhưmụccàiđặtkhácbằngviệcclickBrowse...vàchọn,xongthìclick
Next
Hình 1.5: Bạn nhớ click vào ô vuông gần dòng Add Anaconda to my PATH environment
variable

| 28  | Chương | 1. Cài đặt môi | trường |
| --- | ------ | -------------- | ------ |
Hình1.6:Clicknext
Hình1.7:ClickSkip

| 1.3 Hướng | dẫn cài đặt | anaconda | 29  |
| --------- | ----------- | -------- | --- |
Hình1.8:ClickFinish.
Càiđặtmộtsốlibrarycơbản
Mởanacondacommandlinevàcopylệnhsauđểcàilibrary.

30 Chương 1. Cài đặt môi trường
Mộtsốthưviệncơbản
• Numpy:condainstall-canacondanumpy
• Pandas:condainstall-canacondapandas
• Matplotlib:condainstall-cconda-forgematplotlib
• Keras:condainstall-cconda-forgekeras
Hoặcbạncũngcóthểcàibằngpiptrênanacondaprompt
• Numpy:pipinstallnumpy
• Pandas:pipinstallpandas
• Matplotlib:pipinstallmatplotlib
• Keras:pipinstallKeras

| 1.3         | Hướng dẫn cài | đặt anaconda     | 31  |
| ----------- | ------------- | ---------------- | --- |
| 1.3.4 Hướng | dẫn sử dụng   | Jupyter notebook |     |
Hình1.9:Bêntrái:Mởjupyternotebooktrênwin10,bênphải:Mởtrênwin7
Giaodiệnmởra,clickvàonewchọnPython3đểtạo1notebookmới
Sauđấythìdùnggiốngnhưgooglecolab,nhưngđiểmkhácbiệtlàjupyternotebooksẽchạytrên
máycủabạnchứkhôngphảicloudnhưgooglecolab.

|     | 2. Python | cơ  | bản |
| --- | --------- | --- | --- |
PhầnnàysẽgiớithiệuPythoncơbảnchonhữngngườimớichưahọclậptrình,hoặctừngônngữ
khácchuyểnquadùngPython.Nộidungđượcthamkhảotừđây
| 2.1 Kiểu | dữ liệu | cơ bản |     |
| -------- | ------- | ------ | --- |
Giốngvớicácngônngữlậptrìnhkhác,Pythoncũngcócáckiểudữliệucơbảnnhưintegers(số
nguyên),floats(sốthực),booleans(kiểudữliệuTrue/False)vàstrings(chuỗi).
Để khai báo biến trong Python không cần chỉ định kiểu dữ liệu trước như những ngôn ngữ
khácmàkhitagándữliệuchobiếnthìpythontựgánkiểuphùhợpchobiến.
Cúphápđểkhaibáobiến:
| #   | variable_name | = value |     |
| --- | ------------- | ------- | --- |
| x   | = 3           |         |     |
Đặttênbiếntrongpythoncómộtvàiquytắc:
• Tênbiếnnêncónghĩa.Tênbiếndomọingườitựđặtnhưngnênđặttheoýnghĩa,tácdụng
củabiếnđấytrongchươngtrình.Thứnhấtlàkhimọingườicodedài,muốnởdướidùnglại
thìcũngdễnhớ.Thứhailàkhingườikhácđọccodecủabạnsẽdễhiểuhơn.
• Tênbiếnphảibắtđầuvớichữcáihoặcdấugạchdưới(_).
• Tênbiếnkhôngđượcbắtđầuvớisố.
• Tênbiếnchỉđượcchứacácchữcái,cácsốvàdấugạchdưới(A-Z,a-z,0-9,_)
• Tênbiếncóphânbiệtchữhoachữthường.Vídụage,AGE,Age,aGElà4tênbiếnkhácnhau
2.1.1 Số
Sốnguyênvàsốthựcdùngnhưcácngônngữkhác
| x   | = 3 |     |     |
| --- | --- | --- | --- |
'int'>"
| print(type(x)) |     | # Prints | "<class |
| -------------- | --- | -------- | ------- |

| 34       |      |      |           |            |       |     |     | Chương |     | 2. Python | cơ bản |     |
| -------- | ---- | ---- | --------- | ---------- | ----- | --- | --- | ------ | --- | --------- | ------ | --- |
| print(x) |      | #    | Prints    | "3"        |       |     |     |        |     |           |        |     |
| print(x  | + 1) | #    | Cộng;     | prints "4" |       |     |     |        |     |           |        |     |
| print(x  | - 1) | #    | Trừ;      | prints "2" |       |     |     |        |     |           |        |     |
| print(x  | * 2) | #    | Nhân;     | prints "6" |       |     |     |        |     |           |        |     |
| print(x  | **   | 2) # | Lũy thừa; | prints     | "9"   |     |     |        |     |           |        |     |
| x += 1   |      | #    | Giống     | với x =    | x + 1 |     |     |        |     |           |        |     |
print(x)
| x *= 2 |     | #   | Giống | x = x * | 2   |     |     |     |     |     |     |     |
| ------ | --- | --- | ----- | ------- | --- | --- | --- | --- | --- | --- | --- | --- |
print(x)
y = 2.5
'float'>"
| print(type(y))  |       | #      | Prints | "<class   |        |      |     |     |       |     |     |     |
| --------------- | ----- | ------ | ------ | --------- | ------ | ---- | --- | --- | ----- | --- | --- | --- |
| print(y,        | y     | + 1, y | * 2,   | y ** 2) # | Prints | "2.5 | 3.5 | 5.0 | 6.25" |     |     |     |
| 2.1.2 Phép tính | logic |        |        |           |        |      |     |     |       |     |     |     |
Pythoncókiểudữliệuboolean,cácbiếnkiểunàynhận2giátrịlàTruehoặcFalse.Pythoncócác
phéptínhlogicnhưngdùngcáctừtiếnganh(and,or)thaychokíhiệu(&&,||):
t = True
f = False
'bool'>"
| print(type(t)) |     | # Prints  |        | "<class |     |     |     |     |     |     |     |     |
| -------------- | --- | --------- | ------ | ------- | --- | --- | --- | --- | --- | --- | --- | --- |
| print(t        | and | f) # AND; | prints | "False" |     |     |     |     |     |     |     |     |
| print(t        | or  | f) # OR;  | prints | "True"  |     |     |     |     |     |     |     |     |
| print(not      | t)  | # NOT;    | prints | "False" |     |     |     |     |     |     |     |     |
| print(t        | !=  | f) # XOR; | prints | "True"  |     |     |     |     |     |     |     |     |
2.1.3 Chuỗi
Pythoncóhỗtrợdạngchuỗi,đểlưugiátrịdạngchuỗicóthểđểtrongdấu"hoặc’nhưngmởbằng
dấunàophảiđóngbằngdấuđấy.
| # greet | = "hello' |     |     | # câu | lệnh | này | lỗi |     |     |     |     |     |
| ------- | --------- | --- | --- | ----- | ---- | --- | --- | --- | --- | --- | --- | --- |
hello = 'hello' # gán giá trị chuỗi cho biến, chuỗi đặt trong 2 dấu '
| world             | = "world" |         |       | # chuỗi  | cũng  | có      | thể    | đặt trong |     | dấu ". |     |     |
| ----------------- | --------- | ------- | ----- | -------- | ----- | ------- | ------ | --------- | --- | ------ | --- | --- |
| print(hello)      |           |         |       | # Prints |       | "hello" |        |           |     |        |     |     |
| print(len(hello)) |           |         |       | # Độ     | dài   | chuỗi;  | prints | "5"       |     |        |     |     |
| hw = hello        |           | + ' ' + | world | # Nối    | chuỗi | bằng    | dấu    | +         |     |        |     |     |
| print(hw)         |           |         |       | # prints |       | "hello  | world" |           |     |        |     |     |
hw12 = '{} {} {}'.format(hello, world, 12) # Cách format chuỗi
| print(hw12) |     |     |     | # prints |     | "hello | world | 12" |     |     |     |     |
| ----------- | --- | --- | --- | -------- | --- | ------ | ----- | --- | --- | --- | --- | --- |
Kiểustringcórấtnhiềumethodđểxửlýchuỗi.
s = "hello"
| print(s.capitalize()) |     |     |           |     | #   | Viết | hoa | chữ cái | đầu;   | prints          | "Hello" |     |
| --------------------- | --- | --- | --------- | --- | --- | ---- | --- | ------- | ------ | --------------- | ------- | --- |
| print(s.upper())      |     |     |           |     | #   | Viết | hoa | tất cả  | các    | chữ; prints     | "HELLO" |     |
| print(s.replace('l',  |     |     | '(ell)')) |     |     |      |     |         |        |                 |         |     |
|                       |     |     |           |     | #   | Thay | thế | chuỗi;  | prints | "he(ell)(ell)o" |         |     |
print(' world '.strip()) # Bỏ đi khoảng trắng ở đầu và cuối chuỗi;
|               |     |       |                |     | #   | prints   | "world" |     |        |            |                  |         |
| ------------- | --- | ----- | -------------- | --- | --- | -------- | ------- | --- | ------ | ---------- | ---------------- | ------- |
| print('Nguyen |     |       | Tuan'.split()) |     |     |          |         |     |        |            |                  |         |
|               |     | Thanh |                |     |     | # Split  | chuỗi   | ra  | list,  | phân       | tách bằng 1 hoặc | nhiều   |
|               |     |       |                |     |     |          |         |     |        | ['Nguyen', | 'Thanh',         | 'Tuan'] |
|               |     |       |                |     |     | # khoảng | trắng   | ;   | prints |            |                  |         |
print(' '.join(['Nguyen', 'Thanh', 'Tuan']) # Join các phần tử trong list lại với nhau,
|     |     |     |     |     |     |     | #   | các phần | tử      | cách nhau | bằng 1 khoảng | trắng; |
| --- | --- | --- | --- | --- | --- | --- | --- | -------- | ------- | --------- | ------------- | ------ |
|     |     |     |     |     |     |     | #   | prints   | "Nguyen | Thanh     | Tuan"         |        |

2.2 Containers 35
2.2 Containers
Cáckiểudữliệucơbảnchỉchứamộtgiátrịmỗibiến(số,chuỗi),tuynhiênnhiềulúcmìnhcầnchứa
nhiềugiátrị,vídụchứatênhọcsinhtrongmộtlớpcó100bạn.Mìnhkhôngthểtạo100biếnđể
lưutên100bạn.Vậynêncầncáckiểudữliệucóthểchứanhiềugiátrịkhácnhau.Đólàcontainer
(collection).Pythoncómộtsốcontainernhư:list,tuple,set,dictionary.Dướitôisẽtrìnhbàyhai
kiểudữliệucollectionmàmọingườihaygặpnhấttrongpythonlàlistvàdictionary.
2.2.1 List
ListtrongPythongiốngnhưmảng(array)nhưngkhôngcốđịnhkíchthướcvàcóthểchứanhiều
kiểudữliệukhácnhautrong1list.
| xs = [3,  | 1, 2]  | # Tạo    | 1 list |      |          |     |     |     |
| --------- | ------ | -------- | ------ | ---- | -------- | --- | --- | --- |
| print(xs, | xs[2]) | # Prints |        | "[3, | 1, 2] 2" |     |     |     |
print(xs[-1]) # Chỉ số âm là đếm phần tử từ cuối list lên; prints "2"
'foo'
| xs[2]     | =   | # List   | có  | thể  | chứa nhiều | kiểu | phần tử | khác nhau |
| --------- | --- | -------- | --- | ---- | ---------- | ---- | ------- | --------- |
| print(xs) |     | # Prints |     | "[3, | 1, 'foo']" |      |         |           |
xs.append('bar')
|           |     | # Thêm   | phần | tử   | vào cuối | list    |     |     |
| --------- | --- | -------- | ---- | ---- | -------- | ------- | --- | --- |
|           |     |          |      |      | 'foo',   | 'bar']" |     |     |
| print(xs) |     | # Prints |      | "[3, | 1,       |         |     |     |
x = xs.pop() # Bỏ đi phần tử cuối cùng khỏi list và trả về phần tử đấy
| print(x, | xs) | # Prints |     | "bar | [3, 1, | 'foo']" |     |     |
| -------- | --- | -------- | --- | ---- | ------ | ------- | --- | --- |
SlicingThayvìlấytừngphầntửmộttronglistthìpythonhỗtrợtruyxuấtnhiềuphầntử1lúcgọilà
slicing.
| nums =      | list(range(5)) |     | #   | range  | sinh | ta 1 list | các phần | tử  |
| ----------- | -------------- | --- | --- | ------ | ---- | --------- | -------- | --- |
| print(nums) |                |     | #   | Prints | "[0, | 1, 2,     | 3, 4]"   |     |
print(nums[2:4]) # Lấy phần tử thứ 2->4, python chỉ số mảng từ 0;
print(nums[2:]) # Lấy từ phần tử thứ 2 đến hết; prints "[2, 3, 4]"
print(nums[:2]) # Lấy từ đầu đến phần tử thứ 2; prints "[0, 1]"
print(nums[:]) # Lấy tất cả phần tử trong list; prints "[0, 1, 2, 3, 4]"
print(nums[:-1]) # Lấy từ phần tử đầu đến phần tử gần cuối trong list;
|     |     |     | #   | prints | "[0, | 1, 2, | 3]" |     |
| --- | --- | --- | --- | ------ | ---- | ----- | --- | --- |
nums[2:4] = [8, 9] # Gán giá trị mới cho phần tử trong mảng từ vị trí 2->4
| print(nums) |     |     | #   | Prints | "[0, | 1, 8, | 9, 4]" |     |
| ----------- | --- | --- | --- | ------ | ---- | ----- | ------ | --- |
LoopsĐểduyệtvàinracácphầntửtronglist
| animals     | = ['cat',   | 'dog',                 | 'monkey'] |      |           |     |     |     |
| ----------- | ----------- | ---------------------- | --------- | ---- | --------- | --- | --- | --- |
| # duyệt     | giá trị     | không                  | cần chỉ   | số   |           |     |     |     |
| for animal  | in animals: |                        |           |      |           |     |     |     |
| print('%s'  |             | % (animal))            |           |      |           |     |     |     |
| # duyệt     | giá trị     | kèm chỉ                | số        | dùng | enumerate |     |     |     |
| for idx,    | animal      | in enumerate(animals): |           |      |           |     |     |     |
| print('#%d: |             | %s'                    |           |      |           |     |     |     |
|             |             | %                      | (idx      | + 1, | animal))  |     |     |     |
# Prints "#1: cat", "#2: dog", "#3: monkey", in mỗi thành phần trong list 1 dòng
2.2.2 Dictionaries
Dictionarieslưuthôngtindướidạngkey,value.

| 36      |     |         |        |          |     |       | Chương      |     | 2. Python    | cơ bản    |
| ------- | --- | ------- | ------ | -------- | --- | ----- | ----------- | --- | ------------ | --------- |
| {'cat': |     | 'cute', | 'dog': | 'furry'} |     |       |             |     |              |           |
| d =     |     |         |        |          |     | # Tạo | dictionary, | các | phần tử dạng | key:value |
print(d['cat']) # Lấy ra value của key 'cat' trong dictionary prints "cute"
print('cat'
in d) # Kiểm tra key có trong dictionary không; prints "True"
| d['fish']        |     | 'wet' |          |      |        |        |         |     |     |     |
| ---------------- | --- | ----- | -------- | ---- | ------ | ------ | ------- | --- | --- | --- |
|                  | =   |       | # Gán    | key, | value, | d[key] | = value |     |     |     |
| print(d['fish']) |     |       | # Prints |      | "wet"  |        |         |     |     |     |
# print(d['monkey']) # Lỗi vì key 'monkey' không trong dictionary
d['fish']
| del |     |     | # Xóa | phần | tử  | key:value | từ dictionary |     |     |     |
| --- | --- | --- | ----- | ---- | --- | --------- | ------------- | --- | --- | --- |
LoopDuyệtquacácphầntửtrongdictionary
| {'person': |     | 'cat': |          | 'spider': |          |             |     |     |     |     |
| ---------- | --- | ------ | -------- | --------- | -------- | ----------- | --- | --- | --- | --- |
| d =        |     | 2,     |          | 4,        |          | 8}          |     |     |     |     |
| # Duyệt    | key |        |          |           |          |             |     |     |     |     |
| for animal | in  | d:     |          |           |          |             |     |     |     |     |
| print('A   |     | %s has | %d legs' | %         | (animal, | d[animal])) |     |     |     |     |
# Prints "A person has 2 legs", "A cat has 4 legs", "A spider has 8
| # Duyệt     | value  |             |            |     |          |        |     |     |     |     |
| ----------- | ------ | ----------- | ---------- | --- | -------- | ------ | --- | --- | --- | --- |
| for legs    | in     | d.values(): |            |     |          |        |     |     |     |     |
| print('%d   |        | legs'       |            |     |          |        |     |     |     |     |
|             |        |             | % (legs))  |     |          |        |     |     |     |     |
| # Prints    | "2     | legs",      | "4 legs",  | "8  | legs"    |        |     |     |     |     |
| # Duyệt     | cả key | và value    |            |     |          |        |     |     |     |     |
| for animal, |        | legs in     | d.items(): |     |          |        |     |     |     |     |
| print('A    |        | %s has      | %d legs'   | %   | (animal, | legs)) |     |     |     |     |
# Prints "A person has 2 legs", "A cat has 4 legs", "A spider has 8 legs"
2.3 Function
Function(hàm)làmộtkhốicodepythonđượcthựchiệnmộthoặcmộtsốchứcnăngnhấtđịnh.Hàm
cóinputvàcóouptut,trướckhiviếthàmmọingườinênxácđịnhhàmnàyđểlàmgì?inputlàgì?
outputlàmgì?
Vídụhàmkiểmtrasốnguyêntố,mụcđíchđểkiếmtra1sốxemcóphảilàsốnguyêntốhaykhông,
inputlà1sốnguyêndương,outputdạngboolean(True/False).Truetứclàsốinputlàsốnguyêntố,
Falsenghĩalàkhôngphảisốnguyêntố.
Functiontrongpythonđượcđịnhnghĩavớikeyworddef.
# Hàm có input là 1 số và output xem số đấy âm, dương hay số 0
| # Định | nghĩa | hàm |     |     |     |     |     |     |     |     |
| ------ | ----- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
def sign(x):
| if  | x > 0: |     |     |     |     |     |     |     |     |     |
| --- | ------ | --- | --- | --- | --- | --- | --- | --- | --- | --- |
'positive'
return
| elif | x < | 0:  |     |     |     |     |     |     |     |     |
| ---- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
return 'negative'
else:
'zero'
return
| for x | in [-1, | 0, 1]: |     |     |     |     |     |     |     |     |
| ----- | ------- | ------ | --- | --- | --- | --- | --- | --- | --- | --- |
| #     | Gọi hàm |        |     |     |     |     |     |     |     |     |

|     | 2.4 Thư | viện | trong | python |     |     |     |     |     | 37  |
| --- | ------- | ---- | ----- | ------ | --- | --- | --- | --- | --- | --- |
print(sign(x))
|     | # Prints | "negative", |        | "zero", |     | "positive" |     |     |     |     |
| --- | -------- | ----------- | ------ | ------- | --- | ---------- | --- | --- | --- | --- |
| 2.4 | Thư viện | trong       | python |         |     |            |     |     |     |     |
Thưviện(library)baogồmcáchàm(function)haylớp(class)đượcviếtsẵnvớicácchứcnăngkhác
nhau.Vídụthưviệnmathcungcấpcáchàmvềtínhtoánnhưexp,sqrt,floor,...
Muốnnhậpthưviệnvàochươngtrình,tadùngcúpháp:importtênthưviện,vídụ:importnumpy.
Đối với những thư viện có tên dài, ta thường rút ngắn lại để sau này dễ sử dụng. Khi đó, ta
sửdụngcúpháp:importtênthưviệnastênrútgọn,vídụ:importmatplotlib.pyplotasplt.Saunày,
khisửdụngđếnthưviện,tachỉcầngọiđếntênrútgọnthayvìphảigõlạitênđầyđủcủathưviện,
vídụthayvìviếtmatplotlib.pyplot.plot,tachỉcầnviếtplt.plot.
| 2.5 | Thư viện | Numpy |     |     |     |     |     |     |     |     |
| --- | -------- | ----- | --- | --- | --- | --- | --- | --- | --- | --- |
VìPythonlàscriptinglanguagenênkhôngthíchhợpchomachinelearning,numpygiảiquyếtvấn
đềtrênbằngcáchxâydựng1thưviệnviếtbằngCnhưngcóinterfacePython.NhưvậyNumpy
cộnghưởng2ưuđiểmcủa2ngônngữ:nhanhnhưCvàđơngiảnnhưPython.Điềunàygiúpíchrất
nhiềuchocộngđồngMachineLearningtrênPython.
Mảng trong numpy gồm các phần tử có dùng kiểu giá trị, chỉ số không âm được bắt đầu từ
0,sốchiềuđượcgọilàrankcủamảngNumpy,vàshapecủamảnglàmộttuplecácsốnguyênđưa
rakíchthướccủamảngtheomỗichiều.
|     | import                          | numpy | as np |        |      |           |          |                   |      |     |
| --- | ------------------------------- | ----- | ----- | ------ | ---- | --------- | -------- | ----------------- | ---- | --- |
|     | a = np.array([1,                |       |       | 2, 3]) | #    | Tạo array | 1 chiều  |                   |      |     |
|     | print(type(a))                  |       |       |        | #    | Prints    | "<class  | 'numpy.ndarray'>" |      |     |
|     | print(a.shape)                  |       |       |        | #    | Prints    | "(3,)"   |                   |      |     |
|     | print(a[0],                     |       | a[1], | a[2])  | #    | Prints    | "1 2 3"  |                   |      |     |
|     | a[0] =                          | 5     |       |        | #    | Thay đổi  | phần     | tử vị trí         | số 0 |     |
|     | print(a)                        |       |       |        | #    | Prints    | "[5, 2,  | 3]"               |      |     |
|     | b = np.array([[1,2,3],[4,5,6]]) |       |       |        |      |           | # Tạo    | array 2 chiều     |      |     |
|     | print(b.shape)                  |       |       |        |      |           | # Prints | "(2, 3)"          |      |     |
|     | print(b[0,                      | 0],   | b[0,  | 1],    | b[1, | 0])       | # Prints | "1 2 4"           |      |     |
Ngoàiracónhữngcáchkhácđểtạoarrayvớigiátrịmặcđịnh
|     | import              | numpy | as np |     |        |       |          |             |      |     |
| --- | ------------------- | ----- | ----- | --- | ------ | ----- | -------- | ----------- | ---- | --- |
|     | a = np.zeros((2,2)) |       |       | #   | Tạo    | array | với tất  | cả các phần | tử 0 |     |
|     | print(a)            |       |       | #   | Prints | "[[   | 0. 0.]   |             |      |     |
|     |                     |       |       | #   |        | [     | 0. 0.]]" |             |      |     |
|     | b = np.ones((1,2))  |       |       | #   | Tạo    | array | với các  | phần từ 1   |      |     |
|     | print(b)            |       |       | #   | Prints | "[[   | 1. 1.]]" |             |      |     |
|     | c = np.full((2,2),  |       |       | 7)  | # Tạo  | array | với các  | phần tử     | 7    |     |

|     | 38       |             |     |     |     |          |          |            |       | Chương    | 2. Python | cơ bản |
| --- | -------- | ----------- | --- | --- | --- | -------- | -------- | ---------- | ----- | --------- | --------- | ------ |
|     | print(c) |             |     |     |     | # Prints |          | "[[ 7.     | 7.]   |           |           |        |
|     |          |             |     |     |     | #        |          | [ 7.       | 7.]]" |           |           |        |
|     | d        | = np.eye(2) |     |     |     | # Tạo    | identity | matrix     | kích  | thước 2*2 |           |        |
|     | print(d) |             |     |     |     | # Prints | "[[      | 1. 0.]     |       |           |           |        |
|     |          |             |     |     |     | #        |          | [ 0. 1.]]" |       |           |           |        |
e = np.random.random((2,2)) # Tạo array với các phần tử được tạo ngẫu nhiên
|       | print(e) |          |     |     |     |     | # Might | print | "[[ | 0.91940167 | 0.08143941]   |     |
| ----- | -------- | -------- | --- | --- | --- | --- | ------- | ----- | --- | ---------- | ------------- | --- |
|       |          |          |     |     |     |     | #       |       | [   | 0.68744134 | 0.87236687]]" |     |
| 2.5.1 | Array    | indexing |     |     |     |     |         |       |     |            |               |     |
Tươngtựnhưlist,numpyarraycũngcóthểslice.Tuynhiênvìnumpyarraycónhiềuchiều,nênkhi
dùngslicephảichỉđịnhrõchiềunào.
|     | import |                        | numpy | as      | np  |            |       |                |     |     |     |     |
| --- | ------ | ---------------------- | ----- | ------- | --- | ---------- | ----- | -------------- | --- | --- | --- | --- |
|     | #      | Tạo                    | array | 2 chiều | với | kích       | thước | (3, 4)         |     |     |     |     |
|     | #      | [[ 1                   | 2     | 3 4]    |     |            |       |                |     |     |     |     |
|     | #      | [ 5                    | 6     | 7 8]    |     |            |       |                |     |     |     |     |
|     | #      | [ 9                    | 10 11 | 12]]    |     |            |       |                |     |     |     |     |
|     | a      | = np.array([[1,2,3,4], |       |         |     | [5,6,7,8], |       | [9,10,11,12]]) |     |     |     |     |
# Dùng slide để lấy ra subarray gồm 2 hàng đầu tiên (1 & 2) và 2 cột (2 & 3).
|     | #          | Output  | là   | array | kích     | thước | 2*2  |          |       |     |     |     |
| --- | ---------- | ------- | ---- | ----- | -------- | ----- | ---- | -------- | ----- | --- | --- | --- |
|     | #          | [[2     | 3]   |       |          |       |      |          |       |     |     |     |
|     | #          | [6      | 7]]  |       |          |       |      |          |       |     |     |     |
|     | b          | = a[:2, | 1:3] |       |          |       |      |          |       |     |     |     |
|     | print(a[0, |         |      | 1])   | # Prints |       | "2"  |          |       |     |     |     |
|     | a[0,       | 1]      | = 77 |       | # Chỉnh  | sửa   | phần | tử trong | array |     |     |     |
|     | print(a[0, |         |      | 1])   | # Prints |       | "77" |          |       |     |     |     |
Bêncạnhđócũngcóthểdùngcácchỉsốvớisliceindex.Tuynhiênsốchiềuarraysẽgiảmđi.
|     | import |                        | numpy | as      | np   |            |     |                |     |     |     |     |
| --- | ------ | ---------------------- | ----- | ------- | ---- | ---------- | --- | -------------- | --- | --- | --- | --- |
|     | #      | Tạo                    | array | 2 chiều | kích | thước      | (3, | 4)             |     |     |     |     |
|     | #      | [[ 1                   | 2     | 3 4]    |      |            |     |                |     |     |     |     |
|     | #      | [ 5                    | 6     | 7 8]    |      |            |     |                |     |     |     |     |
|     | #      | [ 9                    | 10 11 | 12]]    |      |            |     |                |     |     |     |     |
|     | a      | = np.array([[1,2,3,4], |       |         |      | [5,6,7,8], |     | [9,10,11,12]]) |     |     |     |     |
row_r1 = a[1, :] # Lấy ra hàng thứ 2 trong a, output array 1 chiều
row_r2 = a[1:2, :] # Lấy ra hàng thứ 1&2 trong a, output array 2 chiều
|       | print(row_r1, |      |      | row_r1.shape) |       |     | # Prints | "[5  | 6 7 | 8] (4,)"    |     |     |
| ----- | ------------- | ---- | ---- | ------------- | ----- | --- | -------- | ---- | --- | ----------- | --- | --- |
|       | print(row_r2, |      |      | row_r2.shape) |       |     | # Prints | "[[5 | 6 7 | 8]] (1, 4)" |     |     |
| 2.5.2 | Các           | phép | tính | trên          | array |     |          |      |     |             |     |     |
Cácphéptínhvớimatrậnđượchỗtrợtrênnumpy

| 2.5 Thư                     | viện Numpy        |                   | 39  |
| --------------------------- | ----------------- | ----------------- | --- |
| import                      | numpy as np       |                   |     |
| x = np.array([[1,2],[3,4]], |                   | dtype=np.float64) |     |
| y = np.array([[5,6],[7,8]], |                   | dtype=np.float64) |     |
| # Tính                      | tổng              |                   |     |
| # [[ 6.0                    | 8.0]              |                   |     |
| # [10.0                     | 12.0]]            |                   |     |
| print(x                     | + y)              |                   |     |
| print(np.add(x,             | y))               |                   |     |
| # Phép                      | trừ               |                   |     |
| # [[-4.0                    | -4.0]             |                   |     |
| # [-4.0                     | -4.0]]            |                   |     |
| print(x                     | - y)              |                   |     |
| print(np.subtract(x,        |                   | y))               |     |
| # Phép                      | nhân element-wise |                   |     |
| # [[ 5.0                    | 12.0]             |                   |     |
| # [21.0                     | 32.0]]            |                   |     |
| print(x                     | * y)              |                   |     |
| print(np.multiply(x,        |                   | y))               |     |
| # Phép                      | chia element-wise |                   |     |
| # [[ 0.2                    | 0.33333333]       |                   |     |
| # [ 0.42857143              | 0.5               | ]]                |     |
| print(x                     | / y)              |                   |     |
| print(np.divide(x,          | y))               |                   |     |
| # Tính                      | căn bậc hai       |                   |     |
| # [[ 1.                     | 1.41421356]       |                   |     |
| # [ 1.73205081              | 2.                | ]]                |     |
print(np.sqrt(x))
Phéptoán*dùngđểnhânelement-wisechứkhôngphảinhânmatrậnthôngthường.Thayvàođó
dùngnp.dotđểnhân2matrận.
| import | numpy as np |     |     |
| ------ | ----------- | --- | --- |
x = np.array([[1,2],[3,4]])
y = np.array([[5,6],[7,8]])
v = np.array([9,10])
| w = np.array([11, | 12])            |        |     |
| ----------------- | --------------- | ------ | --- |
| # Nhân            | ma trận, output | số 219 |     |
print(v.dot(w))
| print(np.dot(v, | w))             |             |     |
| --------------- | --------------- | ----------- | --- |
| # Nhân          | ma trận; output | ma trận 2*2 |     |

| 40         |     |     |     |     | Chương | 2. Python | cơ bản |
| ---------- | --- | --- | --- | --- | ------ | --------- | ------ |
| # [[19 22] |     |     |     |     |        |           |        |
| # [43 50]] |     |     |     |     |        |           |        |
print(x.dot(y))
| print(np.dot(x, | y)) |     |     |     |     |     |     |
| --------------- | --- | --- | --- | --- | --- | --- | --- |
Numpycũnghỗtrợtínhtổngarraytheocácchiềukhácnhau
| import numpy | as np |     |     |     |     |     |     |
| ------------ | ----- | --- | --- | --- | --- | --- | --- |
x = np.array([[1,2],[3,4]])
print(np.sum(x)) # Tính tổng tất cả phần tử trong array; prints "10"
print(np.sum(x, axis=0)) # Tính tổng phần tử mỗi hàng; prints "[4 6]"
print(np.sum(x, axis=1)) # Tính tổng phần tử mỗi cột; prints "[3 7]"
2.5.3 Broadcasting
Broadcastinglàmộtkĩthuậtchophépnumpylàmviệcvớicácarraycóshapekhácnhaukhithực
hiệncácphéptoán.
| import numpy | as np |     |     |     |     |     |     |
| ------------ | ----- | --- | --- | --- | --- | --- | --- |
# Cộng vector v với mỗi hàng của ma trận x, kết quả lưu ở ma trận y.
| x = np.array([[1,2,3], |           | [4,5,6],  | [7,8,9],   | [10, 11,    | 12]]) |     |     |
| ---------------------- | --------- | --------- | ---------- | ----------- | ----- | --- | --- |
| v = np.array([1,       | 0,        | 1])       |            |             |       |     |     |
| y = np.empty_like(x)   |           | # Tạo     | 1 array có | chiều giống | x     |     |     |
| # Dùng loop            | để vector | v với mỗi | hàng của   | ma trận     |       |     |     |
| for i in               | range(4): |           |            |             |       |     |     |
| y[i,                   | :] = x[i, | :] + v    |            |             |       |     |     |
print(y)
| # Kết quả   | của y        |       |        |     |     |     |     |
| ----------- | ------------ | ----- | ------ | --- | --- | --- | --- |
| # [[ 2 2    | 4]           |       |        |     |     |     |     |
| # [ 5 5     | 7]           |       |        |     |     |     |     |
| # [ 8 8     | 10]          |       |        |     |     |     |     |
| # [11 11    | 13]]         |       |        |     |     |     |     |
| # Cộng kiểu | broadcasting | trong | python |     |     |     |     |
| print(x +   | v)           |       |        |     |     |     |     |
# Kết quả
| # [[ 2 2    | 4]     |            |     |     |     |     |     |
| ----------- | ------ | ---------- | --- | --- | --- | --- | --- |
| # [ 5 5     | 7]     |            |     |     |     |     |     |
| # [ 8 8     | 10]    |            |     |     |     |     |     |
| # [11 11    | 13]]   |            |     |     |     |     |     |
| # 2 kết quả | cho ra | giống nhau |     |     |     |     |     |
2.6 Matplotlib
Thư viện matplotlib dùng để vẽ đồ thị. Phần này tôi đi qua các tính năng cơ bản của module
matplotlib.pyplot

2.6 Matplotlib 41
Hàmplotđểvẽdữliệu2dtrongpython
| import numpy             | as  | np       |             |     |
| ------------------------ | --- | -------- | ----------- | --- |
| import matplotlib.pyplot |     |          | as plt      |     |
| # Tính tọa               | độ  | x, y cho | đồ thị hình | sin |
| x = np.arange(0,         |     | 3 *      | np.pi, 0.1) |     |
y = np.sin(x)
| # Plot the  | points | using | matplotlib |     |
| ----------- | ------ | ----- | ---------- | --- |
| plt.plot(x, | y)     |       |            |     |
plt.show() # You must call plt.show() to make graphics appear.
Ta có thể vẽ nhiều đường trên 1 đồ thị cũng như thêm tên đồ thị, tên trục x, y cũng như tên các
đườngtươngứnglênđồthị.
| import numpy             | as        | np       |                 |        |
| ------------------------ | --------- | -------- | --------------- | ------ |
| import matplotlib.pyplot |           |          | as plt          |        |
| # Tính tọa               | độ        | x, y cho | đồ thị sin      | và cos |
| x = np.arange(0,         |           | 3 *      | np.pi, 0.1)     |        |
| y_sin =                  | np.sin(x) |          |                 |        |
| y_cos =                  | np.cos(x) |          |                 |        |
| # Vẽ đồ                  | thị sin,  | cos      | dùng matplotlib |        |
| plt.plot(x,              | y_sin)    |          |                 |        |
| plt.plot(x,              | y_cos)    |          |                 |        |
| plt.xlabel('x            |           | label')  |                 |        |
axis
| plt.ylabel('y |     | label') |     |     |
| ------------- | --- | ------- | --- | --- |
axis
| plt.title('Sine     |     | and | Cosine')   |     |
| ------------------- | --- | --- | ---------- | --- |
| plt.legend(['Sine', |     |     | 'Cosine']) |     |
plt.show()

| 42  |     |     |     | Chương | 2. Python | cơ bản |
| --- | --- | --- | --- | ------ | --------- | ------ |
Bêncạnhđấytacóthểvẽnhiềusubplotvàmỗiđồthịtrên1subplotriêng.
| import numpy             | as np       |              |        |     |     |     |
| ------------------------ | ----------- | ------------ | ------ | --- | --- | --- |
| import matplotlib.pyplot |             | as plt       |        |     |     |     |
| # Tính tọa               | độ x, y cho | đồ thị sin,  | cos    |     |     |     |
| x = np.arange(0,         | 3 *         | np.pi, 0.1)  |        |     |     |     |
| y_sin =                  | np.sin(x)   |              |        |     |     |     |
| y_cos =                  | np.cos(x)   |              |        |     |     |     |
| # Trên grid              | kích thước  | 2*1, vẽ trên | grid 1 |     |     |     |
| plt.subplot(2,           | 1, 1)       |              |        |     |     |     |
| plt.plot(x,              | y_sin)      |              |        |     |     |     |
plt.title('Sine')
| # Trên grid    | kích thước | 2*1, vẽ trên | grid 2 |     |     |     |
| -------------- | ---------- | ------------ | ------ | --- | --- | --- |
| plt.subplot(2, | 1, 2)      |              |        |     |     |     |
| plt.plot(x,    | y_cos)     |              |        |     |     |     |
plt.title('Cosine')
plt.show()

2.6 Matplotlib 43

II
Machine learning cơ bản
3 Linear regression .................... 47
3.1 Bàitoán
3.2 Thiếtlậpcôngthức
3.3 Thuậttoángradientdescent
3.4 Matrận
3.5 Sosánhcáclossfunction
3.6 Giảibằngđạisốtuyếntính
3.7 Pythoncode
3.8 Bàitập
4 Logistic regression ................... 65
4.1 Bàitoán
4.2 Xácsuất
4.3 Hàmsigmoid
4.4 Thiếtlậpbàitoán
4.5 Chainrule
4.6 Quanhệgiữaphầntrămvàđườngthẳng
4.7 Ứngdụng
4.8 Pythoncode
4.9 Bàitập

3. Linear regression
Thuậttoánlinearregressiongiảiquyếtcácbàitoáncóđầuralàgiátrịthực,vídụ:dựđoángiánhà,
dựđoángiácổphiếu,dựđoántuổi,...
3.1 Bài toán
Bạnlàmởcôngtybấtđộngsản,bạncódữliệuvềdiệntíchvàgiánhà,giờcómộtngôinhàmới
bạnmuốnướctínhxemgiángôinhàđókhoảngbaonhiêu.Trênthựctếthìgiánhàphụthuộcrất
nhiềuyếutố:diệntích,sốphòng,gầntrungtâmthươngmại,..nhưngđểchobàitoánđơngiảngiả
sửgiánhàchỉphụthuộcvàodiệntíchcănnhà.Bạncódữliệuvềdiệntíchvàgiábáncủa30căn
nhànhưsau:
Diệntích(m2) Giábán(triệuVNĐ)
30 448.524
32.4138 509.248
34.8276 535.104
37.2414 551.432
39.6552 623.418
... ...
Khicódữliệumìnhsẽvisualizedữliệulênhình3.1
Nếugiờyêucầubạnướclượngnhà50métvuôngkhoảngbaonhiêutiềnthìbạnsẽlàmthếnào?Vẽ
mộtđườngthẳnggầnvớicácđiểmtrênnhấtvàtínhgiánhàởđiểm50nhưởhình3.2
Vềmặtlậptrìnhcũngcầnlàm2việcnhưvậy:
1. Training:Tìmđườngthẳng(model)gầncácđiểmtrênnhất.Mọingườicóthểvẽngayđược
đườngthẳngmôtảdữliệutừhình1,nhưngmáytínhthìkhông,nóphảiđitìmbằngthuật
toánGradientdescentởphíadưới.(Từmodelvàđườngthẳngđượcdùngthaythếlẫnnhau
trongphầncònlạicủabàinày).
2. Prediction:Dựđoánxemgiácủangôinhà50m2 cógiábaonhiêudựatrênđườngtìmđượcở
phầntrên.

| 48  |     |     | Chương | 3. Linear regression |
| --- | --- | --- | ------ | -------------------- |
Hình3.1:Đồthịquanhệgiữadiệntíchvàgiánhà.
| 3.2 Thiết | lập công | thức |     |     |
| --------- | -------- | ---- | --- | --- |
3.2.1 Model
Phươngtrìnhđườngthẳngcódạngy=ax+bvídụhình3.3.Thayvìdùngkíhiệua,bchophương
trìnhđườngthẳng;đểtiệnchobiểudiễnmatrậnphầnsautasẽthayw =a,w =b
|     |     |     | 1   | 0   |
| --- | --- | --- | --- | --- |
Nênphươngtrìnhđượcviếtlạithành:y=w ∗x+w =>Việctìmđườngthẳnggiờthànhviệctìm
1 0
| w   | ,w . |     |     |     |
| --- | ---- | --- | --- | --- |
| 0   | 1    |     |     |     |
Để tiện cho việc thiết lập công thức, ta sẽ đặt ký hiệu cho dữ liệu ở bảng dữ liệu: (x ,y ) =
1 1
| (30,448.524),(x |     | ,y )=(32.4138,509.248),.. |     |     |
| --------------- | --- | ------------------------- | --- | --- |
2 2
Tức là nhà diện tích x thực sự có giá y . Còn giá trị mà model hiện tại đang dự đoán kí hiệu là
i i
| yˆ         | =w ∗x +w |     |     |     |
| ---------- | -------- | --- | --- | --- |
| i          | 1 i      | 0   |     |     |
| 3.2.2 Loss | function |     |     |     |
Việctìmw ,w cóthểđơngiảnnếulàmbằngmắtnhưngmáytínhkhôngbiếtđiềuđấy,nênban
0 1
đầugiátrịđượcchọnngẫunhiênvídụw =0,w =1sauđấyđượcchỉnhdần.
0 1
Rõ ràng có thể thấy đường y = x như ở hình 3.4 không hề gần các điểm hay không phải là
đườngmàtacầntìm.Vídụtạiđiểmx=42(nhà42m2 )giáthậtlà625triệunhưnggiámàmodel
dựđoánchỉlà42triệu.

| 3.2 Thiết lập | công thức | 49  |
| ------------- | --------- | --- |
Hình3.2:Ướctínhgiácănnhà50m2
Hình3.4:Sựkhácnhautạiđiểmx=42củamodelđườngthẳngy=xvàgiátrịthựctếởbảng1

| 50  |     |     | Chương | 3. Linear regression |
| --- | --- | --- | ------ | -------------------- |
Hình3.3:Vídụđườngthẳngy=x+1(a=1vàb=1)
Nêngiờcần1hàmđểđánhgiálàđườngthẳngvớibộthamsố(w ,w )=(0,1)cótốthaykhông.
0 1
1
Vớimỗiđiểmdữliệu(x,y)độchênhlệchgiữagiáthậtvàgiádựđoánđượctínhbằng: ∗(yˆ −y)2.
i i i i
2
Vàđộchênhlệchtrêntoànbộdữliệutínhbằngtổngchênhlệchcủatừngđiểm:
1 1 N
|     | ∗(∑(yˆ −y)2)(Nlàsốđiểmdữliệu).Nhậnxét: |     |     |     |
| --- | -------------------------------------- | --- | --- | --- |
| J=  | ∗ i                                    | i   |     |     |
2 N
i=1
• Jkhôngâm
• Jcàngnhỏthìđườngthẳngcànggầnđiểmdữliệu.NếuJ=0thìđườngthẳngđiquatấtcác
điểmdữliệu.
Jđượcgọilàlossfunction,hàmđểđánhgiáxembộthamsốhiệntạicótốtvớidữliệukhông.
=> Bài toán tìm đường thẳng gần các điểm dữ liệu nhất trở thành tìm w ,w sao cho hàm J
0 1
đạtgiátrịnhỏnhất.
Tóm tắt: Cần tìm đường thẳng (model) fit nhất với dữ liệu, tương ứng với việc tìm tham số
| w ,w                                          | đểcựctiểuhóahàmJ. |     |     |     |
| --------------------------------------------- | ----------------- | --- | --- | --- |
| 0                                             | 1                 |     |     |     |
| GiờcầnmộtthuậttoánđểtìmgiátrịnhỏnhấtcủahàmJ(w |                   |     | ,w  |     |
0 1 ).Đóchínhlàthuậttoángradient
descent.
| 3.3 Thuật | toán gradient | descent |     |     |
| --------- | ------------- | ------- | --- | --- |
| 3.3.1 Đạo | hàm là gì     |         |     |     |
Cónhiềungườicóthểtínhđượcđạohàmcủahàm f(x)=x2 hay f(x)=sin(cos(x))nhưngvẫn
khôngbiếtthựcsựđạohàmlàgì.Theotiếnghánđạolàconđường,hàmlàhàmsốnênđạohàmchỉ
sựbiếnđổicủahàmsốhaycótênthânthươnghơnlàđộdốccủađồthị.

3.3 Thuật toán gradient descent 51
Hình3.5:Đồthịy=x2
df(x)
Nhưmọingườiđãhọcđạohàm f(x)=x2 là f(cid:48)(x)= =2∗x(hoàntoàncóthểchứngminh
dx
từ định nghĩa nhưng cấp 3 mọi người đã học quá nhiều về công thức nên tôi không đề cập lại).
Nhậnxét:
• f’(1)=2*1<f’(2)=2*2nênmọingườicóthểthấytrênhìnhlàđồthịtạiđiểmx=2dốc
hơnđồthịtạiđiểmx=1,tuynhiênf’(-2)=-4<f’(-1)=-2nhưngđồthịtạix=-2dốchơn
đồthịtạix=-1=>trịtuyệtđốicủađạohàmtạimộtđiểmcànglớnthìđồthịtạiđiểmđấy
càngdốc.
• f’(-1)=2*(-1)=-2<0=>đồthịđanggiảmhaykhităngxthìysẽgiảm;ngượclạiđạohàm
tạiđiểmnàođómàdươngthìđồthịtạiđiểmđấyđangtăng.
3.3.2 Gradient descent
Gradientdescentlàthuậttoántìmgiátrịnhỏnhấtcủahàmsốf(x)dựatrênđạohàm.Thuậttoán:
1. Khởitạogiátrịx=x tùyý
0
2. Gánx=x-learning_rate*f’(x)(learning_ratelàhằngsốdươngvídụlearning_rate=0.001)
3. Tínhlạif(x):Nếuf(x)đủnhỏthìdừnglại,ngượclạitiếptụcbước2
Thuật toán sẽ lặp lại bước 2 một số lần đủ lớn (100 hoặc 1000 lần tùy vào bài toán và hệ số
learning_rate)chođếnkhif(x)đạtgiátrịđủnhỏ.Vídụcầntìmgiátrịnhỏnhấthàmy=x2,hàm
nàyaicũngbiếtlàgiágiátrịnhỏnhấtlà0tạix=0nhưngđểchomọingườidễhìnhdunghơnvề
thuậttoánGradientdescentnêntôilấyvídụđơngiản.

52 Chương 3. Linear regression
Hình3.6:Vídụvềthuậttoángradientdescent
1. Bước1:Khởitạogiátrịngẫunhiênx=-2(điểmA).
2. Bước2:DoởAđồthịgiảmnênf’(x=-2)=2*(-2)=-4<0=>Khigánx=x-learning_rate
*f’(x)nênxtăngnênđồthịbướctiếptheoởđiểmC.Tiếptụcthựchiệnbước2,gánx=x-
learning_rate*f’(x)thìđồthịởđiểmD,...=>hàmsốgiảmdầndầntiếntớigiátrịnhỏnhất.
MoịngườicóđểýlàtrịtuyệtđốicủađạohàmtạiAlớnhơntạiCvàtạiClớnhơntạiDkhông?Đến
khiđếngầnđiểmđạtgiátrịnhỏnhấtx=0,thìđạohàmxấpxỉ0đếnkhihàmđạtgiátrịnhỏnhất
tạix=0,thìđạohàmbằng0,nêntạiđiểmgầngiátrịnhỏnhấtthìbước2gánx=x-learning_rate
*f’(x)làkhôngđángkểvàgầnnhưlàgiữnguyêngiátrịcủax.
Tương tự nếu giá trị khởi tạo tại x = 2 (tại B) thì đạo hàm tại B dương nên do x = x - learn-
ing_rate*f’(x)giảm->đồthịởđiểmE->rồitiếptụcgánx=x-learning_rate*f’(x)thìhàmf(x)
cũngsẽgiảmdầndầnđếngiátrịnhỏnhất.
Ví dụ: chọn x = 10, learning_rate = 0.1, bước 2 sẽ cập nhất x = x - learning_rate*f’(x) = x -
learning_rate*2*x,giátrịf(x)=x2 sẽthayđổiquacáclầnthựchiệnbước2nhưsau:
Lần x f(x)
1 8.00 64.00
2 6.40 40.96
3 5.12 26.21
4 4.10 16.78
5 3.28 10.74
6 2.62 6.87
7 2.10 4.40
8 1.68 2.81
9 1.34 1.80
10 1.07 1.15

| 3.3 Thuật | toán gradient | descent |     |     | 53  |
| --------- | ------------- | ------- | --- | --- | --- |
Hình3.7:Vídụvềthuậttoángradientdescent
| import | numpy as np       |        |     |     |     |
| ------ | ----------------- | ------ | --- | --- | --- |
| import | matplotlib.pyplot | as plt |     |     |     |
x = 10
y = []
| for i | in range(10): |     |     |     |     |
| ----- | ------------- | --- | --- | --- | --- |
| x     | = x - 0.1 * 2 | * x |     |     |     |
y.append(x**2)
plt.plot(y)
| plt.xlabel('Số | lần') |     |     |     |     |
| -------------- | ----- | --- | --- | --- | --- |
plt.ylabel('f(x)')
| plt.title('Giá | trị | f(x) sau số lần | thực hiện | bước 2') |     |
| -------------- | --- | --------------- | --------- | -------- | --- |
plt.show()
Nhậnxét:
• Thuật toán hoạt động rất tốt trong trường hợp không thể tìm giá trị nhỏ nhất bằng đại số
tuyếntính.
• Việcquantrọngnhấtcủathuậttoánlàtínhđạohàmcủahàmsốtheotừngbiếnsauđólặplại
bước2.
Việcchọnhệsốlearning_ratecựckìquantrọng,có3trườnghợp:
• Nếulearning_ratenhỏ:mỗilầnhàmsốgiảmrấtítnêncầnrấtnhiềulầnthựchiệnbước2để
hàmsốđạtgiátrịnhỏnhất.
• Nếulearning_ratehợplý:saumộtsốlầnlặpbước2vừaphảithìhàmsẽđạtgiátrịđủnhỏ.
• Nếulearning_ratequálớn:sẽgâyhiệntượngovershoot(nhưtronghình3.8)vàkhôngbao
giờđạtđượcgiátrịnhỏnhấtcủahàm.

|     | 54  |     |     |     |     |     | Chương | 3. Linear regression |
| --- | --- | --- | --- | --- | --- | --- | ------ | -------------------- |
Hình3.8:Cácgiátrịlearning_ratekhácnhau[13]
Cáchtốtnhấtđểkiểmtralearning_ratehợplýhaykhônglàkiểmtragiátrịhàmf(x)saumỗilần
thực hiện bước 2 bằng cách vẽ đồ thị với trục x là số lần thực hiện bước 2, trục y là giá trị loss
functiontươngứngởbướcđấy.
Hình3.9:Losslàgiátrịcủahàmcầntìmgiátrịnhỏnhất,Epochởđâylàsốcầnthựchiệnbước2
[13]
| 3.3.3 | Áp  | dụng vào | bài toán |     |     |     |     |     |
| ----- | --- | -------- | -------- | --- | --- | --- | --- | --- |
Tacầntìmgiátrịnhỏnhấtcủahàm
|     |     |        |      | N             | N       |     |          |     |
| --- | --- | ------ | ---- | ------------- | ------- | --- | -------- | --- |
|     |     |        | 1 1  |               | 1 1     |     |          |     |
|     |     | J(w ,w | )= ∗ | ∗(∑(yˆ −y)2)= | ∗ ∗(∑(w | +w  | ∗x −y)2) |     |
|     |     | 0 1    |      | i i           |         | 0   | 1 i i    |     |
|     |     |        | 2 N  |               | 2 N     |     |          |     |
|     |     |        |      | i=1           | i=1     |     |          |     |
f(x)
Tuynhiêndogiátrịnhỏnhấthàmf(x)giốngvớihàm (vớiN>0)nêntasẽđitìmgiátrịnhỏ
N
nhấtcủahàm:
N
1
|     |     | J(w ,w | )= ∗(∑(w | +w ∗x | −y)2) |     |     |     |
| --- | --- | ------ | -------- | ----- | ----- | --- | --- | --- |
|     |     | 0 1    |          | 0 1   | i i   |     |     |     |
2
i=1

| 3.4 Ma | trận |     |     |     | 55  |
| ------ | ---- | --- | --- | --- | --- |
Việctìmgiátrịlớnnhấthàmnàyhoàntoàncóthểgiảiđượcbằngđạisốtuyếntínhnhưngđểgiới
thiệuthuậttoánGradientdescentchobàiNeuralnetworknêntôisẽápdụngGradientdescentluôn.
Việc quan trọng nhất của thuật toán gradient descent là tính đạo hàm của hàm số nên giờ ta
sẽđitínhđạohàmcủalossfunctiontheotừngbiến.
Nhắclạikiếnthứch’(x)=f(g(x))’=f’(g)*g’(x).Vídụ:
h(x) = (3x+1)2 thì f(x) = x2,g(x) = 3x+1 => h(cid:48)(x) = f(cid:48)(g)∗g(cid:48)(x) = f(cid:48)(3x+1)∗g(cid:48)(x) =
2∗(3x+1)∗3=6∗(3x+1).
1
−y)2
| Tại1điểm(x,y)gọi |     | f(w | ,w )= | ∗(w +w ∗x |     |
| ---------------- | --- | --- | ----- | --------- | --- |
|                  | i i | 0   | 1 2   | 0 1       | i i |
Tacó:
df
| =w  | +w ∗x | −y  |     |     |     |
| --- | ----- | --- | --- | --- | --- |
|     | 0 1   | i i |     |     |     |
dw 0
df
| =x  | ∗(w +w | ∗x −y) |     |     |     |
| --- | ------ | ------ | --- | --- | --- |
|     | i 0    | 1 i    | i   |     |     |
dw
1
Dođó
dJ N
| = ∑(w | +w  | ∗x −y) |     |     |     |
| ----- | --- | ------ | --- | --- | --- |
| dw    | 0   | 1 i    | i   |     |     |
0 i=1
dJ N
∑x
| =   | i ∗(w 0 | +w 1 ∗x | i −y) i |     |     |
| --- | ------- | ------- | ------- | --- | --- |
dw
1 i=1
3.4 Ma trận
| 3.4.1 Ma trận | là gì |     |     |     |     |
| ------------- | ----- | --- | --- | --- | --- |
Matrậnlàmộtmảngchữnhậtcómhàngvàncột,tagọilàmatrậnm*n(sốhàngnhânsốcột).
Hình3.10:Matrậnkíchthướcm*n
Vídụvềmatrận3*4

| 56  |     |     |     | Chương | 3. Linear regression |
| --- | --- | --- | --- | ------ | -------------------- |
Hình3.11:Matrậnkíchthước3*4
ChỉsốmatrậnthìhàngtrướccộtsauvídụA[1,2]=-5(hàng1,cột2);A[3,1]=4(hàng3,cột1)
| 3.4.2 Phép | nhân ma | trận |     |     |     |
| ---------- | ------- | ---- | --- | --- | --- |
PhéptínhnhânmatrậnA*BchỉthựchiệnđượckhisốcộtcủaAbằngsốhàngcủaB,hayAcó
kíchthướcm*nvàBcókíchthướcn*k.
n
| MatrậnC=A*BthìCcókíchthướcm*kvàC[i,j]=∑ |     |     |     | A[i,k]∗B[k,j] |     |
| --------------------------------------- | --- | --- | --- | ------------- | --- |
k=1
Hình3.12:Vídụphépnhânmatrận
Vídụ:
C[1][1]=A[1][1]∗B[1][1]+A[1][2]∗B[2][1]=ax+cy
C[2][1]=A[2][1]∗B[1][1]+A[2][2]∗B[2][1]=bx+dy
| 3.4.3 Element-wise |     | multiplication | matrix |     |     |
| ------------------ | --- | -------------- | ------ | --- | --- |
MatrậnAvàBcùngkíchthướcm*nthìphéptínhnàychoramatrậnCcùngkíchthướcm*nvà
C[i,j]=A[i,j]*B[i,j].HaylàmỗiphầntửởmatrậnCbằngtích2phầntửtươngứngởAvàB.
KíhiệuC=A⊗B,vídụ:
Hình3.13:Vídụelement-wise
| 3.4.4 Biểu | diễn bài | toán |     |     |     |
| ---------- | -------- | ---- | --- | --- | --- |
Dovớimỗiđiểmx,y tacầnphảitính(w +w ∗x −y)nênthayvìtínhchotừngđiểmdữliệu
|     |     | i i | 0 1 | i i |     |
| --- | --- | --- | --- | --- | --- |
mộttasẽbiểudiễndướidạngmatrận,Xkíchthướcn*2,Ykíchthướcn*1(nlàsốđiểmdữliệu
trongtậpdữliệumàtacó).

|     | 3.5 | So sánh các | loss function | 57  |
| --- | --- | ----------- | ------------- | --- |
Hình3.14:Biểudiễnbàitoándạngmatrận
X[:,i]hiểulàmatrậnkíchthướcn*1lấydữliệutừcộtthứicủamatrậnX,nhưngdotrongpython
chỉsốbắtđầutừ0,nêncộtđầutiênlàcột0,cộtthứhailàcột1,....Phéptínhsum(X)làtínhtổng
tấtcảcácphầntửtrongmatrậnX.
Hình3.15:Biểudiễnđạohàmdạngmatrận
| 3.5   | So   | sánh các loss | function       |     |
| ----- | ---- | ------------- | -------------- | --- |
| 3.5.1 | Mean | Absolute      | Error, L1 Loss |     |
MeanAbsoluteError(MAE)haycònđượcgọilàL1Losslàmộtlossfunctionđượcsửdụngcho
cácmôhìnhhồiquy,đặcbiệtchocácmôhìnhhồiquytuyếntính.MAEđượctínhbằngtổngcác
trịtuyệtđốicủahiệugiữagiátrịthực(y:target)vàgiátrịmàmôhìnhcủachúngradựđoán(y:
i (cid:98)i
predicted).
∑ n |y −y |
i=1 i (cid:98)i
|     |     |     | MAE = | (3.1) |
| --- | --- | --- | ----- | ----- |
n
| 3.5.2 | Mean | Square Error, | L2 Loss |     |
| ----- | ---- | ------------- | ------- | --- |
MeanSquareError(MSE)haycònđượcgọilàL2Losslàmộtlossfunctioncũngđượcsửdụng
chocácmôhìnhhồiquy,đặcbiệtlàcácmôhìnhhồiquytuyếntính.MSEđượctínhbằngtổngcác

58 Chương 3. Linear regression
bìnhphươngcủahiệugiữagiátrịthực(y:target)vàgiátrịmàmôhìnhcủachúngradựđoán(y:
i (cid:98)i
predicted).
MSE = ∑ n i=1 (y i −y (cid:98)i )2 (3.2)
n
3.5.3 So sánh MAE và MSE (L1 Loss và L2 Loss)
Đểtìmđiểmcựctiểucủacáchàmsố,thôngthườngcáchđơngiảnnhấtchúngtanghĩđếnchính
làtìmđạohàmcủahàmsốrồitìmđiểmmàtạiđóđạohàmcủahàmsốbằng0.Nhưvậysẽcó1
bướcđạohàm,hiểnnhiêntìmđạohàmcủaMSEsẽđơngiảnhơnrấtnhiềusovớiMAE.Tuynhiên,
MAEthìđemlạikếtquảtốthơnđốivớicácdữliệucóoutlier(điểmdịbiệt-lànhữngđiểmcógiá
trịkhácxasovớiphầncònlạicủadữliệu).
Hình3.16:Dữliệubịoutlier
ĐẩutiênhãyđểýđếnMSE,tacóy −y =e,e2 sẽvôcùnglớnnếue>1.Nếubậccủaecànglớn
i (cid:98)i
thìgiátrịhàmLosscũngcànglớnhơn.Vìvậynếunhưchúngtacó1outliertrongbộdữliệu,giá
trịcủaesẽvôcùnglớn,cóthểtiếntới∞vàkhiđó,e2 cóthểsẽtiếntới∞,khiđógiátrịMSEcực
kìlớn.
NgượclạivớiMSE,nếutacógiátrịelớn(e>1)thì|e|vẫnsẽlớn,nhưnghiểnnhiênnhỏhơn
nhiềusovớie2.
Do đó khi tối ưu loss function, L2 phạt mạnh hơn với các điểm outlier và model sẽ bị kéo về
phíaoutlierhơn.DođóMSEbịảnhhưởngbởioutliervàL1tốthơnđốivớicácdữliệucóoutlier.
TuyvậyđạohàmcủaMAE(hayL1Loss)tínhtoánkhóhơnnhiềusovớiMSE(hayL2Loss).Cùng
thửtínhtoánnhé.

| 3.6    | Giải bằng | đại số | tuyến tính |     |     | 59  |
| ------ | --------- | ------ | ---------- | --- | --- | --- |
| Tađặty | −y        | =e.    |            |     |     |     |
i (cid:98)i
(cid:16)√
|     |     |               | (cid:17)(cid:48)            | 1                  | e               |       |
| --- | --- | ------------- | --------------------------- | ------------------ | --------------- | ----- |
|     |     | |e|(cid:48) = | e2 =                        | √ ∗ 2e ∗ e(cid:48) | = √ ∗ e(cid:48) | (3.3) |
|     |     |               |                             | 2 e2               | e2              |       |
|     |     |               | (cid:0) e2(cid:1)(cid:48) = | 2e ∗ e(cid:48)     |                 | (3.4) |
ĐểdễhiểuhơntạisaoMAEvàMSEcósựkhácnhaunhưvậyvớicácoutlier,hãycùnglàm1vídụ
đơngiảnsau:Giảsửmìnhcó4điểmdữliệu1,2,4,33.MìnhcùngtìmthửnghiệmtheoL1vàL2
nhé.
Tìmmincủa:
a)L1=|x−1|+|x−2|+|x−4|+|x−33|
+)-∞<x≤1:L1=40-4xđạtmin=36tạix=1
+)1<x≤2:L1=38-2xđạtmin=34tạix=2
+)2<x≤4:L1=34
+)4<x≤33:L1=2x+26>34
+)33<x≤+∞:L1=4x-40đạtmin>4*33-40=92
VậyL1đạtmin=34tại2≤x≤4
b)L2=(x−1)2+(x−2)2+(x−4)2+(x−33)2
| L2(cid:48)=2 | ∗ (x−1+x−2+x−4+x−33) |     |     | = ⇔ x= |     |     |
| ------------ | -------------------- | --- | --- | ------ | --- | --- |
|              |                      |     |     | 0      | 10  |     |
L2đạtmin=710tạix=10.
Trongdãysố1,2,4,33thìcó33làgiátrịngoạilai,L2đạtminlớnhơnrấtnhiềusovớiL1.Vàđể
1+2+4+33
ýhơnthìthấyL2đạtmintạitrungbình(mean)củacácgiátrị =10cònL1đạtmin
4
tạitrungvị(median)củacácgiátrịđó=>DođóL1sẽtốthơnvớidữliệucócácoutlier.
Tiêuchíxâydựnghàmlossfucntionlàkhôngâmvàlosscàngnhỏthìmodelcàngtốtvớidữliêu.
Từđầuđếngiờcólẽcácbạnvẫnthắcmắctạisaotrongcáchàmlosschỉdùngtrịtuyệtđối,bậc2,
thếbậc2nthìsao?Câutrảlờilàbạnchọnbậccàngcaothìcàngbịảnhhưởngbởioutlier.Vídụso
sánhcáclossfunctionởhình3.17.Và2lossbạnhaygặpnhấtsẽlàL1(MeanAbsoulteError)và
L2(MeanSquareError).
| 3.6 Giải | bằng | đại số tuyến | tính |     |     |     |
| -------- | ---- | ------------ | ---- | --- | --- | --- |
]T
w = [w , w , w , ..., w làvectohệsốcầnphảitốiưu,w thườnghayđượcgọilàbias.
|     | (cid:104) 0 1 | 2       | m (cid:105) |     | 0   |     |
| --- | ------------- | ------- | ----------- | --- | --- | --- |
|     | (i)           | (i) (i) |             |     |     |     |
x(i)= 1, x , x , ..., x làdữliệuthứitrongbộnsốlượngdữliệuquansátđược,mỗidữliệu
|     | 1   | 2 m |     |     |     |     |
| --- | --- | --- | --- | --- | --- | --- |
cómgiátrị.
| =⇒  | y(cid:99)(i)=x(i)w |     |     |     |     |     |
| --- | ------------------ | --- | --- | --- | --- | --- |
BiểudiễntổngquátbàitoánLinearRegression:
|     | ∈Rn∗(m+1),w∈R(m+1)∗1, |     | y∈Rn∗1 |     |     |     |
| --- | --------------------- | --- | ------ | --- | --- | --- |
X

| 60  |     |     |     |     |     |     |     |     |     | Chương | 3. Linear | regression |     |     |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | ------ | --------- | ---------- | --- | --- |
Hình3.17:Sosánhcáclossfucntion
|     |         |     |     |     |     |    |     | (1)      |     | (1) |        |     | (1)         | (1) |
| --- | ------- | --- | --- | --- | --- | --- | --- | -------- | --- | ---- | ------- | --- | ----------- | ---- |
|     |  x(1) |     |    | w  |     | w   | +w  | x +...+w |     | x    | y(1)−(w |     | +w x +...+w | x    |
|     |         |     |     | 0   |     |     | 0   | 1 1      | m   | m    |         | 0   | 1 1         | m m  |
 x(2)   w 1  w +w x (2) +...+w x (2)  y(2)−(w +w x (2) +...+w x (2)
| X=                                         |       | , w=                       |       | , yˆ=Xw=                   |     |                             | 0           | 1 1          | m                       | m , y−yˆ=                  |        | 0   | 1 1         | m m  |
| ------------------------------------------ | ----- | --------------------------- | ----- | --------------------------- | --- | ---------------------------- | ----------- | ------------ | ----------------------- | --------------------------- | ------- | --- | ----------- | ----- |
|                                            |      |                             |      |                             |     |                             |             |              |                         |                            |        |     |             |      |
|                                            |  ... |                            | ... |                             |     |                              |             | ...          |                         |                             |         |     | ...         |       |
|                                            |       |                             |       |                             |     |                             |             |              |                         |                            |        |     |             |      |
|                                            | x(n)  |                             |       | w                           |     |                              |             | (n)          |                         | (n)                         |         |     | (n)         | (n)   |
|                                            |       |                             |       | m                           |     | w                            | +w          | x +...+w     |                         | x                           | y(n)−(w |     | +w x +...+w | x     |
|                                            |       |                             |       |                             |     |                              | 0           | 1 1          | m                       | m                           |         | 0   | 1 1         | m m   |
|                                            |       |                             |       | (cid:16)                    |     | (cid:17)2                    |             | (cid:0)      |                         | (cid:1)2                    |         |     |             |       |
| Hàmloss:L=                                 |       |                             | 1∗1∑  | n y(i)−y(cid:99)(i)         |     | =                            | 1∗1∑        | n y(i)−x(i)w |                         |                             |         |     |             |       |
|                                            |       |                             |       | i=1                         |     |                              |             | i=1          |                         |                             |         |     |             |       |
|                                            |       |                             | 2 n   |                             |     |                              | 2 n         |              |                         |                             |         |     |             |       |
|                                            |       |                             |       |                             |     | (cid:0) z2+z2+...+z2(cid:1)1 |             |              | =⇒(cid:107)z(cid:107)2= | (cid:0) z2+z2+...+z2(cid:1) |         |     |             |       |
| ĐịnhnghĩaEuclideannorm:(cid:107)z(cid:107) |       |                             |       |                             | =   |                              |             |              | 2                       |                             |         |     |             |       |
|                                            |       |                             |       |                             | 2   | 1                            | 2           | n            |                         | 2 1                         | 2       | n   |             |       |
| =⇒L=                                       |       | 1∗1(cid:107)y−yˆ(cid:107)2= |       | 1∗1(cid:107)y−Xw(cid:107)2= |     |                              | 1∗1∗(y−yˆ)T |              | ∗(y−yˆ)                 |                             |         |     |             |       |
|                                            |       | 2 n                         |       | 2 2                         | n   | 2                            | 2           | n            |                         |                             |         |     |             |       |
Giảithíchchitiết:
| +>  | (Xw)T | =wTXT |     |     |     |     |     |     |     |     |     |     |     |     |
| --- | ----- | ----- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
|     |       |       |     |     |    |    |     |     |     |     |     |     |     |     |
w
0
|     |          | (cid:104) |       |     | (cid:105) | w     |       |       |        |       |     |     |     |     |
| --- | -------- | --------- | ----- | --- | ---------- | ------ | ----- | ----- | ------ | ----- | --- | --- | --- | --- |
|     | +>x(i)w= |           | x (i) | ... | x (i)      | 1      | =w +w | x (i) | +...+w | x (i) |     |     |     |     |
|     |          |           | 1     |     | m         |       | 0     | 1 1   |        | m m   |     |     |     |     |
|     |          |           | 1     |     |           | .. .  |       |       |        |       |     |     |     |     |
w
m
|     |          |     | (cid:104) |          |      |     |          | (cid:105) (cid:104) |       | (cid:105)       |     |     |     |     |
| --- | -------- | --- | --------- | -------- | ---- | --- | -------- | ------------------- | ----- | --------------- | --- | --- | --- | --- |
|     | d(x(i)w) |     | d(x(i)w)  | d(x(i)w) |      |     | d(x(i)w) |                     |       |                 |     |     |     |     |
| =⇒  |          | =   |           |          |      | ... |          | = 1                 | x (i) | ... x (i) =x(i) |     |     |     |     |
|     | dw       |     |           |          |      |     |          |                     | 1     | m               |     |     |     |     |
|     |          |     | dw        | 0        | dw 1 |     | dwm      |                     |       |                 |     |     |     |     |
d(Xw)
| =⇒  |     | =X  |     |     |     |     |     |     |     |     |     |     |     |     |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
dw

| 3.7 | Python | code |     |     |     |     |     |     | 61  |
| --- | ------ | ---- | --- | --- | --- | --- | --- | --- | --- |
|     |        |    |     |     |     |     |     |     |     |
w
0
|          |     |  w     | (cid:104) |         | (cid:105) |                 |     |     |     |
| -------- | --- | -------- | --------- | ------- | --------- | --------------- | --- | --- | --- |
| +>wx(i)= |     | 1        | (i)       | (i)     | =w        | +w x (i) +...+w | x   | (i) |     |
|          |     |        | 1 x       | ... x m |           | 0 1 1           | m   | m   |     |
|          |     |  .. .  | 1         |         |           |                 |     |     |     |
w
m
|     |     |         |    |     |     |     |     |     |     |
| --- | --- | -------- | --- | --- | --- | --- | --- | --- | --- |
|     |     | d(x(i)w) |    |    |     |     |     |     |     |
1
dw
|     |          |           | 0       |           |     |     |     |     |     |
| --- | -------- | ---------- | -------- | --------- | --- | --- | --- | --- | --- |
|     |          |  d( x     | (i)w)  | (i)      |     |     |     |     |     |
|     | d(wx(i)) |            |          | x         |     |     |     |     |     |
| =⇒  |          | =  d w    | =      | 1 =x(i)T |     |     |     |     |     |
|     | dw       |           | 1      | ...      |     |     |     |     |     |
|     |          |  ...      |        |          |     |     |     |     |     |
|     |          |  d(x(i)w) |         | x (i)     |     |     |     |     |     |
m
dwm
d(wX)
| =⇒  |     | =XT |     |     |     |     |     |     |     |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
dw
|     | d(wTXw) |       | d((Xw)Tw) |           |     | =wT(cid:0) | X+XT(cid:1) |               |     |
| --- | ------- | ----- | --------- | --------- | --- | ---------- | ----------- | ------------- | --- |
| +>  |         | =wTX+ |           | =wTX+wTXT |     |            |             |               |     |
|     |         | dw    | dw        |           |     |            |             | (NếuXđốixứng) |     |
=2wTX
*ĐểýXTX
đốixứng
d(wTXw)
|     | dX                      | d(Xw)                        | d(wX) | =XT,    |     | =wT(cid:0) X+XT(cid:1) |     |     |     |
| --- | ----------------------- | ---------------------------- | ----- | ------- | --- | ---------------------- | --- | --- | --- |
| =⇒  |                         | =0, =X,                      |       |         |     |                        |     |     |     |
|     | dw                      | dw                           | dw    |         | dw  |                        |     |     |     |
|     | A=(y−yˆ)T               | ∗(y−yˆ)=(y−Xw)T              |       | ∗(y−Xw) |     |                        |     |     |     |
| =   | (cid:0) yT −wTXT(cid:1) | (y−Xw)=yTy−yTXw−wTXTy+wTXTXw |       |         |     |                        |     |     |     |
(cid:0)(cid:0) (cid:1) (cid:1)T(cid:48)+2wTXTX
| =⇒A(cid:48) |     | =0−yTX− | yTX | w   |     |     |     |     |     |
| ----------- | --- | ------- | --- | --- | --- | --- | --- | --- | --- |
w
|     |     |        | (cid:0)(cid:0) (cid:1) | (cid:1)(cid:48) w |     |     |     |     |     |
| --- | --- | ------ | ---------------------- | ----------------- | --- | --- | --- | --- | --- |
|     |     | =−yTX− | yTX w                  | +2wTXTX           |     |     |     |     |     |
w
=−yTX−yTX+2wTXTX
=−yTX−yTX+2wTXTX
=0
| ⇔      | 2wTXTX      | =            | 2yTX                  |      |     |             |               |     |     |
| ------ | ----------- | ------------ | --------------------- | ---- | --- | ----------- | ------------- | --- | --- |
|        | wTXTX       |              | yTX                   |      |     |             |               |     |     |
| ⇔      |             | =            |                       |      |     |             |               |     |     |
| ⇔      | (cid:0) XTX | (cid:1) ∗w = | XTy                   |      |     |             |               |     |     |
|        |             |              | (cid:0) XTX (cid:1)−1 | ∗XTy |     |             |               |     |     |
| ⇔      |             | w =          |                       |      |     |             |               |     |     |
| NếuXTX |             |              |                       |      |     | (cid:0) XTX | (cid:1)−1 XTy |     |     |
khảnghịch,thìLcónghiệmduynhất:w=
Nếu không khả nghịch, ta có thể sử dụng khái niệm giả nghịch đảo, bạn đọc có thể tự tìm
hiểuthêmởđây.
| 3.7 Python  |                   | code                                             |            |                           |     |     |     |     |     |
| ----------- | ----------------- | ------------------------------------------------ | ---------- | ------------------------- | --- | --- | --- | --- | --- |
| #           | -*- coding:       | utf-8                                            | -*-        |                           |     |     |     |     |     |
| import      |                   | numpy as                                         | np         |                           |     |     |     |     |     |
| import      |                   | pandas as                                        | pd         |                           |     |     |     |     |     |
| import      |                   | matplotlib.pyplot                                |            | as plt                    |     |     |     |     |     |
| #đoạn       | code              | sinh                                             | ra dữ liệu |                           |     |     |     |     |     |
| #numOfPoint |                   | = 30                                             |            |                           |     |     |     |     |     |
| #noise      |                   | = np.random.normal(0,1,numOfPoint).reshape(-1,1) |            |                           |     |     |     |     |     |
| #x          | = np.linspace(30, |                                                  | 100,       | numOfPoint).reshape(-1,1) |     |     |     |     |     |
#N = x.shape[0]
| #y  | = 15*x | + 8 + | 20*noise |     |     |     |     |     |     |
| --- | ------ | ----- | -------- | --- | --- | --- | --- | --- | --- |

| 62              |                                       |     |     |     |     | Chương | 3. Linear regression |
| --------------- | ------------------------------------- | --- | --- | --- | --- | ------ | -------------------- |
| #plt.scatter(x, |                                       |     | y)  |     |     |        |                      |
| data =          | pd.read_csv('data_linear.csv').values |     |     |     |     |        |                      |
N = data.shape[0]
| x = data[:,     |     | 0].reshape(-1, |         | 1)  |     |     |     |
| --------------- | --- | -------------- | ------- | --- | --- | --- | --- |
| y = data[:,     |     | 1].reshape(-1, |         | 1)  |     |     |     |
| plt.scatter(x,  |     | y)             |         |     |     |     |     |
| plt.xlabel('mét |     |                | vuông') |     |     |     |     |
plt.ylabel('giá')
| x = np.hstack((np.ones((N, |     |     |     | 1)), | x)) |     |     |
| -------------------------- | --- | --- | --- | ---- | --- | --- | --- |
w = np.array([0.,1.]).reshape(-1,1)
| numOfIteration |                              | =                       | 100              |           |     |     |     |
| -------------- | ---------------------------- | ----------------------- | ---------------- | --------- | --- | --- | --- |
| cost =         | np.zeros((numOfIteration,1)) |                         |                  |           |     |     |     |
| learning_rate  |                              | =                       | 0.000001         |           |     |     |     |
| for i          | in range(1,                  |                         | numOfIteration): |           |     |     |     |
| r              | = np.dot(x,                  |                         | w)               | - y       |     |     |     |
| cost[i]        |                              | = 0.5*np.sum(r*r)       |                  |           |     |     |     |
| w[0]           | -=                           | learning_rate*np.sum(r) |                  |           |     |     |     |
| #              | correct                      | the                     | shape            | dimension |     |     |     |
w[1] -= learning_rate*np.sum(np.multiply(r, x[:,1].reshape(-1,1)))
print(cost[i])
| predict | = np.dot(x, |     | w)  |     |     |     |     |
| ------- | ----------- | --- | --- | --- | --- | --- | --- |
plt.plot((x[0][1], x[N-1][1]),(predict[0], predict[N-1]), 'r')
plt.show()
x1 = 50
| y1 = w[0]             | +     | w[1]          | * x1  |      |             |     |     |
| --------------------- | ----- | ------------- | ----- | ---- | ----------- | --- | --- |
| print('Giá            |       |               |       |      | ',          |     |     |
|                       |       | nhà cho       | 50m^2 | là : | y1)         |     |     |
| # Lưu                 | w với | numpy.save(), |       | định | dạng '.npy' |     |     |
| np.save('weight.npy', |       |               |       | w)   |             |     |     |
'.npy'
| # Đọc | file |     | chứa | tham số | weight |     |     |
| ----- | ---- | --- | ---- | ------- | ------ | --- | --- |
w = np.load('weight.npy')
| # LinearRegression        |     |     | với | thư viện | sklearn          |     |     |
| ------------------------- | --- | --- | --- | -------- | ---------------- | --- | --- |
| from sklearn.linear_model |     |     |     | import   | LinearRegression |     |     |
pd.read_csv('data_linear.csv').values
data =
| x = data[:,     |     | 0].reshape(-1, |         | 1)  |     |     |     |
| --------------- | --- | -------------- | ------- | --- | --- | --- | --- |
| y = data[:,     |     | 1].reshape(-1, |         | 1)  |     |     |     |
| plt.scatter(x,  |     | y)             |         |     |     |     |     |
| plt.xlabel('mét |     |                | vuông') |     |     |     |     |
plt.ylabel('giá')
| # Tạo | mô hình | hồi | quy | tuyến tính |     |     |     |
| ----- | ------- | --- | --- | ---------- | --- | --- | --- |

3.8 Bài tập 63
lrg = LinearRegression()
| # Train    | mô hình          | với data | giá | đất |     |
| ---------- | ---------------- | -------- | --- | --- | --- |
| lrg.fit(x, | y)               |          |     |     |     |
| # Đoán     | giá nhà          | đất      |     |     |     |
| y_pred     | = lrg.predict(x) |          |     |     |     |
'r')
| plt.plot((x[0], |     | x[-1]),(y_pred[0], |     |     | y_pred[-1]), |
| --------------- | --- | ------------------ | --- | --- | ------------ |
plt.show()
'.npz'
| # Lưu nhiều | tham | số với | numpy.savez(), |     | định dạng |
| ----------- | ---- | ------ | -------------- | --- | --------- |
np.savez('w2.npz',
|           |     | a=lrg.intercept_, |       |      | b=lrg.coef_) |
| --------- | --- | ----------------- | ----- | ---- | ------------ |
| # Lấy lại | các | tham số           | trong | file | .npz         |
k = np.load('w2.npz')
k['a']
| lrg.intercept_ |     | =   |     |     |     |
| -------------- | --- | --- | --- | --- | --- |
k['b']
| lrg.coef_ | =   |     |     |     |     |
| --------- | --- | --- | --- | --- | --- |
3.8 Bài tập
1. Thựchiệncácphépnhânmatrậnsau:
(a)
|     |     |     |     |     |   |
| --- | --- | --- | --- | --- | --- |
a
(cid:0) (cid:1)
|     |     |     |     |     | b∗ d e f |
| --- | --- | --- | --- | --- | ---------- |
c
(b)
 
d
|     |     |     |     |     | (cid:0) (cid:1) |
| --- | --- | --- | --- | --- | --------------- |
|     |     |     |     |     | a b c ∗e      |
f
(c)
|     |     |     |     |     |  a b  |
| --- | --- | --- | --- | --- | ------- |
(cid:18) (cid:19)
g h i
|     |     |     |     |     | c d∗ |
| --- | --- | --- | --- | --- | ------ |
k m n
|     |     |     |     |     | e f |
| --- | --- | --- | --- | --- | --- |
(d)
|     |     |     |     |     |   |
| --- | --- | --- | --- | --- | --- |
1 x 1
1 x (cid:18) w (cid:19)
|     |     |     |     |     |  2 1      |
| --- | --- | --- | --- | --- | ----------- |
|     |     |     |     |     |  ∗        |
|     |     |     |     |     | ... ... w |
2
1 x
n
2. Tínhđạohàmcáchàmsốsau:
f(x)=(2x+1)2
(a)
1
| (b) | f(x)= |     |     |     |     |
| --- | ----- | --- | --- | --- | --- |
1+e−x
ex−e−x
| (c) | f(x)= |     |     |     |     |
| --- | ----- | --- | --- | --- | --- |
ex+e−x
| (d)    | f(x)=xx                                |     |     |     |     |
| ------ | -------------------------------------- | --- | --- | --- | --- |
| 3. (a) | Tựgiảithíchlạithuậttoángradientdescent |     |     |     |     |
(b) Codepythondùngthuậttoángradientdescentđểtìmgiátrịnhỏnhấtcủahàm f(x)=
x2+2x+5
4. Tựtínhđạohàmcủaweightvớilossfunctiontrongbàitoánlinearregressionvàbiểudiễnlại
dướidạngmatrận.

64 Chương 3. Linear regression
5. Dựavàocodeđượccungcấpchỉnh1sốthamsốnhưlearning_rate(tăng,giảm),sốiteration
xemlossfunctionsẽthayđổithếnào.
6. Giảsửgiánhàphụthuộcvàodiệntíchvàsốphòngngủ.Thiếtkế1linearregerssionmodel
vàđịnhnghĩalossfunctionchobàitoántrên.
7. Giảsửbàitoánvẫnnhưtrênnhưngkhibạnvẽđồthịdữliệusẽnhưthếnày
Modelchobàitoánbạnchọnnhưthếnào?Codepythonchobàitoánđấytươngtựnhưbài
toánlinearregression.Dữliệuởfiledata_square.csvtrêngithub.

4. Logistic regression
Bàitrướchọcvềlinearregressionvớiđầuralàgiátrịthực,thìởbàinàysẽgiớithiệuthuậttoán
logisticregressionvớiđầuralàgiátrịnhịphân(0hoặc1),vídụ:emailgửiđếnhòmthưcủabạncó
phảispamhaykhông;ulàulànhtínhhayáctính,...
4.1 Bài toán
Ngânhàngbạnđanglàmcóchươngtrìnhchovayưuđãichocácđốitượngmuachungcư.Tuynhiên
gầnđâycómộtvàichungcưrấthấpdẫn(giátốt,vịtríđẹp,...)nênlượnghồsơngườinộpchochương
trìnhưuđãităngđángkể.Bìnhthườngbạncóthểduyệt10-20hồsơmộtngàyđểquyếtđịnhhồsơcó
đượcchovayhaykhông,tuynhiêngầnđâybạnnhậnđược1000-2000hồsơmỗingày.Bạnkhôngthể
xửlýhếthồsơvàbạncầncómộtgiảiphápđểcóthểdựđoánhồsơmớilàcónênchovayhaykhông.
Sau khi phân tích thì bạn nhận thấy là hai yếu tố chính quyết định đến việc được vay tiền đó
làmứclươngvàthờigiancôngtác.Đâylàdữliệubạncótừtrướcđếnnay:
| Lương Thờigianlàmviệc |      | Chovay |
| --------------------- | ---- | ------ |
| 10                    | 1    | 1      |
| 9                     | 0.5  | 1      |
| 5                     | 2    | 1      |
| ...                   | ...  | ...    |
| 8                     | 0.1  | 0      |
| 6                     | 0.3  | 0      |
| 7                     | 0.15 | 0      |
| ...                   | ...  | ...    |
Khicódữliệubạnvisualizedữliệulênnhưhình4.1
Vềmặtlogic,giờtacầntìmđườngthẳngphânchiagiữacácđiểmchovayvàtừchối.Rồiquyết
địnhhồsơmớicónêncóvayhaykhôngtừđườngđấynhưhình4.2

66 Chương 4. Logistic regression
Hình4.1:Đồthịgiữamứclương,sốnămkinhnghiệmvàkếtquảchovay
Vídụđườngxanhlàđườngphânchia.Dựđoánchohồsơcủangườicómứclương6triệuvà1năm
kinhnghiệmlàkhôngchovay.
Tuy nhiên, do ngân hàng đang trong thời kỳ khó khăn nên việc cho vay bị thắt lại, chỉ những
hồsơnàochắcchắntrên80%mớiđượcvay.
Vậy nên bây giờ bạn không những tìm là hồ sơ ấy cho vay hay không cho vay mà cần tìm
xácsuấtnênchohồsơấyvaylàbaonhiêu.
Haytrongnhiềutrườnghợpkháctrongbàitoánphânloạingườitaquantâmhơnđếnxácsuấthay
vìchỉ1hay0.Vídụ:bácsĩsẽthôngbáocamổnày80%thànhcôngchongườinhàbệnhnhân.
4.2 Xác suất
Bạnđượchọcxácsuấttừcấphai,cấpbarồiđếntoáncaocấp,nhưngcóbaogiờbạnhỏitạisaolại
cóxácsuấtkhông?Vìtrongcuộcsốngnàycónhữngsựviệckhôngchắcchắn,vídụngàymaitrời
cómưakhông.Vậynênxácsuấtrađờiđểđolườngsựkhôngchắcchắnấy.
Vậyxácsuấtlàgì?"Cácnhàtoánhọccoixácsuấtlàcácsốtrongkhoảng[0,1],đượcgántươngứng
vớimộtbiếncốmàkhảnăngxảyrahoặckhôngxảyralàngẫunhiên"[28].Vídụbạntungđồngxu
có2mặt,thìxácsuấtbạntungđượcmặtngửalà50%(=50/100=0.5).
Nhậnxét:

4.3 Hàm sigmoid 67
Hình4.2:Đườngphânchiavàdựđoánđiểmdữliệumới
• Xácsuấtcủa1sựkiệntrongkhoảng[0,1]
• Sựkiệnbạncàngchắcchắcxẩyrathìxácsuấtcàngcao.Vídụbạnlươngcaovàcònđilàm
lâulămthìxácsuấtbạnđượcvaymuachungcưlàcao.
• TổngxácsuấtcủasựkiệnAvàsựkiệnphủđịnhcủaAlà100%(hay1).VídụsựkiệnA:
tungđồngxumặtngửa,xácsuất50%;phủđịnhcủasựkiệnA:tungđồngxumặtsấp,xác
suất50%=>tổng100%.
Bạnsẽthấyxácsuấtquantrọnghơnlàchỉ0hay1,vídụtrướcmỗicamổkhó,bácsĩkhôngthểchắc
chắnlàsẽthấtbạihaythànhcôngmàchỉcóthểnóixácsuấtthànhcônglàbaonhiêu(vídụ80%).
4.3 Hàm sigmoid
Giờtacầntìmxácsuấtcủahồsơmớinênchovay.Haygiátrịcủahàmcầntrongkhoảng[0,1].Rõ
rànglàgiátrịcủaphươngtrìnhđườngthẳngnhưbàitrướccóthểrangoàikhoảng[0,1]nêncần
mộthàmmớiluôncógiátrịtrongkhoảng[0,1].Đólàhàmsigmoid.

68 Chương 4. Logistic regression
Hình4.3:Đồthịhàmsigmoid
Nhậnxét:
• Hàmsốliêntục,nhậngiátrịthựctrongkhoảng(0,1).
• Hàmcóđạohàmtạimọiđiểm(đểápdụnggradientdescent).
4.4 Thiết lập bài toán
Mọingườicóđểýcácbướctrongbàilinearregressionkhôngnhỉ,cácbướcbaogồm:
1. Visualizedữliệu
2. Thiếtlậpmodel
3. Thiếtlậplossfunction
4. Tìmthamsốbằngviệctốiưulossfunction
5. Dựđoándữliệumớibằngmodelvừatìmđược
ĐâylàmôhìnhchungchobàitoántrongDeepLearning.
4.4.1 Model
(i) (i)
Vớidòngthứitrongbảngdữliệu,gọix làlươngvàx làthờigianlàmviệccủahồsơthứi.
1 2
p(x(i)=1)=yˆ làxácsuấtmàmodeldựđoánhồsơthứiđượcchovay.
i
p(x(i)=0)=1−yˆ làxácsuấtmàmodeldựđoánhồsơthứikhôngđượcchovay.
i
=>p(x(i)=1)+p(x(i)=0)=1
1
Hàmsigmoid:σ(x)= .
1+e−x

| 4.4 Thiết lập | bài toán |     |     |     | 69  |
| ------------- | -------- | --- | --- | --- | --- |
Nhưbàitrướccôngthứccủalinearregressionlà:yˆ i =w 0 +w 1 ∗x i thìgiờcôngthứccủalogistic
regressionlà:
1
|         | (i)      | (i)        |            |     |     |
| ------- | -------- | ---------- | ---------- | --- | --- |
| yˆ =σ(w | +w ∗x +w | ∗x )=      |            |     |     |
| i       | 0 1 1    | 2 2        | (i)+w (i)) |     |     |
|         |          | 1+e−(w 0+w | 1∗x 2∗x    |     |     |
1 2
Ởphầncuốimọingườisẽthấyđượcquanhệgiữaxácsuấtvàđườngthẳng.
4.4.2 Loss function
Giờcũngcầnmộthàmđểđánhgiáđộtốtcủamodel.Nhưbàitrướclàyˆcànggầnycàngtốt,giờ
cũngvậy:
• Nếuhồsơthứilàchovay,tứcy =1thìtacũngmongmuốnyˆ cànggần1càngtốthaymodel
|     |     | i   | i   |     |     |
| --- | --- | --- | --- | --- | --- |
dựđoánxácsuấtngườithứiđượcvayvốncàngcaocàngtốt.
• Nếuhồsơthứikhôngđượcvay,tứcy =0thìtacũngmongmuốnyˆ cànggần0càngtốthay
i i
modeldựđoánxácsuấtngườithứiđượcvayvốncàngthấpcàngtốt.
Vớimỗiđiểm(x(i),y),gọihàmlossfunctionL=−(y ∗log(yˆ)+(1−y)∗log(1−yˆ)),lossfunc-
|     | i   |     | i i | i   | i   |
| --- | --- | --- | --- | --- | --- |
tionnàycótêngọilàbinary_crossentropy
Mặcđịnhtrongmachinelearningnóichunghaydeeplearningthìviếtloghiểulàln
| ThửđánhgiáhàmLnhé.Nếuy |                                             | =1=>L=−log(yˆ) |     |     |     |
| ---------------------- | ------------------------------------------- | -------------- | --- | --- | --- |
|                        |                                             | i              | i   |     |     |
|                        | Hình4.4:Đồthịhàmlossfunctiontrongtrườnghợpy |                |     | =1  |     |
i
Nhậnxét:

| 70  |     |     | Chương | 4. Logistic regression |
| --- | --- | --- | ------ | ---------------------- |
• HàmLgiảmdầntừ0đến1.
• Khimodeldựđoányˆ gần1,tứcgiátrịdựđoángầnvớigiátrịthậty thìLnhỏ,xấpxỉ0
|     | i   |     |     | i   |
| --- | --- | --- | --- | --- |
• Khimodeldựđoányˆ gần0,tứcgiátrịdựđoánngượclạigiátrịthậty thìLrấtlớn
|               | i                                           |     |     | i    |
| ------------- | ------------------------------------------- | --- | --- | ---- |
| Ngượclại,nếuy | i =0=>L=−log(1−yˆ)                          | i   |     |      |
|               | Hình4.5:Đồthịhàmlossfunctiontrongtrườnghợpy |     |     | i =0 |
Nhậnxét:
• HàmLtăngdầntừ0đến1
• Khimodeldựđoányˆ i gần0,tứcgiátrịdựđoángầnvớigiátrịthậty i thìLnhỏ,xấpxỉ0
• Khimodeldựđoányˆ gần1,tứcgiátrịdựđoánngượclạigiátrịthậty thìLrấtlớn
|     | i   |     |     | i   |
| --- | --- | --- | --- | --- |
=>HàmLnhỏkhigiátrịmodeldựđoángầnvớigiátrịthậtvàrấtlớnkhimodeldựđoánsai,hay
nóicáchkhácLcàngnhỏthìmodeldựđoáncànggầnvớigiátrịthật.=>Bàitoántìmmodeltrở
thànhtìmgiátrịnhỏnhấtcủaL
1 N
HàmlossfunctiontrêntoànbộdữliệuJ=− ∗∑(y ∗log(yˆ)+(1−y)∗log(1−yˆ))
|     |     | N i | i   | i i |
| --- | --- | --- | --- | --- |
i=1
4.5 Chain rule
|                     |                   |            | dz dz | dy  |
| ------------------- | ----------------- | ---------- | ----- | --- |
| Chainrulelàgì?Nếuz= | f(y)vày=g(x)hayz= | f(g(x))thì | =     | ∗   |
|                     |                   |            | dx dy | dx  |
Vídụcầntínhđạohàmz(x)=(2x+1)2,cóthểthấyz= f(g(x))trongđó f(x)=x2,g(x)=2x+1.
Dođóápdụngchainruletacó:

| 4.5          | Chain rule |          |          |                            |     |     |     | 71  |
| ------------ | ---------- | -------- | -------- | -------------------------- | --- | --- | --- | --- |
|              | dz dz dy   | d(2x+1)2 | d(2x+1)  |                            |     |     |     |     |
|              | = ∗        | =        | ∗        | =2∗(2x+1)∗2=4∗(2x+1)       |     |     |     |     |
|              | dx dy dx   | d(2x+1)  |          | dx                         |     |     |     |     |
|              |            | dt2      | d(2x+1)2 |                            |     |     |     |     |
| Mọingườibiết |            | =2t =>   |          | =2(2x+1)bằngcáchđặtt=2x+1. |     |     |     |     |
|              |            | dt       | d(2x+1)  |                            |     |     |     |     |
Cómộtcáchdễnhìnhơnđểtínhchainrulelàdùngbiểuđồ
Hình4.6:Graphchochainrule
Sốvàbiến(2,x,1)viếtởbêntráivàkhôngcóhìnhtrònbaoquanh,cáchìnhtrònlàcácphéptính
(*,+,2ˆ)
Giá trị của biểu thức sau khi thực hiện phép tính được viết màu đen ở phía trên đường sau
phép tính. ví dụ, phép cộng của 2x và 1 có giá trị 2x+1, phép bình phương 2x+1 có giá trị là
(2x+1)2ˆ.
Giátrịcủađạohàmquathựchiệnphéptínhđượcviếtởbêndướivớimựcđỏ,vídụquaphépbình
|         | d(2x+1)2 |                         |     |     | d(2x+1) |                 | d(2x) |     |
| ------- | -------- | ----------------------- | --- | --- | ------- | --------------- | ----- | --- |
| phương, |          | =2(2x+1),hayquaphépcộng |     |     |         | =1vàquaphépnhân |       | =2. |
|         | d(2x+1)  |                         |     |     | d(2x)   |                 | d(x)  |     |
Ởbướccuốicùngđạohàmđượcviếtlà1(cóhaykhôngcũngđượcvìnhânvới1vẫnthếnhưngđể
d(2x+1)2
bạnbiếtđấylàđiểmkếtthúc).Giờcầntính thìbạnnhântấtcảcácgiátrịmàuđỏtrên
dx
đườngđitừxđến(2x+1)2

| 72  |     |     |     |     | Chương | 4. Logistic | regression |
| --- | --- | --- | --- | --- | ------ | ----------- | ---------- |
d(2x+1)2
| Dođó | =2∗(2x+1)∗2∗1=4∗(2x+1) |     |     |     |     |     |     |
| ---- | ---------------------- | --- | --- | --- | --- | --- | --- |
dx
|                                        |     |     |     | d(2x+1)2 | d(2x+1)2 | d(2x+1) | d(2x) |
| -------------------------------------- | --- | --- | --- | -------- | -------- | ------- | ----- |
| Thựcranếubạnđểýbiểuđồchínhlàchainrule: |     |     |     |          | =        | ∗       | ∗ =   |
|                                        |     |     |     | dx       | d(2x+1)  | d(2x)   | dx    |
2∗(2x+1)∗2=4∗(2x+1)
Chỉlàbiểuđồdễnhìnhơn.
1
Thửápdụngtínhđạohàmcủahàmsigmoidσ(x)=
.
1+e−x
|                            |     |     | d(1) −1 | d(ex) |     |     |     |
| -------------------------- | --- | --- | ------- | ----- | --- | --- | --- |
| Nhắclạikiếnthứcđạohàmcơbản |     |     | x =     | , =ex |     |     |     |
|                            |     |     | dx x2   | dx    |     |     |     |
Dođó:
| d(σ(x)) | d( 1 ) | −1       |              |          | e−x |     |     |
| ------- | ------ | -------- | ------------ | -------- | --- | --- | --- |
|         | 1+e−x  |          | ∗1∗e−x∗(−1)= |          |     |     |     |
|         | = =    |          |              |          |     |     |     |
| dx      | dx     | (1+e−x)2 |              | (1+e−x)2 |     |     |     |

|     | 4.5 | Chain | rule  |     |       |       |                 |     |     |     |     | 73  |
| --- | --- | ----- | ----- | --- | ----- | ----- | --------------- | --- | --- | --- | --- | --- |
|     |     | 1     | e−x   |     | 1     |       | 1               |     |     |     |     |     |
|     | =   |       | ∗     | =   | ∗(1−  |       | )=σ(x)∗(1−σ(x)) |     |     |     |     |     |
|     |     | 1+e−x | 1+e−x |     | 1+e−x | 1+e−x |                 |     |     |     |     |     |
Thực ra mọi người không cần vẽ đồ thị quá chi tiết như trên chỉ dùng để tách phép tính khi
mànóphứctạp
| 4.5.1 | Áp  | dụng | gradient |     | descent |     |     |     |     |     |     |     |
| ----- | --- | ---- | -------- | --- | ------- | --- | --- | --- | --- | --- | --- | --- |
Đểápdụngthuậttoángradientdescenttìmtốiưulossfunctionmìnhcầntínhđạohàmcủaloss
functionvớiw.
Vớimỗiđiểm(x(i),y),gọihàmlossfunction
i
|     |     |     |     |     |     |     |     |     |     | (i) | (i) |     |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
L = −(y ∗log(yˆ)+(1−y)∗log(1−yˆ)) trong đó yˆ = σ(w +w ∗x +w ∗x ) = σ(z) là
|     |     |     | i   | i   | i   | i   |     | i   | 0   | 1 1 | 2 2 |     |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
|     |     |     |     |     |     |     |     |     |     | (i) | (i) |     |
giátrịmàmodeldựđoán,còny làgiátrịthậtcủadữliệu,z=w +w ∗x +w ∗x .
|     |                     |     |     |     | i         |        |     |     | 0   | 1 1 | 2 2 |     |
| --- | ------------------- | --- | --- | --- | --------- | ------ | --- | --- | --- | --- | --- | --- |
|     |                     |     |     |     | d(log(x)) | 1      |     |     |     |     |     |     |
|     | Nhắclạiđạohàmcơbản, |     |     |     |           | =      |     |     |     |     |     |     |
|     |                     |     |     |     | dx        | x      |     |     |     |     |     |     |
|     |                     |     |     |     | dL        | dL dyˆ | dz  |     |     |     |     |     |
i
|     | Ápdụngchainruletacó: |     |                                 |     | =   | ∗      | ∗   |           |     |            |     |     |
| --- | -------------------- | --- | ------------------------------- | --- | --- | ------ | --- | --------- | --- | ---------- | --- | --- |
|     |                      |     |                                 |     | dw  | dyˆ dz | dw  |           |     |            |     |     |
|     |                      |     |                                 |     | 0   | i      |     | 0         |     |            |     |     |
|     | dL                   |     | d(y i ∗log(yˆ)+(1−y)∗log(1−yˆ)) | i   | i   |        | i   | y i 1−y   | i   | yˆ i −y    | i   |     |
|     |                      | =−  |                                 |     |     |        | =−( | −         | )=  |            | (∗) |     |
|     | dyˆ                  |     |                                 |     | dyˆ |        |     | yˆ (1−yˆ) |     | yˆ ∗(1−yˆ) |     |     |
|     |                      | i   |                                 |     | i   |        |     | i         |     | i          | i   |     |

| 74             |      |      |       |      |        |               | Chương        |     | 4. Logistic regression |
| -------------- | ---- | ---- | ----- | ---- | ------ | ------------- | ------------- | --- | ---------------------- |
|                |      |      |       |      | (i)    |               | (i)           |     |                        |
|                |      | dyˆ  | d(σ(w | +w   | ∗x     | +w ∗x         | ))            |     |                        |
|                |      | i    |       | 0    | 1 1    | 2             | 2             |     |                        |
| Từđồthịtathấy: |      |      | =     |      |        |               | =yˆ i ∗(1−yˆ) | i   |                        |
|                |      | dw   |       |      | dw     |               |               |     |                        |
|                |      | 0    |       |      | 0      |               |               |     |                        |
|                |      |      | (i)   | (i)  |        |               |               |     |                        |
| dyˆ i d(σ(w    | 0 +w | 1 ∗x | +w    | 2 ∗x | )) (i) |               |               |     |                        |
| =              |      |      | 1     | 2    | =x     | ∗yˆ ∗(1−yˆ)   |               |     |                        |
|                |      |      |       |      | 1      | i             | i             |     |                        |
| dw 1           |      | dw   | 1     |      |        |               |               |     |                        |
|                |      |      | (i)   | (i)  |        |               |               |     |                        |
| dyˆ d(σ(w      | +w   | ∗x   | +w    | ∗x   | ))     |               |               |     |                        |
| i              | 0    | 1    | 1     | 2 2  | (i)    |               |               |     |                        |
| =              |      |      |       |      | =x     | ∗yˆ i ∗(1−yˆ) | i             |     |                        |
| dw             |      | dw   |       |      | 2      |               |               |     |                        |
| 2              |      |      | 2     |      |        |               |               |     |                        |
Dođó
| dL dL | dyˆ |     | y   | 1−y |     |     |     |     |     |
| ----- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
|       |     | i   | i   |     | i   |     |     |     |     |
= ∗ =−( − )∗yˆ i ∗(1−yˆ)=−(y i i ∗(1−yˆ)−(1−y)∗yˆ))=yˆ i i i i −y i
| dw dyˆ | dw  |     | yˆ  | (1−yˆ) |     |     |     |     |     |
| ------ | --- | --- | --- | ------ | --- | --- | --- | --- | --- |
| 0      | i   | 0   | i   |        | i   |     |     |     |     |
Tươngtự
dL
(i)
| =x   | ∗(yˆ −y) |     |     |     |     |     |     |     |     |
| ---- | -------- | --- | --- | --- | --- | --- | --- | --- | --- |
| dw 1 | i        | i   |     |     |     |     |     |     |     |
1
dL
(i)
| =x   | ∗(yˆ −y) |     |     |     |     |     |     |     |     |
| ---- | -------- | --- | --- | --- | --- | --- | --- | --- | --- |
| dw 2 | i        | i   |     |     |     |     |     |     |     |
2
Đấylàtrênmộtđiểmdữliệu,trêntoànbộdữliệu
| dL 1 | N     |     |     |     |     |     |     |     |     |
| ---- | ----- | --- | --- | --- | --- | --- | --- | --- | --- |
| =    | ∗∑(yˆ | −y) |     |     |     |     |     |     |     |
| dw N |       | i i |     |     |     |     |     |     |     |
0
i=1
N
| dL 1 |     | (i)  |     |     |     |     |     |     |     |
| ---- | --- | ---- | --- | --- | --- | --- | --- | --- | --- |
| =    | ∗∑x | ∗(yˆ | −y) |     |     |     |     |     |     |
|      |     | 1    | i i |     |     |     |     |     |     |
dw 1 N
i=1
N
dL 1
| =   | ∗∑x | (i) ∗(yˆ | −y) |     |     |     |     |     |     |
| --- | --- | -------- | --- | --- | --- | --- | --- | --- | --- |
|     |     | 2        | i i |     |     |     |     |     |     |
dw N
| 2   | i=1 |     |     |     |     |     |     |     |     |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |

|       | 4.5  | Chain | rule     |      |         |     |     |     |     |     |     | 75  |
| ----- | ---- | ----- | -------- | ---- | ------- | --- | --- | --- | --- | --- | --- | --- |
| 4.5.2 | Biểu | diễn  | bài toán | dưới | ma trận |     |     |     |     |     |     |     |
Nếumọingườithấycáccôngthứcbiểudiễndướimatrậnvẫnlạlạthìnênxemlạibài1vàlấygiấy
búttựtínhvàbiểudiễnlại.
Sau khi thực hiện thuật toán gradient descent ta sẽ tìm được w ,w ,w . Với mỗi hồ sơ mới
|     |     |     |     |     |     |     |     |     |     | 0 1 | 2   |     |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
x(t) tasẽtínhđượcphầntrămnênchovayyˆ =σ(w +w ∗x (t) +w ∗x (t) )rồisosánhvớingưỡng
|     |     |     |     |     |     |     | t   | 0 1 |     | 2   |     |     |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
|     |     |     |     |     |     |     |     |     | 1   | 2   |     |     |
chovaycủacôngtyt(bìnhthườnglàt=0.5,thờikìthiếtchặtthìlàt=0.8)nếuyˆ >=t thìcho
t
vay,khôngthìkhôngchovay.
| 4.5.3 | Hàm | sigmoid | được  | chọn | để đạo | hàm | đẹp |     |     |     |     |     |
| ----- | --- | ------- | ----- | ---- | ------ | --- | --- | --- | --- | --- | --- | --- |
|       |     |         | dL dL | dyˆ  | dz     |     |     |     |     |     |     |     |
i
|     | Tacó: |     | =                             | ∗ ∗   |     |     |     |           |     |            |     |     |
| --- | ----- | --- | ----------------------------- | ----- | --- | --- | --- | --------- | --- | ---------- | --- | --- |
|     |       | dw  | dyˆ                           | dz dw |     |     |     |           |     |            |     |     |
|     |       |     | 0 i                           |       | 0   |     |     |           |     |            |     |     |
|     | dL    |     | d(y ∗log(yˆ)+(1−y)∗log(1−yˆ)) |       |     |     |     | y 1−y     |     | yˆ         | −y  |     |
|     |       |     | i                             | i     | i   |     | i   | i         | i   |            | i i |     |
|     |       | =−  |                               |       |     |     | =−( | −         |     | )=         | (∗) |     |
|     | dyˆ   |     |                               | dyˆ   |     |     |     | yˆ (1−yˆ) |     | yˆ ∗(1−yˆ) |     |     |
|     |       | i   |                               |       | i   |     |     | i         |     | i          | i   |     |
Tacóyˆ=θ(z)nêntacầntìm1hàmθ(z)cóđạohàm ∂yˆ triệttiêumẫusốbiểuthức(∗):
∂z
∂yˆ
|     | ⇒   | =yˆ(1−yˆ) |     |     |     |     |     |     |     |     |     |     |
| --- | --- | --------- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
∂z
∂yˆ
|     | ⇔   |     | =∂z |     |     |     |     |     |     |     |     |     |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
yˆ(1−yˆ)
|     |     | (cid:90) | ∂yˆ (cid:90) |     |     |     |     |     |     |     |     |     |
| --- | --- | -------- | ------------ | --- | --- | --- | --- | --- | --- | --- | --- | --- |
|     | ⇔   |          | =            | ∂z  |     |     |     |     |     |     |     |     |
yˆ(1−yˆ)
|     |     | (cid:90) (cid:18) | 1 1 (cid:19) | (cid:90) |     |     |     |     |     |     |     |     |
| --- | --- | ----------------- | ------------ | -------- | --- | --- | --- | --- | --- | --- | --- | --- |
|     | ⇔   |                   | +            | ∂yˆ=     | ∂z  |     |     |     |     |     |     |     |
|     |     |                   | yˆ 1−yˆ      |          |     |     |     |     |     |     |     |     |
⇔logyˆ−log(1−yˆ)=z
yˆ
|     | ⇔log |     | =z  |     |     |     |     |     |     |     |     |     |
| --- | ---- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
1−yˆ
yˆ
|     | ⇔   |     | =ez |     |     |     |     |     |     |     |     |     |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
1−yˆ
|     |      |     | ez         | 1     |     |     |     |     |     |     |     |     |
| --- | ---- | --- | ---------- | ----- | --- | --- | --- | --- | --- | --- | --- | --- |
|     | ⇔yˆ= |     | =          | =σ(z) |     |     |     |     |     |     |     |     |
|     |      |     | 1+ez 1+e−z |       |     |     |     |     |     |     |     |     |
Mọi người có thể thấy hàm sigmoid ngoài việc liên tục có đạo hàm tại mọi điểm, cho giá trị
trongkhoảng(0,1)thìcònlàmđạohàmlossfunctionđẹphơn.

| 76       |         |      |         |             | Chương | 4. Logistic regression |
| -------- | ------- | ---- | ------- | ----------- | ------ | ---------------------- |
| 4.6 Quan | hệ giữa | phần | trăm và | đường thẳng |        |                        |
Xétđườngthẳngy=ax+b,gọif(x,y)=y-(ax+b)thìđườngthẳngchiamặtphẳngthành2miền,1
miềnhàmfcógiátrịdương,1miềnhàmfcógiátrịâmvàgiátrịfcácđiểmtrênđườngthẳngbằng
0.
Hình4.7:Đườngthẳngy=3-x
Vídụ,xétđườngthẳngy=3-x,hàmf(x,y)=y-3+x.
• TạiđiểmA(1,3)=>f(1,3)=3-3+1=1>0
• TạiđiểmB(2,1)nằmtrênđườngthẳng=>f(2,1)=2-3+1=0
• TạiđiểmC(1,1)=>f(1,1)=1-3+1=-1<0
Giảsửbạnlấymốcởchínhgiữalà50%tứclànếuhồsơmớidựđoányˆ i ≥0.5thìchovay,cònnhỏ
hơn0.5thìkhôngchovay.
1
| yˆ ≥0.5<=> |     |     |     | ≥0.5 |     |     |
| ---------- | --- | --- | --- | ---- | --- | --- |
i
|             |         | 1+e−(w    | 0+w 1∗x (i)+w 2∗x (i) | )   |     |     |
| ----------- | ------- | --------- | --------------------- | --- | --- | --- |
|             |         |           | 1 2                   |     |     |     |
| <=>2≥1+e−(w |         | 0+w       | 1∗x (i)+w 2∗x (i))    |     |     |     |
|             |         |           | 1 2                   |     |     |     |
| <=>e−(w     | 0+w 1∗x | (i)+w 2∗x | (i))≤1=e0             |     |     |     |
|             |         | 1         | 2                     |     |     |     |
|             |         | (i)       | (i)                   |     |     |     |
| <=>−(w      | 0 +w    | 1 ∗x      | +w 2 ∗x )≤0           |     |     |     |
|             |         | 1         | 2                     |     |     |     |
(i) (i)
| <=>w      | +w       | ∗x +w | ∗x ≥0     |              |     |     |
| --------- | -------- | ----- | --------- | ------------ | --- | --- |
|           | 0 1      | 1     | 2 2       |              |     |     |
| Tươngtựyˆ | <0.5<=>w |       | +w ∗x (i) | +w ∗x (i) <0 |     |     |
|           | i        |       | 0 1 1     | 2 2          |     |     |
=> đường thẳng w 0 +w 1 ∗x+w 2 ∗y=0 chính là đường phân cách giữa các điểm cho vay và
từchối.
Trongtrườnghợptổngquátbạnlấyxácsuấtlớnhơnt(0<t<1)thìmớichovaytiềnyˆ i >t <=>
1
| w +w | ∗x (i) +w | ∗x (i) | >−ln( −1) |     |     |     |
| ---- | --------- | ------ | --------- | --- | --- | --- |
| 0    | 1 1       | 2 2    |           |     |     |     |
t

| 4.6 Quan | hệ giữa phần | trăm và đường | thẳng | 77  |
| -------- | ------------ | ------------- | ----- | --- |
Hình4.8:Đườngphânchiat=0.5
Hình4.9:Đườngphânchiacủat=0.8

| 78  |     |     |     |     | Chương | 4. Logistic regression |     |     |
| --- | --- | --- | --- | --- | ------ | ---------------------- | --- | --- |
Vídụt=0.8,bạnthấyđườngphânchiagầnvớiđiểmmàuđỏhơnsovớit=0.5thậmchímộtsốhồ
sơcũtrướcđượcchovaynhưngnếugiờnộplạicũngtừchối.Đồngnghĩavớiviệccôngtythắtchắt
việcchovaylại.
4.7 Ứng dụng
• Spamdetection:Dựđoánmailgửiđếnhòmthưcủabạncóphảispamhaykhông.
• Creditcardfraud:Dựđoángiaodịchngânhàngcóphảigianlậnkhông.
• Health:Dựđoán1ulàulànhhayuáctính.
• Banking:Dựđoánkhoảnvaycótrảđượchaykhông.
• Investment:Dựđoánkhoảnđầutưvàostart-upcósinhlợihaykhông.
| 4.8 Python | code              |     |        |     |     |     |     |     |
| ---------- | ----------------- | --- | ------ | --- | --- | --- | --- | --- |
| # Thêm     | thư viện          |     |        |     |     |     |     |     |
| import     | numpy as          | np  |        |     |     |     |     |     |
| import     | pandas as         | pd  |        |     |     |     |     |     |
| import     | matplotlib.pyplot |     | as plt |     |     |     |     |     |
# Hàm sigmoid
def sigmoid(x):
| return      | 1 /                               | (1 + np.exp(-x)) |     |      |     |     |     |     |
| ----------- | --------------------------------- | ---------------- | --- | ---- | --- | --- | --- | --- |
| # Load      | data từ                           | file csv         |     |      |     |     |     |     |
| data =      | pd.read_csv('dataset.csv').values |                  |     |      |     |     |     |     |
| N, d =      | data.shape                        |                  |     |      |     |     |     |     |
| x = data[:, | 0:d-1].reshape(-1,                |                  |     | d-1) |     |     |     |     |
| y = data[:, | 2].reshape(-1,                    |                  | 1)  |      |     |     |     |     |
| # Vẽ data   | bằng                              | scatter          |     |      |     |     |     |     |
plt.scatter(x[:10, 0], x[:10, 1], c='red', edgecolors='none', s=30, label='cho vay')
|                    |     |            |     | c='blue', | edgecolors='none', |       | label='từ | chối') |
| ------------------ | --- | ---------- | --- | --------- | ------------------ | ----- | --------- | ------ |
| plt.scatter(x[10:, |     | 0], x[10:, | 1], |           |                    | s=30, |           |        |
plt.legend(loc=1)
| plt.xlabel('mức            |           | lương (triệu)') |         |     |     |     |     |     |
| -------------------------- | --------- | --------------- | ------- | --- | --- | --- | --- | --- |
| plt.ylabel('kinh           |           | nghiệm          | (năm)') |     |     |     |     |     |
| # Thêm                     | cột 1 vào | dữ liệu         | x       |     |     |     |     |     |
| x = np.hstack((np.ones((N, |           |                 | 1)),    | x)) |     |     |     |     |
w = np.array([0.,0.1,0.1]).reshape(-1,1)
| # Số lần       | lặp bước                     | 2                 |         |     |     |     |     |     |
| -------------- | ---------------------------- | ----------------- | ------- | --- | --- | --- | --- | --- |
| numOfIteration |                              | = 1000            |         |     |     |     |     |     |
| cost =         | np.zeros((numOfIteration,1)) |                   |         |     |     |     |     |     |
| learning_rate  | =                            | 0.01              |         |     |     |     |     |     |
| for i          | in range(1,                  | numOfIteration):  |         |     |     |     |     |     |
|                | # Tính                       | giá trị           | dự đoán |     |     |     |     |     |
| y_predict      | =                            | sigmoid(np.dot(x, |         | w)) |     |     |     |     |

| 4.8 Python | code     |                          |     |                  |             |                    |                       |     |     | 79  |     |
| ---------- | -------- | ------------------------ | --- | ---------------- | ----------- | ------------------ | --------------------- | --- | --- | --- | --- |
| cost[i]    |          | = -np.sum(np.multiply(y, |     |                  |             | np.log(y_predict)) |                       | + \ |     |     |     |
|            |          |                          |     | np.multiply(1-y, |             |                    | np.log(1-y_predict))) |     |     |     |     |
| #          | Gradient | descent                  |     |                  |             |                    |                       |     |     |     |     |
| w          | = w -    | learning_rate            |     | *                | np.dot(x.T, |                    | y_predict-y)          |     |     |     |     |
print(cost[i])
| # Vẽ đường |     | phân | cách. |     |     |     |     |     |     |     |     |
| ---------- | --- | ---- | ----- | --- | --- | --- | --- | --- | --- | --- | --- |
t = 0.5
plt.plot((4, 10),(-(w[0]+4*w[1]+ np.log(1/t-1))/w[2], -(w[0] + 10*w[1]+ \
'g')
np.log(1/t-1))/w[2]),
plt.show()
| # Lưu           | weight | dùng | numpy.save(),  |     | định | dạng | '.npy' |     |     |     |     |
| --------------- | ------ | ---- | -------------- | --- | ---- | ---- | ------ | --- | --- | --- | --- |
| np.save('weight |        |      | logistic.npy', |     |      |      |        |     |     |     |     |
w)
''.npy'
| # Load                    | weight                            | từ                 | file           |        |                    |          |                    |     |       |            |       |
| ------------------------- | --------------------------------- | ------------------ | -------------- | ------ | ------------------ | -------- | ------------------ | --- | ----- | ---------- | ----- |
| w = np.load('weight       |                                   |                    | logistic.npy') |        |                    |          |                    |     |       |            |       |
| # Logistic                |                                   | Regression         |                | dùng   | thư viện           | sklearn  |                    |     |       |            |       |
| from sklearn.linear_model |                                   |                    |                | import | LogisticRegression |          |                    |     |       |            |       |
| # Load                    | data                              | từ file            | csv            |        |                    |          |                    |     |       |            |       |
| data =                    | pd.read_csv('dataset.csv').values |                    |                |        |                    |          |                    |     |       |            |       |
| N, d =                    | data.shape                        |                    |                |        |                    |          |                    |     |       |            |       |
| x = data[:,               |                                   | 0:d-1].reshape(-1, |                |        | d-1)               |          |                    |     |       |            |       |
| y = data[:,               |                                   | 2].reshape(-1,     |                |        | 1)                 |          |                    |     |       |            |       |
| # Vẽ data                 | bằng                              | scatter            |                |        |                    |          |                    |     |       |            |       |
|                           |                                   |                    |                |        |                    | c='red', | edgecolors='none', |     |       | label='cho | vay') |
| plt.scatter(x[:10,        |                                   |                    | 0],            | x[:10, | 1],                |          |                    |     | s=30, |            |       |
plt.scatter(x[10:, 0], x[10:, 1], c='blue', edgecolors='none', s=30, label='từ chối')
plt.legend(loc=1)
| plt.xlabel('mức |     |     |     | (triệu)') |     |     |     |     |     |     |     |
| --------------- | --- | --- | --- | --------- | --- | --- | --- | --- | --- | --- | --- |
lương
| plt.ylabel('kinh |     |     |     | (năm)') |     |     |     |     |     |     |     |
| ---------------- | --- | --- | --- | ------- | --- | --- | --- | --- | --- | --- | --- |
nghiệm
| # Tạo          | mô hình                | Logistic          |      | Regression |          | và train |     |     |     |     |     |
| -------------- | ---------------------- | ----------------- | ---- | ---------- | -------- | -------- | --- | --- | --- | --- | --- |
| logreg         | = LogisticRegression() |                   |      |            |          |          |     |     |     |     |     |
| logreg.fit(x,  |                        | y)                |      |            |          |          |     |     |     |     |     |
| # Lưu          | các biến               | của               | mô   | hình       | vào mảng |          |     |     |     |     |     |
| wg = np.zeros( |                        | (3,               | 1)   | )          |          |          |     |     |     |     |     |
| wg[0,          | 0] =                   | logreg.intercept_ |      |            |          |          |     |     |     |     |     |
| wg[1:,         | 0] =                   | logreg.coef_      |      |            |          |          |     |     |     |     |     |
| # Vẽ đường     |                        | phân              | cách |            |          |          |     |     |     |     |     |
t = 0.5
| plt.plot((4, |     | 10),(-(wg[0]+4*[1]+ |     |     | np.log(1/t-1))/wg[2], |     |     | \   |     |     |     |
| ------------ | --- | ------------------- | --- | --- | --------------------- | --- | --- | --- | --- | --- | --- |
'g')
| -(wg[0] |     | + 10*wg[1]+ |     | np.log(1/t-1))/wg[2]), |     |     |     |     |     |     |     |
| ------- | --- | ----------- | --- | ---------------------- | --- | --- | --- | --- | --- | --- | --- |
plt.show()
'.npz'
| # Lưu | các tham | số  | dùng | numpy.savez(), |     | đỉnh | dạng |     |     |     |     |
| ----- | -------- | --- | ---- | -------------- | --- | ---- | ---- | --- | --- | --- | --- |

| 80             |                |                      |             | Chương          | 4. Logistic regression |
| -------------- | -------------- | -------------------- | ----------- | --------------- | ---------------------- |
| np.savez('w    | logistic.npz', |                      |             |                 |                        |
|                |                | a=logreg.intercept_, |             | b=logreg.coef_) |                        |
| # Load các     | tham số dùng   | numpy.load(),        | file '.npz' |                 |                        |
| k = np.load('w | logistic.npz') |                      |             |                 |                        |
k['a']
| logreg.intercept_ | =        |     |     |     |     |
| ----------------- | -------- | --- | --- | --- | --- |
| logreg.coef_      | = k['b'] |     |     |     |     |
4.9 Bài tập
1. Tạisaohàmsigmoidđượcchọntrongbàitoánlogisticregression?Dùngchainruletínhđạo
hàmhàmsigmoid.
2. Dùngchainruletínhđạohàmlossfunctioncủalogisticregressionvớitừngbiến.
3. Biểudiễndướidạngmatrậnchobàitoánlogisticregression.
4. Chỉnh1sốthamsốnhưlearning_rate(tăng,giảm),sốiterationxemlossfunctionsẽthayđổi
thếnào.
5. DùnglogisticregressiongiảibàitoánXOR
A B AXORB
0 0 0
0 1 1
1 0 1
1 1 0
Hình4.10:BàitoánXOR

III
| Neural | Network |     |
| ------ | ------- | --- |
5
| Neural network | ...................... | 83  |
| -------------- | ---------------------- | --- |
5.1 Neuralnetworklàgì
5.2 Môhìnhneuralnetwork
5.3 Feedforward
5.4 LogisticregressionvớitoántửXOR
5.5 Bàitập
| 6 Backpropagation | .................... | 97  |
| ----------------- | -------------------- | --- |
6.1 BàitoánXORvớineuralnetwork
6.2 Môhìnhtổngquát
6.3 Pythoncode
6.4 Bàitập

5. Neural network
Bài trước học về thuật toán logistic regression với giá trị đầu ra là giá trị nhị phân. Tuy nhiên,
logisticregressionlàmộtmôhìnhneuralnetworkđơngiản,bàinàysẽhọcmôhìnhneuralnetwork
đầyđủ.
Bạn nên hoàn thành 2 bài trước linear regression và logistic regression trước khi vào bài này.
Trongbàinàycókhánhiềukíhiệuvàcôngthức,nênbạnnênchuẩnbịgiấybútđểbắtđầu.
5.1 Neural network là gì
Conchócóthểphânbiệtđượcngườithântronggiađìnhvàngườilạhayđứatrẻcóthểphânbiệtđược
cácconvật.Nhữngviệctưởngchừngnhưrấtđơngiảnnhưnglạicựckìkhóđểthựchiệnbằngmáy
tính.Vậysựkhácbiệtnằmởđâu?Câutrảlờinằmởcấutrúcbộnãovớilượnglớncácnơ-ronthần
kinhliênkếtvớinhau.Liệumáytínhcóthểmôphỏnglạicấutrúcbộnãođểgiảicácbàitoántrên???
Neural là tính từ của neuron (nơ-ron), network chỉ cấu trúc, cách các nơ-ron đó liên kết với
nhau,nênneuralnetwork(NN)làmộthệthốngtínhtoánlấycảmhứngtừsựhoạtđộngcủacác
nơ-rontronghệthầnkinh.
5.1.1 Hoạt động của các nơ-ron
Nơ-ronlàđơnvịcơbảncấutạohệthốngthầnkinhvàlàthànhphầnquantrọngnhấtcủanão.Đầu
chúngtagồmkhoảng10triệunơ-ronvàmỗinơ-ronlạiliênkếtvớitầm10.000nơ-ronkhác.
Ở mỗi nơ-ron có phần thân (soma) chứa nhân, các tín hiệu đầu vào qua sợi nhánh (dendrites)
vàcáctínhiệuđầuraquasợitrục(axon)kếtnốivớicácnơ-ronkhác.Hiểuđơngiảnmỗinơ-ron
nhậndữliệuđầuvàoquasợinhánhvàtruyềndữliệuđầuraquasợitrục,đếncácsợinhánhcủacác
nơ-ronkhác.
Mỗi nơ-ron nhận xung điện từ các nơ-ron khác qua sợi nhánh. Nếu các xung điện này đủ lớn
đểkíchhoạtnơ-ron,thìtínhiệunàyđiquasợitrụcđếncácsợinhánhcủacácnơ-ronkhác.=>Ở

| 84  |     |     |     |     | Chương | 5. Neural network |
| --- | --- | --- | --- | --- | ------ | ----------------- |
Hình5.1:Tếbàothầnkinh[14]
mỗinơ-roncầnquyếtđịnhcókíchhoạtnơ-ronđấyhaykhông.Tươngtựcáchoạtđộngcủahàm
sigmoidbàitrước.
TuynhiênNNchỉlàlấycảmhứngtừnãobộvàcáchnóhoạtđộng,chứkhôngphảibắtchướctoàn
bộcácchứcnăngcủanó.Việcchínhcủachúngtalàdùngmôhìnhđấyđigiảiquyếtcácbàitoán
chúngtacần.
| 5.2 Mô         | hình neural | network |     |     |     |     |
| -------------- | ----------- | ------- | --- | --- | --- | --- |
| 5.2.1 Logistic | regression  |         |     |     |     |     |
Logisticregressionlàmôhìnhneuralnetworkđơngiảnnhấtchỉvớiinputlayervàoutputlayer.
Môhìnhcủalogisticregressiontừbàitrướclà:yˆ=σ(w 0 +w 1 ∗x 1 +w 2 ∗x 2 ).Có2bước:
|     | Tínhtổnglinear:z=1∗w |     | +x ∗w | +x ∗w |     |     |
| --- | -------------------- | --- | ----- | ----- | --- | --- |
|     | •                    |     | 0 1 1 | 2 2   |     |     |
• Ápdụngsigmoidfunction:yˆ=σ(z)

5.2 Mô hình neural network 85
Đểbiểudiễngọnlạitasẽgộphaibướctrênthànhmộttrênbiểuđồnhưhình5.2.
Hình5.2:Môhìnhlogisticregresion
Hệsốw đượcgọilàbias.Đểýtừnhữngbàitrướcđếngiờdữliệukhitínhtoánluônđượcthêm1
0
đểtínhhệsốbiasw .Tạisaolạicầnhệsốbias?Quaylạivớibài1,phươngtrìnhđườngthẳngsẽ
0
thếnàonếubỏw ,phươngtrìnhgiờcódạng:y=w ∗x,sẽluônđiquagốctọađộvànókhông
0 1
tổngquáthóaphươngtrìnhđườngthẳngnêncóthểkhôngtìmđượcphươngtrìnhmongmuốn.=>
Việcthêmbias(hệsốtựdo)làrấtquantrọng.
Hàmsigmoidởđâyđượcgọilàactivationfunction.
5.2.2 Mô hình tổng quát
Layerđầutiênlàinputlayer,cáclayerởgiữađượcgọilàhiddenlayer,layercuốicùngđượcgọilà
outputlayer.Cáchìnhtrònđượcgọilànode.
Mỗimôhìnhluôncó1inputlayer,1outputlayer,cóthểcóhoặckhôngcáchiddenlayer.Tổngsố
layertrongmôhìnhđượcquyướclàsốlayer-1(khôngtínhinputlayer).
Ví dụ như ở hình trên có 1 input layer, 2 hidden layer và 1 output layer. Số lượng layer của
môhìnhlà3layer.
Mỗinodetronghiddenlayervàoutputlayer:
• Liênkếtvớitấtcảcácnodeởlayertrướcđóvớicáchệsốwriêng.
• Mỗinodecó1hệsốbiasbriêng.
• Diễnra2bước:tínhtổnglinearvàápdụngactivationfunction.
5.2.3 Kí hiệu
Sốnodetronghiddenlayerthứilàl(i).
Ma trận W(k) kích thước l(k−1)∗l(k) là ma trận hệ số giữa layer (k-1) và layer k, trong đó w (k)
ij
làhệsốkếtnốitừnodethứicủalayerk-1đếnnodethứjcủalayerk.

| 86  |     |     |     | Chương | 5. Neural network |
| --- | --- | --- | --- | ------ | ----------------- |
Hình5.3:Môhìnhneuralnetwork
Vectorb(k) kíchthướclk∗1làhệsốbiascủacácnodetronglayerk,trongđób (k) làbiascủanode
i
thứitronglayerk.
| Vớinodethứitronglayerlcóbiasb |     | (l) thựchiện2bước: |     |     |     |
| ----------------------------- | --- | ------------------ | --- | --- | --- |
i
• Tínhtổnglinear:z (l) =∑ l(l−1) a (l−1) ∗w (l) +b (l) ,làtổngtấtcảcácnodetronglayertrướcnhân
|     | i j=1 | j ji | i   |     |     |
| --- | ----- | ---- | --- | --- | --- |
vớihệsốwtươngứng,rồicộngvớibiasb.
| • Ápdụngactivationfunction:a |     | (l) =σ(z (l) | )   |     |     |
| ---------------------------- | --- | ------------ | --- | --- | --- |
i i
Vectorz(k) kíchthướcl(k)∗1làgiátrịcácnodetronglayerksaubướctínhtổnglinear.
Vector a(k) kích thước l(k)∗1 là giá trị của các node trong layer k sau khi áp dụng hàm acti-
vationfunction.

5.3 Feedforward 87
Môhìnhneuralnetworktrêngồm3layer.Inputlayercó2node(l(0)=2),hiddenlayer1có3node,
hiddenlayer2có3nodevàoutputlayercó1node.
Do mỗi node trong hidden layer và output layer đều có bias nên trong input layer và hidden
layercầnthêmnode1đểtínhbias(nhưngkhôngtínhvàotổngsốnodelayercó).
Tạinodethứ2ởlayer1,tacó:
| (1)          | (1)   | (1) (1) |     |
| ------------ | ----- | ------- | --- |
| • z =x       | ∗w +x | ∗w +b   |     |
| 2            | 1 12  | 2 22 2  |     |
| • a (1) =σ(z | (1) ) |         |     |
| 2            | 2     |         |     |
Hayởnodethứ3layer2,tacó:
| • z (2) =a | (1) ∗w (2) +a | (1) ∗w (2) +a | (1) ∗w (2) +b (2) |
| ---------- | ------------- | ------------- | ----------------- |
| 3          | 1 13          | 2 23          | 3 33 3            |
| a (2) =σ(z | (2) )         |               |                   |
•
| 3   | 3   |     |     |
| --- | --- | --- | --- |
5.3 Feedforward
Đểnhấtquánvềmặtkýhiệu,gọiinputlayerlàa(0)(=x)kíchthước2*1.

| 88  |     |     |     |     | Chương | 5. Neural network |
| --- | --- | --- | --- | --- | ------ | ----------------- |
Tươngtựtacó:
| z(2)=(W(2))T |     | ∗a(1)+b(2) |     |     |     |     |
| ------------ | --- | ---------- | --- | --- | --- | --- |
a(2)=σ(z(2))
| z(3)=(W(3))T |     | ∗a(2)+b(3) |     |     |     |     |
| ------------ | --- | ---------- | --- | --- | --- | --- |
yˆ=a(3)=σ(z(3))
Hình5.4:Feedforward
| 5.3.1 Biểu | diễn dưới | dạng | ma trận |     |     |     |
| ---------- | --------- | ---- | ------- | --- | --- | --- |
Tuynhiênkhilàmviệcvớidữliệutacầntínhdựđoánchonhiềudữliệumộtlúc,nêngọiX
làma
[i]
trậnn*d,trongđónlàsốdữliệuvàdlàsốtrườngtrongmỗidữliệu,trongđóx làgiátrịtrường
j
dữliệuthứjcủadữliệuthứi.Vídụdatasetbàitrước
|              |     |           | Lương             | Thờigianlàmviệc |     |     |
| ------------ | --- | --------- | ----------------- | --------------- | --- | --- |
|              |     |           | 10                | 1               |     |     |
|              |     |           | 5                 | 2               |     |     |
|              |     |           | 7                 | 0.15            |     |     |
|              |     |           | 6                 | 1.8             |     |     |
| thìn=4,d=2,x |     | [1] =10,x | [1] =1,x [3] =6,x | [2] =2.         |     |     |
|              |     | 1         | 2 1               | 2               |     |     |
Hình5.5:Biểudiễndạngmatrậncủanhiềudữliệutrongdataset
Dox[1] làvectorkíchthướcd*1tuynhiênởXmỗidữliệuđượcviếttheohàngnêncầntranspose
| x[1] | thànhkíchthước1*d,kíhiệu:−(x[1])T− |     |     |     |     |     |
| ---- | ---------------------------------- | --- | --- | --- | --- | --- |
Gọi ma trận Z(i) kích thước N∗l(i) trong đó z (i)[k] là giá trị thứ j trong layer i sau bước tính
j
tổnglinearcủadữliệuthứktrongdataset.
***Kíhiệu(i)làlayerthứivàkíhiệu[k]làdữliệuthứktrongdataset.
(i)[k]
Tương tự, gọi ma trận A(i) kích thước N∗l(i) trong đó a là giá trị thứ j trong layer i sau
j
khiápdụngactivationfunctioncủadữliệuthứktrongdataset.

5.4 Logistic regression với toán tử XOR 89
Dođó
Hình5.6:Phéptínhcuốicùngkhôngđúngnhưngđểviếtcôngthứcchogọnlại.
Vậylàcóthểtínhđượcgiátrịdựđoáncủanhiềudữliệumộtlúcdướidạngmatrận.
Giờ từ input X ta có thể tính được giá trị dự đoán Yˆ, tuy nhiên việc chính cần làm là đi tìm
hệsốWvàb.Cóthểnghĩngaytớithuậttoángradientdescentvàviệcquantrọngnhấttrongthuật
toángradientdescentlàđitìmđạohàmcủacáchệsốđốivớilossfunction.Vàviệctínhđạohàm
củacáchệsốtrongneuralnetworkđượcthựchiệnbởithuậttoánbackpropagation,sẽđượcgiới
thiệuởbàisau.Vàvìbàinàycóquánhiềucôngthứcsợmọingườirốinêncodesẽđượcđểởbài
sau.
5.4 Logistic regression với toán tử XOR
Phầnnàykhôngbắtbuộc,nógiúpgiảithíchviệccónhiềulayerhơnthìmôhìnhsẽgiảiquyếtđược
cácbàitoánphứctạphơn.Cụthểlàmôhìnhlogisticregresionbàitrướckhôngbiểudiễnđượctoán

90 Chương 5. Neural network
tửXORnhưngnếuthêm1hiddenlayervới2nodeởgiữainputlayervàoutputlayerthìcóthểbiểu
diễnđượctoántửXOR.
AND, OR, XOR là các phép toán thực hiện phép tính trên bit. Thế bit là gì? bạn không cần
quantâm,chỉcầnbiếtmỗibitnhận1trong2giátrịlà0hoặc1.
5.4.1 NOT
PhéptínhNOTcủa1bitchoragiátrịngượclại.
A NOT(A)
0 1
1 0
5.4.2 AND
PhéptínhANDcủa2bitchogiátrị1nếucả2bitbằng1vàchogiátrịbằng0trongcáctrườnghợp
cònlại.Bảngchânlý
A B AANDB
0 0 0
0 1 0
1 0 0
1 1 1
Giờ muốn máy tính học toán tử AND, ta thấy là kết quả là 0 và 1, nên nghĩ ngay đến logistic
regressionvớidữliệu
x x y
1 2
0 0 0
0 1 0
1 0 0
1 1 1
Hình5.7:Chấmxanhlàgiátrị0,chấmđỏlàgiátrị1

| 5.4 Logistic | regression | với toán | tử XOR | 91  |
| ------------ | ---------- | -------- | ------ | --- |
Theobàitrước,thìlogisticregressionchínhlàđườngthẳngphânchiagiữacácđiểmnênápdụng
thuậttoántrongbàilogisticregressiontatìmđượcw =−1.5,w =1,w =1
0 1 2
Hình5.8:x ANDx
1 2
Hình5.9:Đườngthẳngy=1.5-xphânchia2miềndữliệu
Nhận xét, do phép tính NOT là đổi giá trị của bit, nên phép tính NOT(A AND B) có thể biểu
diễn như hình trên với việc đổi màu các điểm từ đỏ thành xanh và xanh thành đỏ. Do đó đường
phân chia không thay đổi và 2 miền giá trị đổi dấu cho nhau => giá trị các tham số đổi dấu
| w =1.5,w | =−1,w | =−1 |     |     |
| -------- | ----- | --- | --- | --- |
| 0        | 1 2   |     |     |     |

| 92  |                |        | Chương | 5. Neural network |
| --- | -------------- | ------ | ------ | ----------------- |
|     | Hình5.10:NOT(x | 1 ANDx | 2 )    |                   |
5.4.3 OR
PhéptínhORcủa2bitchogiátrị1nếu1trong2bitbằng1vàchogiátrịbằng0trongcáctrường
hợpcònlại.Bảngchânlý
A B AORB
0 0 0
0 1 1
1 0 1
1 1 1
| Tươngtựtacũngtìmđượcw | =−0.5,w | =1,w =1 |     |     |
| --------------------- | ------- | ------- | --- | --- |
|                       | 0       | 1 2     |     |     |
Hình5.11:x ORx
|     |     | 1 2 |     |     |
| --- | --- | --- | --- | --- |

5.4 Logistic regression với toán tử XOR 93
5.4.4 XOR
PhéptínhXORcủa2bitchogiátrị1nếuđúng1trong2bitbằng1vàchogiátrịbằng0trongcác
trườnghợpcònlại.Bảngchânlý
A B AXORB
0 0 0
0 1 1
1 0 1
1 1 0
Khithiếtlậpbàitoánlogisticregression,tacóđồthị
Rõrànglàkhôngthểdùngmộtđườngthẳngđểphânchiadữliệuthành2miền.Nênkhibạndùng
gradientdescentvàobàitoánXORthìbấtkểbạnchạybước2baonhiêulầnhaychỉnhlearning_rate
thếnàothìvẫnkhôngrađượckếtquảnhưmongmuốn.Logisticregressionnhưbàitrướckhôngthể
giảiquyếtđượcvấnđềnày,giờcầnmộtgiảiphápmới!!!

| 94  |     |     |     |     | Chương | 5. Neural network |
| --- | --- | --- | --- | --- | ------ | ----------------- |
Ápdụngcáckiếnthứcvềbitởtrênlại,tacó:
| A B | AXORB | AANDB NOT(AANDB) |     | AORB | (NOT(AANDB)AND(AORB)) |     |
| --- | ----- | ---------------- | --- | ---- | --------------------- | --- |
| 0 0 | 0     | 0                | 1   | 0    |                       | 0   |
| 0 1 | 1     | 0                | 1   | 1    |                       | 1   |
| 1 0 | 1     | 0                | 1   | 1    |                       | 1   |
| 1 1 | 0     | 1                | 0   | 1    |                       | 0   |
Dođó:AXORB=(NOT(AANDB)AND(AORB)),vậyđểtínhđượcXORtakếthợpNOT(AND)
vàORsauđótínhphéptínhAND.
Hình5.12:MôhìnhXOR
Nhìncóvẻrốinhỉ,cùngphântíchnhé:
• node NOT(x AND x ) chính là từ hình 5.10, với 3 mũi tên chỉ đến từ 1,x ,x với hệ số
|             | 1                       | 2            |     |     |     | 1 2 |
| ----------- | ----------------------- | ------------ | --- | --- | --- | --- |
| w ,w        | ,w tươngứnglà1.5,-1,-1. |              |     |     |     |     |
| 0           | 1 2                     |              |     |     |     |     |
| • nodetínhx | ORx                     | làtừhình5.11 |     |     |     |     |
|             | 1                       | 2            |     |     |     |     |
• nodetrongoutputlayerlàphéptínhANDtừ2nodecủalayertrước,giátrịhệsốtừhình1
mangxuống.
Nhậnxét:môhìnhlogisticregressionkhônggiảiquyếtđượcbàitoánXORnhưngmôhìnhmớithì
giảiquyếtđượcbàitoánXOR.Đâulàsựkhácnhau:
• Logisticregressionchỉcóinputlayervàoutputlayer
• Môhìnhmớicó1hiddenlayercó2nodeởgiữainputlayervàoutputlayer.
=>Càngnhiềulayervànodethìcànggiảiquyếtđượccácbàitoánphứctạphơn.
5.5 Bài tập
1. (a) Tạisaohàmactivationphảinon-linear?Điềugìxẩyranếuhàmlinearactivationđược
sửdụng?

5.5 Bài tập 95
(b) Tínhoutput1NeuralNetworkđơngiản(2nodesinputlayer,2nodeshiddenlayer,1
nodeoutputlayer)vớihàmactivationf(x)=x+1chotấtcảcácnode,tấtcảcáchệsố
w=1vàb=0.
2. Tạisaocầnnhiềulayervànhiềunodetrong1hiddenlayer?
3. Codepythonchomạngneuralnetworkvới1hiddenlayer,sigmoidactivation.

6. Backpropagation
Bàitrướcđãhọcvềmôhìnhneuralnetworkvàfeedforward,giờtacầnđitìmhệsốWvàb.Cóthể
nghĩngaytớithuậttoángradientdescentvàviệcquantrọngnhấttrongthuậttoángradientdescent
làđitìmđạohàmcủacáchệsốđốivớilossfunction.Bàinàysẽtínhđạohàmcủacáchệsốtrong
neuralnetworkvớithuậttoánbackpropagation.
Bạnnênhoànthànhbàineuralnetworktrướckhibắtđầubàinàyvàbàinàylàkhôngbắtbuộcđể
theocácbàitiếptheotrongsách.
6.1 Bài toán XOR với neural network
BảngchânlýchotoánxửXOR
A B AXORB
0 0 0
0 1 1
1 0 1
1 1 0
Bàitrướcđãchứngminhlàmôhìnhlogisticregressiontrongbài2khôngthểbiểudiễnđượctoán
tửXOR.ĐểbiểudiễntoántửXORtacầnthêm1hiddenlayervới2node.
6.1.1 Model
Nhắclạikiếnthứcbàitrước:
• Môhìnhtrêncó2layer(sốlượnglayercủamôhìnhkhôngtínhinputlayer)
• Môhình:2-2-1,nghĩalà2nodetronginputlayer,1hiddenlayercó2nodevàoutputlayercó
1node.
• Inputlayervàhiddenlayerluônthêmnode1đểtínhbiascholayersau,nhưngkhôngtính
vàosốlượngnodetronglayer
• Ởmỗinodetronghiddenlayervàoutputlayerđềuthựchiện2bước:tínhtổnglinearvàáp
dụngactivationfunction.

| 98  |     |     | Chương | 6. Backpropagation |
| --- | --- | --- | ------ | ------------------ |
• Cáchệsốvàbiastươngứngđượckýhiệunhưtronghình
Feedforward
| (1)          | (1) (1)           | (1)           |     |     |
| ------------ | ----------------- | ------------- | --- | --- |
| • z =b       | +x 1 ∗w           | +x 2 ∗w       |     |     |
| 1            | 1 11              | 21            |     |     |
| (1)          | (1)               |               |     |     |
| • a =σ(z     | )                 |               |     |     |
| 1            | 1                 |               |     |     |
| (1)          | (1) (1)           | (1)           |     |     |
| • z =b       | +x ∗w             | +x ∗w         |     |     |
| 2            | 2 1 12            | 2 22          |     |     |
| • a (1) =σ(z | (1) )             |               |     |     |
| 2            | 2                 |               |     |     |
| z (2) =b     | (2) +a (1) ∗w (2) | +a (1) ∗w (2) |     |     |
•
| 1   | 1 1 11 | 2 21 |     |     |
| --- | ------ | ---- | --- | --- |
(2) (2)
| • yˆ=a | =σ(z ) |     |     |     |
| ------ | ------ | --- | --- | --- |
1 1
Viếtdướidạngmatrận
Z(1)=X∗W(1)+b(1)
A(1)=σ(Z(1))
Z(2)=A(1)∗W(2)+b(2)
Yˆ
=A(2)=σ(Z(2))
6.1.2 Loss function
Hàmlossfucntionvẫndùnggiốngnhưtrongbài2
Vớimỗiđiểm(x[i],y),gọihàmlossfunction
i

| 6.1 | Bài toán | XOR                         | với neural | network |     |     |     |     |     |     |     | 99  |
| --- | -------- | --------------------------- | ---------- | ------- | --- | --- | --- | --- | --- | --- | --- | --- |
|     | L=−(y    | i ∗log(yˆ)+(1−y)∗log(1−yˆ)) | i          | i       |     | i   |     |     |     |     |     |     |
Hàmlossfunctiontrêntoànbộdữliệu
N
|     | J=−∑(y | ∗log(yˆ)+(1−y)∗log(1−yˆ)) |     |     |     |     |     |     |     |     |     |     |
| --- | ------ | ------------------------- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
|     |        | i                         | i   | i   |     | i   |     |     |     |     |     |     |
i=1
| 6.1.3 Gradient |     | descent |     |     |     |     |     |     |     |     |     |     |
| -------------- | --- | ------- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
Để áp dụng gradient descent ta cần tính được đạo hàm của các hệ số W và bias b với hàm loss
function.
***Kíhiệuchuẩnvềđạohàm
• Khihàmf(x)làhàm1biếnx,vídụ: f(x)=2∗x+1.Đạohàmcủafđốivớibiếnxkíhiệulà
df
dx
f(x,y)=x2+y2.Đạohàmfvớibiếnxkíhiệulà
• Khihàmf(x,y)làhàmnhiềubiến,vídụ
∂f
∂x
Vớimỗiđiểm(x([i],y),hàmlossfunction
i
|     |     |     |     |     |     |     | (2) | (1) | (2) | (1) | (2) | (2) |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
L=−(y ∗log(yˆ)+(1−y)∗log(1−yˆ))trongđóyˆ =a =σ(a ∗w +a ∗w +b )là
|                          | i   | i                             | i   |                          | i   |     | i 1       | 1   | 11  | 2   | 21  | 1   |
| ------------------------ | --- | ----------------------------- | --- | ------------------------ | --- | --- | --------- | --- | --- | --- | --- | --- |
| giátrịmàmodeldựđoán,còny |     |                               |     | i làgiátrịthậtcủadữliệu. |     |     |           |     |     |     |     |     |
|                          | ∂L  | ∂(y ∗log(yˆ)+(1−y)∗log(1−yˆ)) |     |                          |     |     | y 1−y     |     |     |     |     |     |
|                          | =−  | i                             | i   |                          | i   | i   | =−( i −   | i   | )   |     |     |     |
|                          | ∂yˆ |                               |     | ∂yˆ                      |     |     | yˆ (1−yˆ) |     |     |     |     |     |
|                          | i   |                               |     | i                        |     |     | i         |     |     |     |     |     |
TínhđạohàmLvớiW(2),b(2)
|     |     |     | ∂L  |     | dL  | ∂yˆ |     |     |     |     |     |     |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
i
| Ápdụngchainruletacó: |     |     |     | =   | ∗    |     |     |     |     |     |     |     |
| -------------------- | --- | --- | --- | --- | ---- | --- | --- | --- | --- | --- | --- | --- |
|                      |     |     |     | (2) | dyˆ  | (2) |     |     |     |     |     |     |
|                      |     |     | ∂b  |     | i ∂b |     |     |     |     |     |     |     |
|                      |     |     |     | 1   |      | 1   |     |     |     |     |     |     |
Từđồthịtathấy:

| 100 |     |     |     |     |     |     |     | Chương | 6. Backpropagation |     |
| --- | --- | --- | --- | --- | --- | --- | --- | ------ | ------------------ | --- |
∂yˆ
|     | i   | =yˆ ∗(1−yˆ) |     |     |     |     |     |     |     |     |
| --- | --- | ----------- | --- | --- | --- | --- | --- | --- | --- | --- |
|     |     | i           | i   |     |     |     |     |     |     |     |
(2)
∂b
1
∂yˆ
|     | i   | (1)    |         |     |     |     |     |     |     |     |
| --- | --- | ------ | ------- | --- | --- | --- | --- | --- | --- | --- |
|     |     | =a ∗yˆ | ∗(1−yˆ) |     |     |     |     |     |     |     |
|     | (2) | 1      | i       | i   |     |     |     |     |     |     |
∂w
11
|     | ∂yˆ i | (1)    |         |     |     |     |     |     |     |     |
| --- | ----- | ------ | ------- | --- | --- | --- | --- | --- | --- | --- |
|     |       | =a ∗yˆ | ∗(1−yˆ) |     |     |     |     |     |     |     |
|     | (2)   | 2      | i       | i   |     |     |     |     |     |     |
∂w
21
∂yˆ
|     | i      | =w (2) ∗yˆ | ∗(1−yˆ) |     |     |     |     |     |     |     |
| --- | ------ | ---------- | ------- | --- | --- | --- | --- | --- | --- | --- |
|     |        |            | i       | i   |     |     |     |     |     |     |
|     | ∂a (1) | 11         |         |     |     |     |     |     |     |     |
1
∂yˆ
|     | i   | (2)    |           |     |     |     |     |     |     |     |
| --- | --- | ------ | --------- | --- | --- | --- | --- | --- | --- | --- |
|     |     | =w ∗yˆ | i ∗(1−yˆ) | i   |     |     |     |     |     |     |
|     | (1) | 21     |           |     |     |     |     |     |     |     |
∂a
2
Dođó
|     | ∂L     | ∂L  | ∂yˆ    | y   | 1−y     |                  |     |                       |     |     |
| --- | ------ | --- | ------ | --- | ------- | ---------------- | --- | --------------------- | --- | --- |
|     | =      | ∗   | i =−(  | i   | − i     | )∗yˆ ∗(1−yˆ)=−(y |     | ∗(1−yˆ)−(1−y)∗yˆ))=yˆ |     | −y  |
|     |        |     |        |     |         | i i              |     | i i                   | i i | i i |
|     | ∂b (2) | ∂yˆ | ∂b (2) | yˆ  | (1−yˆ ) |                  |     |                       |     |     |
|     |        | i   |        | i   | i       |                  |     |                       |     |     |
|     | 1      |     | 1      |     |         |                  |     |                       |     |     |
Tươngtự
∂L
(1)
|     |     | =a ∗(yˆ | −y) |     |     |     |     |     |     |     |
| --- | --- | ------- | --- | --- | --- | --- | --- | --- | --- | --- |
|     | (2) | 1       | i i |     |     |     |     |     |     |     |
∂w
11
∂L
(1)
|     |     | =a ∗(yˆ | −y) |     |     |     |     |     |     |     |
| --- | --- | ------- | --- | --- | --- | --- | --- | --- | --- | --- |
|     | (2) | 2       | i i |     |     |     |     |     |     |     |
∂w
21
∂L
(2)
|     |     | =w ∗(yˆ | −y) |     |     |     |     |     |     |     |
| --- | --- | ------- | --- | --- | --- | --- | --- | --- | --- | --- |
|     | (1) | 11      | i i |     |     |     |     |     |     |     |
∂a
1
∂L
(2)
|     |     | =w ∗(yˆ | −y) |     |     |     |     |     |     |     |
| --- | --- | ------- | --- | --- | --- | --- | --- | --- | --- | --- |
|     | (1) | 21      | i i |     |     |     |     |     |     |     |
∂a
2
Biểudiễndướidạngmatrận
***Lưuý:đạohàmcủaLđốivớimatrậnWkíchthướcm*ncũnglàmộtmatrậncùngkíchthước
m*n.
|       | ∂J    |          |      |      | ∂J       |        | ∂J    |      |                      |     |
| ----- | ----- | -------- | ---- | ---- | -------- | ------ | ----- | ---- | -------------------- | --- |
|       |       | =(A(1))T | ∗(Yˆ |      | =(sum(Yˆ | −Y))T, |       | =(Yˆ | −Y)∗(W(2))T,phéptính |     |
| Dođó, |       |          |      | −Y), |          |        |       |      |                      |     |
|       | ∂W(2) |          |      |      | ∂b(2)    |        | ∂A(1) |      |                      |     |
sumtínhtổngcáccộtcủamatrận.

| 6.1 | Bài toán | XOR | với | neural | network |     |     | 101 |
| --- | -------- | --- | --- | ------ | ------- | --- | --- | --- |
sốW(2),b(2).
Vậy là đã tính xong đạo hàm của L với hệ Giờ sẽ đi tính đạo hàm của L với hệ số
W(1),b(1).Khoan,tưởngchỉcầntínhđạohàmcủaLvớicáchệsốWvàbiasb,tạisaocầntínhđạo
hàmcủaLvớiA(1) ???Khitínhđạohàmcủahệsốvàbiastronglayertrướcđấysẽcầndùngđến.
TínhđạohàmLvớiW(1),b(1)
|     | (1)  | (1) |     | (1)  | (1) |     |     |     |
| --- | ---- | --- | --- | ---- | --- | --- | --- | --- |
| Doa | =σ(b | +x  | ∗w  | +x   | ∗w  | )   |     |     |
|     | 1    | 1   | 1   | 11 2 | 21  |     |     |     |
(1)
|     |     |     |     | ∂L  | ∂L  | ∂a  |     |     |
| --- | --- | --- | --- | --- | --- | --- | --- | --- |
1
| Ápdụngchainruletacó: |     |     |     |     | =   | ∗       |     |     |
| -------------------- | --- | --- | --- | --- | --- | ------- | --- | --- |
|                      |     |     |     | (1) |     | (1) (1) |     |     |
|                      |     |     |     | ∂b  | ∂a  | ∂b      |     |     |
|                      |     |     |     | 1   |     | 1 1     |     |     |
Tacó:
|     | ∂a (1) | ∂a (1) | z (1) |     |       |     |     |     |
| --- | ------ | ------ | ----- | --- | ----- | --- | --- | --- |
|     | 1      | 1      | 1     | (1) |       | (1) |     |     |
|     | =      |        | ∗     | =a  | ∗(1−a | )   |     |     |
|     | (1)    | (1)    | (1)   | 1   |       | 1   |     |     |
|     | ∂b     | z      | ∂b    |     |       |     |     |     |
|     | 1      | 1      | 1     |     |       |     |     |     |
Dođó
|     | ∂L  | (1)   |     | (1) (2) |      |     |     |     |
| --- | --- | ----- | --- | ------- | ---- | --- | --- | --- |
|     | =a  | ∗(1−a |     | )∗w     | ∗(yˆ | −y) |     |     |
|     |     | 1     |     | 1 11    |      | i i |     |     |
∂b (1)
1
Tươngtự
∂L
|     |     |     | (1)   | (1) | (2) |          |     |     |
| --- | --- | --- | ----- | --- | --- | -------- | --- | --- |
|     | =x  | ∗a  | ∗(1−a | )∗w |     | ∗(yˆ −y) |     |     |
|     | (1) | 1   | 1     | 1   | 11  | i i      |     |     |
∂w
11
∂L
|     | =x  | ∗a  | (1) ∗(1−a | (1) )∗w | (2) | ∗(yˆ −y) |     |     |
| --- | --- | --- | --------- | ------- | --- | -------- | --- | --- |
|     |     | 1   |           |         |     | i i      |     |     |
|     | (1) |     | 2         | 2       | 11  |          |     |     |
∂w
12
∂L
|     | =x  | ∗a (1) ∗(1−a |     | (1) )∗w | (2) ∗(yˆ | −y) |     |     |
| --- | --- | ------------ | --- | ------- | -------- | --- | --- | --- |
|     | 2   |              |     |         |          | i i |     |     |
|     | (1) | 1            |     | 1       | 21       |     |     |     |
∂w
21
∂L
|     |      | (1)      |     | (1) | (2)  |         |     |     |
| --- | ---- | -------- | --- | --- | ---- | ------- | --- | --- |
|     | =x 2 | ∗a ∗(1−a |     | )∗w | ∗(yˆ | i −y) i |     |     |
|     | (1)  | 2        |     | 2   | 21   |         |     |     |
∂w
22
Viếtdướidạngmatrận
|                                 |     |     |     |     |     | ∂J ∂J ∂A(1)       | ∂Z(1)  |     |
| ------------------------------- | --- | --- | --- | --- | --- | ----------------- | ------ | --- |
| Cóthểtạmviếtdướidạngchainrulelà |     |     |     |     |     | = ∗               | ∗ (1). |     |
|                                 |     |     |     |     |     | ∂W(1) ∂A(1) ∂Z(1) | ∂W(1)  |     |
∂J
| Từtrênđãtínhđược |     |     |     | =(Yˆ | −Y)∗(W(2))T |     |     |     |
| ---------------- | --- | --- | --- | ---- | ----------- | --- | --- | --- |
∂A(1)
dσ(x)
Đạohàmcủahàmsigmoid =σ(x)∗(1−σ(x))vàA(1)=σ(Z(1)),nêntrong(1)cóthểhiểu
dx
∂A(1)
=A(1)∗(1−A(1))
là
∂Z(1)
∂Z(1)
Cuốicùng,Z(1)=X∗W(1)+b(1)nêncóthểtạmhiểu =X,nógiốngnhư f(x)=a∗x+b=>
∂W(1)
df
=avậy.
dx
∂J
|     |     |     |     | =XT ∗(((Yˆ | −Y)∗(W(2))T)⊗A(1)⊗(1−A(1))) |     |     |     |
| --- | --- | --- | --- | ---------- | --------------------------- | --- | --- | --- |
Kếthợptấtcảlại
∂W(1)
Thếkhinàothìdùngelement-wise(⊗),khinàodùngnhânmatrận(∗)?
• Khitínhđạohàmngượclạiquabướcactivationthìdùng(⊗)
• Khicóphéptínhnhânmatrậnthìdùng(∗),nhưngđặcbiệtchúýđếnkíchthướcmatrậnvà
dùngtransposenếucầnthiết.Vídụ:matrậnXkíchthướcN*3,Wkíchthước3*4,Z=X*

| 102 |                      |     |     |     |     |     |     | Chương |      | 6. Backpropagation |
| --- | -------------------- | --- | --- | --- | --- | --- | --- | ------ | ---- | ------------------ |
|     |                      |     |     |     | ∂J  |     | ∂J  | ∂J     | ∂J   |                    |
|     | WsẽcókíchthướcN*4thì |     |     |     | =XT | ∗(  | )và | =(     | )∗WT |                    |
|     |                      |     |     | ∂W  |     |     | ∂Z  | ∂X     | ∂Z   |                    |
∂L
| Tươngtự, |     | =sum(((Yˆ |     | −Y)∗(W(2))T)⊗A(1))T |     |     |     |     |     |     |
| -------- | --- | --------- | --- | ------------------- | --- | --- | --- | --- | --- | --- |
∂b(1)
Vậy là đã tính xong hết đạo hàm của loss function với các hệ số W và bias b, giờ có thể áp
dụnggradientdescentđểgiảibàitoán.
∂L
Giờ thử tính , ở bài này thì không cần vì chỉ có 1 hidden layer, nhưng nếu nhiều hơn 1
∂x
1
hiddenlayerthìbạncầntínhbướcnàyđểtínhđạohàmvớicáchệsốtrướcđó.
(1)
|         |     | Hình6.1:Đườngmàuđỏchow |     |           |     |     | ,đườngmàuxanhchox |       |      |      |
| ------- | --- | ---------------------- | --- | --------- | --- | --- | ----------------- | ----- | ---- | ---- |
|         |     |                        |     |           |     |     | 11                |       |      | 1    |
|         |     | (1)                    |     | (1)       |     | (1) | (1)               |       | (1)  | (1)  |
| Tathấyw |     | chỉtácđộngđếna         |     | ,cụthểlàa |     |     | =σ(b              | +x ∗w | +x   | ∗w ) |
|         |     | 11                     |     | 1         |     | 1   | 1                 | 1     | 11 2 | 21   |
Tuynhiênx khôngnhữngtácđộngđếna (1) màcòntácđộngđếna (1) ,nênkhiápdụngchainrule
1
|                    |     |     |     |                         |     | 1   |     |     | 2   |     |
| ------------------ | --- | --- | --- | ----------------------- | --- | --- | --- | --- | --- | --- |
|                    |     |     |     |                         |     |     |     | (1) | (1) |     |
| tínhđạohàmcủaLvớix |     |     | 1   | cầntínhtổngđạohàmquacảa |     |     |     | vàa | .   |     |
|                    |     |     |     |                         |     |     |     | 1   | 2   |     |
Dođó:

|     | 6.2 | Mô hình | tổng | quát |     |     |     |     |     |     |     |     |     | 103 |
| --- | --- | ------- | ---- | ---- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
|     |     |         |      | (1)  |     |     | (1) |     |     |     |     |     |     |     |
|     |     | ∂L      | ∂L   | ∂a   | ∂L  | ∂a  |     |     |     |     |     |     |     |     |
= ∗ 1 + ∗ 2 =w (1) ∗a (1) ∗(1−a (1) )∗w (2) ∗(y −yˆ)+w (1) ∗a (1) ∗
|     |      |      |        |        |        |     | 11  | 1   |     | 1   | 11 i | i   | 12  | 2   |
| --- | ---- | ---- | ------ | ------ | ------ | --- | --- | --- | --- | --- | ---- | --- | --- | --- |
|     |      | ∂x   | ∂a (1) | ∂x     | ∂a (1) | ∂x  |     |     |     |     |      |     |     |     |
|     |      | 1    | 1      | 1      | 2      |     | 1   |     |     |     |      |     |     |     |
|     |      | (1)  | (2)    |        |        |     |     |     |     |     |      |     |     |     |
|     | (1−a | )∗w  | ∗(y    | i −yˆ) | i      |     |     |     |     |     |      |     |     |     |
|     |      | 2    | 21     |        |        |     |     |     |     |     |      |     |     |     |
| 6.2 | Mô   | hình | tổng   | quát   |        |     |     |     |     |     |      |     |     |     |
Hình6.2:Môhìnhneuralnetwork
Bạncóthểxemlạibiểudiễndạngmatrậnvớineuralnetworkởbàitrước.
∂J
|     |     | 1. Bước1:Tính |     |     | ,trongđóYˆ | =A(3) |     |     |     |     |     |     |     |     |
| --- | --- | ------------- | --- | --- | ---------- | ----- | --- | --- | --- | --- | --- | --- | --- | --- |
∂Yˆ
|     |     |               |     | ∂J  |            |     | ∂J ∂A(3)  | ∂J  |        | ∂J  | ∂A(3) |            | ∂J  |      |
| --- | --- | ------------- | --- | --- | ---------- | --- | --------- | --- | ------ | --- | ----- | ---------- | --- | ---- |
|     |     | 2. Bước2:Tính |     |     | =(A(2))T∗( |     | ⊗         | ),  | =(sum( |     | ⊗     | ))T vàtính |     | =    |
|     |     |               |     | ∂W  | ˆ (3)      |     | ∂Yˆ ∂Z(3) | ∂b( | ˆ 3)   | ∂Yˆ | ∂Z(3) |            | ∂A( | ˆ 2) |
∂A(3)
∂J
|     |     | (   | ⊗   | )∗(W(3))T |     |     |     |     |     |     |     |     |     |     |
| --- | --- | --- | --- | --------- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
∂Yˆ
∂Z(3)
|     |     |               |     | ∂J  |          |     | ∂J    | ∂A(2) | ∂J       |        | ∂J    | ∂A(2) |        |     |
| --- | --- | ------------- | --- | --- | -------- | --- | ----- | ----- | -------- | ------ | ----- | ----- | ------ | --- |
|     |     |               |     |     | =(A(1))T |     | ∗( ⊗  |       | ),       | =(sum( | ⊗     |       | ))T    |     |
|     |     | 3. Bước3:Tính |     |     |          |     |       |       |          |        |       |       | vàtính |     |
|     |     |               |     |     | ˆ (2)    |     | ∂A(2) | ∂Z(2) | ∂b( ˆ 2) |        | ∂A(2) | ∂Z(2) |        |     |
∂W
∂A(2)
|     |     | ∂J       |         | ∂J  |           |     |       |       |        |        |       |       |            |     |
| --- | --- | -------- | ------- | --- | --------- | --- | ----- | ----- | ------ | ------ | ----- | ----- | ---------- | --- |
|     |     |          | =(      | ⊗   | )∗(W(2))T |     |       |       |        |        |       |       |            |     |
|     |     | ∂A( ˆ 1) | ∂A(2)   |     | ∂Z(2)     |     |       |       |        |        |       |       |            |     |
|     |     |          |         |     |           |     |       | ∂A(1) |        |        |       | ∂A(1) |            |     |
|     |     |          |         | ∂J  |           |     | ∂J    |       | ∂J     |        | ∂J    |       |            |     |
|     |     | 4. Bước  | 4: Tính |     | =(A(0))T  |     | ∗( ⊗  |       | ),     | =(sum( |       | ⊗     | ))T, trong |     |
|     |     |          |         |     | ˆ         |     | ∂A(1) | ∂Z(1) | ˆ      |        | ∂A(1) | ∂Z(1) |            |     |
|     |     |          |         | ∂W  | (1)       |     |       |       | ∂b( 1) |        |       |       |            |     |
đóA(0)=X
NếunetworkcónhiềulayerhơnthìcứtiếptụcchođếnkhitínhđượcđạohàmcủalossfunctionJ
vớitấtcảcáchệsốWvàbiasb.

| 104 |     |     |     | Chương | 6. Backpropagation |
| --- | --- | --- | --- | ------ | ------------------ |
∂A(i)
=A(i)⊗(1−A(i))
Nếuhàmactivationlàsigmoidthì
∂Z(i)
Ởbàitrướcquátrìnhfeedforward
Hình6.3:Quátrìnhfeedforward
Thìởbàinàyquátrìnhtínhđạohàmngượclại
Hình6.4:Quátrìnhbackpropagation
Đấylàvìsaothuậttoánđượcgọilàbackpropagation(lantruyềnngược)
6.3 Python code
| # Thêm thư viện |       |     |     |     |     |
| --------------- | ----- | --- | --- | --- | --- |
| import numpy    | as np |     |     |     |     |
| import pandas   | as pd |     |     |     |     |
# Hàm sigmoid
def sigmoid(x):
return 1/(1+np.exp(-x))
| # Đạo hàm hàm | sigmoid |     |     |     |     |
| ------------- | ------- | --- | --- | --- | --- |
def sigmoid_derivative(x):
return x*(1-x)
| # Lớp neural | network |     |     |     |     |
| ------------ | ------- | --- | --- | --- | --- |
class NeuralNetwork:
| def __init__(self, |           | layers, alpha=0.1): |               |     |     |
| ------------------ | --------- | ------------------- | ------------- | --- | --- |
|                    | # Mô hình | layer               | ví dụ [2,2,1] |     |     |
| self.layers        | = layers  |                     |               |     |     |
| # Hệ số            | learning  | rate                |               |     |     |
| self.alpha         | = alpha   |                     |               |     |     |
| # Tham             | số W, b   |                     |               |     |     |
| self.W             | = []      |                     |               |     |     |

| 6.3 | Python | code |                                 |                 |      |     |       |              |     | 105 |
| --- | ------ | ---- | ------------------------------- | --------------- | ---- | --- | ----- | ------------ | --- | --- |
|     | self.b |      | = []                            |                 |      |     |       |              |     |     |
|     | #      | Khởi | tạo các                         | tham            | số ở | mỗi | layer |              |     |     |
|     | for    | i    | in range(0,                     | len(layers)-1): |      |     |       |              |     |     |
|     |        |      | w_ = np.random.randn(layers[i], |                 |      |     |       | layers[i+1]) |     |     |
|     |        |      | b_ = np.zeros((layers[i+1],     |                 |      |     |       | 1))          |     |     |
self.W.append(w_/layers[i])
self.b.append(b_)
|     |     | # Tóm           | tắt mô | hình | neural | network |     |     |     |     |
| --- | --- | --------------- | ------ | ---- | ------ | ------- | --- | --- | --- | --- |
|     | def | __repr__(self): |        |      |        |         |     |     |     |     |
return "Neural network [{}]".format("-".join(str(l) for l in self.layers))
|     |     | # Train           | mô  | hình với | dữ     | liệu |     |     |     |     |
| --- | --- | ----------------- | --- | -------- | ------ | ---- | --- | --- | --- | --- |
|     | def | fit_partial(self, |     |          | x, y): |      |     |     |     |     |
A = [x]
|     |     | # quá | trình                     | feedforward |                  |     |            |       |                  |     |
| --- | --- | ----- | ------------------------- | ----------- | ---------------- | --- | ---------- | ----- | ---------------- | --- |
|     |     | out   | = A[-1]                   |             |                  |     |            |       |                  |     |
|     |     | for   | i in range(0,             |             | len(self.layers) |     |            | - 1): |                  |     |
|     |     |       | out = sigmoid(np.dot(out, |             |                  |     | self.W[i]) |       | + (self.b[i].T)) |     |
A.append(out)
|     |     | # quá | trình                  | backpropagation |                   |     |                       |                               |     |     |
| --- | --- | ----- | ---------------------- | --------------- | ----------------- | --- | --------------------- | ----------------------------- | --- | --- |
|     |     | y =   | y.reshape(-1,          |                 | 1)                |     |                       |                               |     |     |
|     |     | dA =  | [-(y/A[-1]             | -               | (1-y)/(1-A[-1]))] |     |                       |                               |     |     |
|     |     | dW =  | []                     |                 |                   |     |                       |                               |     |     |
|     |     | db =  | []                     |                 |                   |     |                       |                               |     |     |
|     |     | for   | i in reversed(range(0, |                 |                   |     | len(self.layers)-1)): |                               |     |     |
|     |     |       | dw_ = np.dot((A[i]).T, |                 |                   |     | dA[-1]                | * sigmoid_derivative(A[i+1])) |     |     |
db_ = (np.sum(dA[-1] * sigmoid_derivative(A[i+1]), 0)).reshape(-1,1)
dA_ = np.dot(dA[-1] * sigmoid_derivative(A[i+1]), self.W[i].T)
dW.append(dw_)
db.append(db_)
dA.append(dA_)
|     |     | # Đảo     | ngược         | dW, db        |                      |          |              |     |         |     |
| --- | --- | --------- | ------------- | ------------- | -------------------- | -------- | ------------ | --- | ------- | --- |
|     |     | dW =      | dW[::-1]      |               |                      |          |              |     |         |     |
|     |     | db =      | db[::-1]      |               |                      |          |              |     |         |     |
|     |     |           | # Gradient    |               | descent              |          |              |     |         |     |
|     |     | for       | i in range(0, |               | len(self.layers)-1): |          |              |     |         |     |
|     |     |           | self.W[i]     | = self.W[i]   |                      | -        | self.alpha   |     | * dW[i] |     |
|     |     |           | self.b[i]     | = self.b[i]   |                      | -        | self.alpha   |     | * db[i] |     |
|     | def | fit(self, | X,            | y, epochs=20, |                      |          | verbose=10): |     |         |     |
|     |     | for       | epoch in      | range(0,      |                      | epochs): |              |     |         |     |

| 106 |                     |              |     |                        |          |                   |     | Chương | 6. Backpropagation |
| --- | ------------------- | ------------ | --- | ---------------------- | -------- | ----------------- | --- | ------ | ------------------ |
|     | self.fit_partial(X, |              |     |                        | y)       |                   |     |        |                    |
|     | if                  | epoch        | %   | verbose                | == 0:    |                   |     |        |                    |
|     |                     | loss         | =   | self.calculate_loss(X, |          |                   |     | y)     |                    |
|     |                     | print("Epoch |     |                        | {}, loss | {}".format(epoch, |     |        | loss))             |
# Dự đoán
| def | predict(self,        |                            | X):               |                  |            |     |     |                  |     |
| --- | -------------------- | -------------------------- | ----------------- | ---------------- | ---------- | --- | --- | ---------------- | --- |
|     | for i                | in range(0,                |                   | len(self.layers) |            |     | -   | 1):              |     |
|     | X                    | = sigmoid(np.dot(X,        |                   |                  | self.W[i]) |     |     | + (self.b[i].T)) |     |
|     | return               | X                          |                   |                  |            |     |     |                  |     |
|     | # Tính               | loss                       | function          |                  |            |     |     |                  |     |
| def | calculate_loss(self, |                            |                   |                  | X, y):     |     |     |                  |     |
|     | y_predict            |                            | = self.predict(X) |                  |            |     |     |                  |     |
|     | #return              | np.sum((y_predict-y)**2)/2 |                   |                  |            |     |     |                  |     |
return -(np.sum(y*np.log(y_predict) + (1-y)*np.log(1-y_predict)))
6.4 Bài tập
1. Tínhbackpropagationvớineuralnetwrokcó1hiddenlayerđãimplementtừbàitrước.

IV
Convolutional Neural
Network
| 7   | Giới thiệu | về  | xử lý ảnh |                |     |     |
| --- | ---------- | --- | --------- | -------------- | --- | --- |
|     |            |     |           | .............. |     | 109 |
7.1 Ảnhtrongmáytính
7.2 Phéptínhconvolution
7.3 Bàitập
| 8   | Convolutional |     | neural | network | ....... | 123 |
| --- | ------------- | --- | ------ | ------- | ------- | --- |
8.1 Thiếtlậpbàitoán
8.2 Convolutionalneuralnetwork
8.3 MạngVGG16
8.4 VisualizingConvolutionalNeuralNetwork
8.5 Bàitập
9
|     | Giới thiệu | keras | và bài | toán | phân loại | ảnh |
| --- | ---------- | ----- | ------ | ---- | --------- | --- |
139
9.1 Giớithiệuvềkeras
9.2 MNISTDataset
9.3 Pythoncode
9.4 Ứngdụngcủaviệcphânloạiảnh
9.5 Bàitập
| 10  | Ứng dụng | CNN | cho ô | tô tự | lái     |     |
| --- | -------- | --- | ----- | ----- | ------- | --- |
|     |          |     |       |       | ....... | 149 |
10.1 Giớithiệumôphỏngôtôtựlái
10.2 Bàitoánôtôtựlái
10.3 Pythoncode
10.4 Ápdụngmodelchoôtôtựlái
10.5 Bàitập

|          | 7. Giới   | thiệu | về xử | lý ảnh |
| -------- | --------- | ----- | ----- | ------ |
| 7.1 Ảnh  | trong máy | tính  |       |        |
| 7.1.1 Hệ | màu RGB   |       |       |        |
RGBviếttắtcủaRed(đỏ),Green(xanhlục),Blue(xanhlam),làbamàuchínhcủaánhsángkhi
táchratừlăngkính.Khitrộnbamàutrêntheotỉlệnhấtđịnhcóthểtạothànhcácmàukhácnhau.
Hình7.1:Thêmđỏvàoxanhlácâytạoravàng;thêmvàngvàoxanhlamtạoratrắng[19]
Vídụkhibạnchọnmàuởđây.Khibạnchọnmộtmàuthìsẽramộtbộbasốtươngứng(r,g,b)
Vớimỗibộ3sốr,g,bnguyêntrongkhoảng[0,255]sẽchoramộtmàukhácnhau.Docó256cách
chọnr,256cáchchọnmàug,256cáchchọnb=>tổngsốmàucóthểtạorabằnghệmàuRGBlà:
256*256*256=16777216màu!!!

110 Chương 7. Giới thiệu về xử lý ảnh
Hình7.2: màuđượcchọnlàrgb(102,255,153),nghĩalàr=102,g=255,b=153.
7.1.2 Ảnh màu
Vídụvềảnhmàutronghình7.3
Khibạnkíchchuộtphảivàoảnhtrongmáytính,bạnchọnproperties(mụccuốicùng),rồichọntab
details
Bạnsẽthấychiềudàiảnhlà800pixels(viếttắtpx),chiềurộng600pixels,kíchthướclà800*600.
Trướcgiờchỉhọcđơnvịđolàméthaycentimet,pixellàgìnhỉ?
Theowiki,pixel(hayđiểmảnh)làmộtkhốimàurấtnhỏvàlàđơnvịcơbảnnhấtđểtạonênmột
bứcảnhkỹthuậtsố.
Vậy bức ảnh trên kích thước 800 pixel * 600 pixel, có thể biểu diễn dưới dạng một ma trận
kíchthước600*800(vìđịnhnghĩamatrậnlàsốhàngnhânsốcột).

7.1 Ảnh trong máy tính 111
Hình7.3:Mathematicalbridge,Cambridge
Trongđómỗiphầntửw làmộtpixel.
ij
Nhưvậycóthểhiểulàmỗipixelthìbiểudiễnmộtmàuvàbứcảnhtrênlàsựkếthợprấtnhiềupixel.
Hiểuđơngiảnthìinbứcảnhra,kẻôvuôngnhưchơicờcarôvới800đườngthẳngởchiềudài,600
đườngởchiềurộng,thìmỗiôvuônglàmộtpixel,biểudiễnmộtchấmmàu.
Tuynhiênđểbiểudiễn1màutacần3thôngsố(r,g,b)nêngọiw =(r ,g ,b )đểbiểudiễndưới
ij ij ij ij
dạngmatrậnthìsẽnhưsau:
Hình7.4:Ảnhmàukíchthước3*3biểudiễndạngmatrận,mỗipixelbiểudiễngiátrị(r,g,b)

112 Chương 7. Giới thiệu về xử lý ảnh
Đểtiệnlưutrữvàxửlýkhôngthểlưutrong1matrậnnhưthếkiamàsẽtáchmỗigiátrịmàutrong
mỗipixelramộtmatrậnriêng.
Hình7.5:Táchmatrậntrênthành3matrậncùngkíchthước:mỗimatrậnlưugiátrịtừngmàukhác
nhaured,green,blue
Tổngquát
Hình7.6:Táchmatrậnbiểudiễnmàura3matrận,mỗimatrậnlưugiátrị1màu.
Mỗimatrậnđượctáchrađượcgọilà1channelnênảnhmàuđượcgọilà3channel:channelred,
channelgreen,channelblue.
Tómtắt:Ảnhmàulàmộtmatrậncácpixelmàmỗipixelbiểudiễnmộtđiểmmàu.Mỗiđiểmmàu
đượcbiểudiễnbằngbộ3số(r,g,b).Đểtiệnchoviệcxửlýảnhthìsẽtáchmatrậnpixelra3channel
red,green,blue.
7.1.3 Tensor là gì
Khi dữ liệu biểu diễn dạng 1 chiều, người ta gọi là vector, mặc định khi viết vector sẽ viết dưới
dạngcột.
Khidữliệudạng2chiều,ngườitagọilàmatrận,kíchthướclàsốhàng*sốcột.
Hình7.7:Vectorvkíchthướcn,matrậnWkíchthướcm*n

7.1 Ảnh trong máy tính 113
Khidữliệunhiềuhơn2nhiềuthìsẽđượcgọilàtensor,vídụnhưdữliệucó3chiều.
Đểýthìthấylàmatrậnlàsựkếthợpcủacácvectorcùngkíchthước.Xếpnvectorkíchthướcm
cạnhnhauthìsẽđượcmatrậnm*n.Thìtensor3chiềucũnglàsựkếthợpcủacácmatrậncùngkích
thước,xếpkmatrậnkíchthướcm*nlênnhausẽđượctensorkíchthướcm*n*k.
Hình7.8:Hìnhhộpchữnhậtkíchthướca*b*h
Tưởngtượngmặtđáylàmộtmatrậnkíchthướca*b,đượctạobởibvectorkíchthướca.Cảhình
hộplàtensor3chiềukíchthướca*b*h,đượctạobởixếphmatrậnkíchthướca*blênnhau.
Dođóbiểudiễnảnhmàutrênmáytínhởphầntrênsẽđượcbiểudiễndướidạngtensor3chiềukích
thước600*800*3docó3matrận(channel)màured,green,bluekíchthước600*800chồnglên
nhau.
Vídụbiểudiễnảnhmàukíchthước28*28,biểudiễndướidạngtensor28*28*3
Hình7.9:Ảnhmàubiểudiễndướidạngtensor[1]

114 Chương 7. Giới thiệu về xử lý ảnh
7.1.4 Ảnh xám
Hình7.10:Ảnhxámcủamathematicalbridge
Tươngtựảnhmàu,ảnhxámcũngcókíchthước800pixel*600pixel,cóthểbiểudiễndướidạng
mộtmatrậnkíchthước600*800(vìđịnhnghĩamatrậnlàsốhàngnhânsốcột).
Tuy nhiên mỗi pixel trong ảnh xám chỉ cần biểu diễn bằng một giá trị nguyên trong khoảng từ
[0,255]thayvì(r,g,b)nhưtrongảnhmàu.Dođókhibiểudiễnảnhxámtrongmáytínhchỉcầnmột
matrậnlàđủ.

7.2 Phép tính convolution 115
Hình7.11:Biểudiễnảnhxám
Giátrị0làmàuđen,255làmàutrắngvàgiátrịpixelcànggần0thìcàngtốivàcànggần255thì
càngsáng.
7.1.5 Chuyển hệ màu của ảnh
Mỗipixeltrongảnhmàuđượcbiểudiễnbằng3giátrị(r,g,b)còntrongảnhxámchỉcần1giátrịx
đểbiểudiễn.
Khi chuyển từ ảnh màu sang ảnh xám ta có thể dùng công thức: x = r * 0.299 + g * 0.587 +
b*0.114.
Tuy nhiên khi chuyển ngược lại, bạn chỉ biết giá trị x và cần đi tìm r,g,b nên sẽ không chính
xác.
7.2 Phép tính convolution
7.2.1 Convolution
Đểchodễhìnhdungtôisẽlấyvídụtrênảnhxám,tứclàảnhđượcbiểudiễndướidạngmatrậnA
kíchthướcm*n.
Ta định nghĩa kernel là một ma trận vuông kích thước k*k trong đó k là số lẻ. k có thể bằng
1,3,5,7,9,...Vídụkernelkíchthước3*3
Kíhiệuphéptínhconvolution(⊗),kíhiệuY =X⊗W
Với mỗi phần tử x trong ma trận X lấy ra một ma trận có kích thước bằng kích thước của
ij
kernelWcóphầntửx làmtrungtâm(đâylàvìsaokíchthướccủakernelthườnglẻ)gọilàmatrận
ij
A.Sauđótínhtổngcácphầntửcủaphéptínhelement-wisecủamatrậnAvàmatrậnW,rồiviết
vàomatrậnkếtquảY.

| 116 |     |     | Chương | 7. Giới | thiệu về xử | lý ảnh |
| --- | --- | --- | ------ | ------- | ----------- | ------ |
Vídụkhitínhtạix (ôkhoanhđỏtronghình),matrậnAcùngkíchthướcvớiW,cóx làmtrung
|     | 22  |     |     |     | 22  |     |
| --- | --- | --- | --- | --- | --- | --- |
tâmcómàunềndacamnhưtronghình.Sauđótínhy =sum(A⊗W)=x ∗w +x ∗w +
|         |          |          | 11       |       | 11 11 12        | 12  |
| ------- | -------- | -------- | -------- | ----- | --------------- | --- |
| x ∗w +x | ∗w +x ∗w | +x ∗w +x | ∗w +x ∗w | +x ∗w | =4.Vàlàmtươngtự |     |
| 13 13   | 21 21 22 | 22 23 23 | 31 31 32 | 32 33 | 33              |     |
vớicácphầntửcònlạitrongmatrận.
Thếthìsẽxửlýthếnàovớiphầntửởviềnngoàinhưx ?Bìnhthườngkhitínhthìsẽbỏquacác
11
phầntửởviềnngoài,vìkhôngtìmđượcmatrậnAởtrongX.
NênbạnđểýthấymatrậnYcókíchthướcnhỏhơnmatrậnX.KíchthướccủamatrậnYlà(m-k+1)
*(n-k+1).

7.2 Phép tính convolution 117
Hình7.12:CácbướcthựchiệnphéptínhconvolutionchomatrậnXvớikernelKởtrên
7.2.2 Padding
NhưởtrênthìmỗilầnthựchiệnphéptínhconvolutionxongthìkíchthướcmatrậnYđềunhỏhơn
X.TuynhiêngiờtamuốnmatrậnYthuđượccókíchthướcbằngmatrậnX=>Tìmcáchgiảiquyết
chocácphầntửởviền=>Thêmgiátrị0ởviềnngoàimatrậnX.
Hình7.13:MatrậnXkhithêmviền0bênngoài
RõrànglàgiờđãgiảiquyếtđượcvấnđềtìmAchophầntửx ,vàmatrậnYthuđượcsẽbằng
11

118 Chương 7. Giới thiệu về xử lý ảnh
kíchthướcmatrậnXbanđầu.
Phéptínhnàygọilàconvolutionvớipadding=1.Padding=knghĩalàthêmkvector0vàomỗiphía
(trên,dưới,trái,phải)củamatrận.
7.2.3 Stride
NhưởtrêntathựchiệntuầntựcácphầntửtrongmatrậnX,thuđượcmatrậnYcùngkíchthước
matrậnX,tagọilàstride=1.
Hình7.14: stride=1,padding=1
Tuynhiênnếustride=k(k>1)thìtachỉthựchiệnphéptínhconvolutiontrêncácphầntửx .
1+i∗k,1+j∗k
Vídụk=2.

| 7.2 Phép | tính convolution |     |     | 119 |
| -------- | ---------------- | --- | --- | --- |
Hình7.15:padding=1,stride=2
Hiểuđơngiảnlàbắtđầutừvịtríx sauđónhảykbướctheochiềudọcvàngangchođếnhếtma
11
trậnX.
KíchthướccủamatrậnYlà3*3đãgiảmđiđángkểsovớimatrậnX.
CôngthứctổngquátchophéptínhconvolutioncủamatrậnXkíchthướcm*nvớikernelkíchthước
m−k+2p n−k+2p
| k*k,stride=s,padding=pramatrậnYkíchthước( |     |     | +1)∗( | +1). |
| ----------------------------------------- | --- | --- | ----- | ---- |
|                                           |     | s   | s     |      |
Stridethườngdùngđểgiảmkíchthướccủamatrậnsauphéptínhconvolution.
Mọingườicóthểxemthêmtrựcquanhơnởđây.
| 7.2.4 Ý nghĩa | của phép | tính convolution |     |     |
| ------------- | -------- | ---------------- | --- | --- |
Mụcđíchcủaphéptínhconvolutiontrênảnhlàlàmmờ,làmnétảnh;xácđịnhcácđường;...Mỗi
kernelkhácnhauthìsẽphéptínhconvolutionsẽcóýnghĩakhácnhau.Vídụ:

120 Chương 7. Giới thiệu về xử lý ảnh
Hình7.16:Mộtsốkernelphổbiến[12]
7.3 Bài tập
1. Càithưviệnopencvtrênpythonvàthựchiệncôngviệcsau:
(a) Loadvàhiệnthịảnhmàu/xám
(b) Chuyểntừảnhmàusangảnhxám
(c) Resizeảnh
(d) Rotateảnh
(e) Thresholdtrênảnh

7.3 Bài tập 121
(f) Tìmcácđườngthẳng,đườngtròntrênảnh.
2. Thửcáckernelkhácnhautrênảnh(identity,edgedetection,sharpen,blue).
3. Tựimplementlạiphéptínhconvolutionvớiinputlàảnh,kernel,padding,stride.
4. Tưimplementlạithuậttoánsobeltìmedgecủaảnh.
5. TựimplementlạiHoughLine,HoughCircle,Cannybằngcodepythonthuần.

8. Convolutional neural network
Bàinàysẽgiớithiệuvềconvolutionalneuralnetwork,sẽđượcdùngkhiinputcủaneuralnetworklà
ảnh.Mọingườinênđọctrướcbàineuralnetworkvàxửlýảnhtrướckhibắtđầubàinày.
8.1 Thiết lập bài toán
Gầnđâyviệckiểmtramãcaptchađểxácminhkhôngphảirobotcủagooglebịchínhrobotvượtqua
Hình8.1:Robotvượtquakiểmtracaptcha
Thếnêngooglequyếtđịnhchorathuậttoánmới,dùngcamerachụpảnhngườidùngvàdùngdeep
learningđểxácminhxemảnhcóchứamặtngườikhôngthaychohệthốngcaptchacũ.

124 Chương 8. Convolutional neural network
Bàitoán:Inputmộtảnhmàukíchthước64*64,outputảnhcóchứamặtngườihaykhông.
8.2 Convolutional neural network
8.2.1 Convolutional layer
Môhìnhneuralnetworktừnhữngbàitrước
Hình8.2: Môhìnhneuralnetwork.
Mỗihiddenlayerđượcgọilàfullyconnectedlayer,têngọitheođúngýnghĩa,mỗinodetronghidden
layerđượckếtnốivớitấtcảcácnodetronglayertrước.Cảmôhìnhđượcgọilàfullyconnected
neuralnetwork(FCN).
Vấnđềcủafullyconnectedneuralnetworkvớixửlýảnh
Nhưbàitrướcvềxửlýảnh,thìảnhmàu64*64đượcbiểudiễndướidạng1tensor64*64*3.Nênđể
biểuthịhếtnộidungcủabứcảnhthìcầntruyềnvàoinputlayertấtcảcácpixel(64*64*3=12288).
Nghĩalàinputlayergiờcó12288nodes.

8.2 Convolutional neural network 125
Hình8.3:Inputlayervàhiddenlayer1
Giảsửsốlượngnodetronghiddenlayer1là1000.SốlượngweightWgiữainputlayervàhidden
layer1là12288*1000=12288000,sốlượngbiaslà1000=>tổngsốparameterlà:12289000.Đấy
mớichỉlàsốparametergiữainputlayervàhiddenlayer1,trongmodelcònnhiềulayernữa,vànếu
kíchthướcảnhtăng,vídụ512*512thìsốlượngparametertăngcựckìnhanh=>Cầngiảipháptốt
hơn!!!
Nhậnxét:
• Trongảnhcácpixelởcạnhnhauthườngcóliênkếtvớinhauhơnlànhữngpixelởxa.Vídụ
nhưphéptínhconvolutiontrênảnhởbàitrước.Đểtìmcácđườngtrongảnh,taápdụngsobel
kerneltrênmỗivùngkíchthước3*3.Haylàmnétảnhtaápdụngsharpenkernelcũngtrên
vùngcókíchthước3*3.
• Vớiphéptínhconvolutiontrongảnh,chỉ1kernelđượcdùngtrêntoànbộbứcảnh.Haynói
cáchkháclàcácpixelảnhchiasẻhệsốvớinhau.
=>Ápdụngphéptínhconvolutionvàolayertrongneuralnetworktacóthểgiảiquyếtđượcvấnđề
lượnglớnparametermàvẫnlấyrađượccácđặctrưngcủaảnh.
Convolutionallayerđầutiên
Bàitrướcphéptínhconvolutionthựchiệntrênảnhxámvớibiểudiễnảnhdạngmatrận

126 Chương 8. Convolutional neural network
Tuy nhiên ảnh màu có tới 3 channels red, green, blue nên khi biểu diễn ảnh dưới dạng tensor 3
chiều.Nêntacũngsẽđịnhnghĩakernellà1tensor3chiềukíchthướck*k*3.
Hình8.4:Phéptínhconvolutiontrênảnhmàuvớik=3.
Tađịnhnghĩakernelcócùngđộsâu(depth)vớibiểudiễnảnh,rồisauđóthựchiệndichuyểnkhối
kerneltươngtựnhưkhithựchiệntrênảnhxám.

| 8.2 Convolutional |     |     | neural | network |     |     |     |     |     |     |     | 127 |
| ----------------- | --- | --- | ------ | ------- | --- | --- | --- | --- | --- | --- | --- | --- |
Hình8.5:TensorX,W3chiềuđượcviếtdướidạng3matrix.
Khibiểudiễnmatrậntacần2chỉsốhàngvàcột:ivàj,thìkhibiểudiễnởdạngtensor3chiềucần
| thêmchỉsốđộsâuk.Nênchỉsốmỗiphầntửtrongtensorlàx |     |     |     |     |     |     |     | .   |     |     |     |     |
| ----------------------------------------------- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
ijk
| y =b+(x |     | ∗w  | +x      | ∗w   | +x  | ∗w +x   | ∗w    | +x  | ∗w      | +x  | ∗w  | +x ∗ |
| ------- | --- | --- | ------- | ---- | --- | ------- | ----- | --- | ------- | --- | --- | ---- |
| 11      | 111 | 111 | 121     | 121  | 131 | 131     | 211   | 211 | 221 221 | 231 | 231 | 311  |
| w +x    | ∗w  | +x  | ∗w      | )+(x | ∗w  | +x      | ∗w +x | ∗w  | +x      | ∗w  | +x  | ∗w + |
| 311     | 321 | 321 | 331 331 |      | 112 | 112 122 | 122   | 132 | 132 212 | 212 | 222 | 222  |
| x ∗w    | +x  | ∗w  | +x      | ∗w   | +x  | ∗w )+(x | ∗w    | +x  | ∗w      | +x  | ∗w  | +x ∗ |
| 232     | 232 | 312 | 312 322 | 322  | 332 | 332     | 113   | 113 | 123 123 | 133 | 133 | 213  |
| w +x    | ∗w  | +x  | ∗w      | +x   | ∗w  | +x      | ∗w +x | ∗w  | )=−25   |     |     |      |
| 213     | 223 | 223 | 233 233 | 313  | 313 | 323     | 323   | 333 | 333     |     |     |      |
Nhậnxét:
• OutputYcủaphéptínhconvolutiontrênảnhmàulà1matrix.
• Có1hệsốbiasđượccộngvàosaubướctínhtổngcácphầntửcủaphéptínhelement-wise
Cácquytắcđốivớipaddingvàstridetoànhoàntươngtựnhưởbàitrước.
Với mỗi kernel khác nhau ta sẽ học được những đặc trưng khác nhau của ảnh, nên trong mỗi
convolutionallayertasẽdùngnhiềukernelđểhọcđượcnhiềuthuộctínhcủaảnh.Vìmỗikernel
choraoutputlà1matrixnênkkernelsẽchorakoutputmatrix.Takếthợpkoutputmatrixnàylại
thành1tensor3chiềucóchiềusâuk.

| 128 | Chương | 8. Convolutional | neural network |
| --- | ------ | ---------------- | -------------- |
Hình8.6:Thựchiệnphéptínhconvolutiontrênảnhmàu.
Hình8.7:Convolutionallayerđầutiên
Outputcủaconvolutionallayerđầutiênsẽthànhinputcủaconvolutionallayertiếptheo.
Convolutionallayertổngquát
Giảsửinputcủa1convolutionallayertổngquátlàtensorkíchthướcH*W*D.
Kernel có kích thước F * F * D (kernel luôn có depth bằng depth của input và F là số lẻ),
stride:S,padding:P.
ConvolutionallayerápdụngKkernel.
|                                             | H−F+2P | W−F+2P |       |
| ------------------------------------------- | ------ | ------ | ----- |
| =>Outputcủalayerlàtensor3chiềucókíchthước:( |        | +1)∗(  | +1)∗K |
|                                             |        | S      | S     |

8.2 Convolutional neural network 129
Lưuý:
• Outputcủaconvolutionallayersẽquahàmnon-linearactivationfunctiontrướckhitrởthành
inputcủaconvolutionallayertiếptheo.
• Tổngsốparametercủalayer:MỗikernelcókíchthướcF*F*Dvàcó1hệsốbias,nêntổng
parametercủa1kernellàF*F*D+1.MàconvolutionallayerápdụngKkernel=>Tổngsố
parametertronglayernàylàK*(F*F*D+1).
8.2.2 Pooling layer
Poolinglayerthườngđượcdùnggiữacácconvolutionallayer,đểgiảmkíchthướcdữliệunhưng
vẫngiữđượccácthuộctínhquantrọng.Việcgiảmkíchthướcdữliệugiúpgiảmcácphéptínhtoán
trongmodel.
Bêncạnhđó,vớiphéppoolingkíchthướcảnhgiảm,dođólớpconvolutionhọcđượccácvùngcó
kíchthướclớnhơn.Vídụnhưảnhkíchthước224*224quapoolingvề112*112thìvùng3*3ởảnh
112*112tươngứngvớivùng6*6ởảnhbanđầu.Vìvậyquacácpoolingthìkíchthướcảnhnhỏđi
vàconvolutionallayersẽhọcđượccácthuộctínhlớnhơn.
Gọi pooling size kích thước K*K. Input của pooling layer có kích thước H*W*D, ta tách ra
làmDmatrậnkíchthướcH*W.Vớimỗimatrận,trênvùngkíchthướcK*Ktrênmatrậntatìm
maximumhoặcaveragecủadữliệurồiviếtvàomatrậnkếtquả.Quytắcvềstridevàpaddingáp
dụngnhưphéptínhconvolutiontrênảnh.
Hình8.8:maxpoolinglayervớisize=(3,3),stride=1,padding=0
Nhưnghầuhếtkhidùngpoolinglayerthìsẽdùngsize=(2,2),stride=2,padding=0.Khiđóoutput
widthvàheightcủadữliệugiảmđimộtnửa,depththìđượcgiữnguyên.

| 130 |     |     | Chương | 8. Convolutional | neural network |
| --- | --- | --- | ------ | ---------------- | -------------- |
Hình8.9:Saupoolinglayer(2*2)[4]
Có2loạipoolinglayerphổbiếnlà:maxpoolingvàaveragepooling.
Hình8.10:Vídụvềpoolinglayer
Trong một số model người ta dùng convolutional layer với stride > 1 để giảm kích thước dữ
liệuthaychopoolinglayer.
| 8.2.3 Fully | connected | layer |     |     |     |
| ----------- | --------- | ----- | --- | --- | --- |
Sau khi ảnh được truyền qua nhiều convolutional layer và pooling layer thì model đã học được
tươngđốicácđặcđiểmcủaảnh(vídụmắt,mũi,khungmặt,...)thìtensorcủaoutputcủalayercuối

8.3 Mạng VGG 16 131
cùng,kíchthướcH*W*D,sẽđượcchuyểnvề1vectorkíchthước(H*W*D,1)
Sauđótadùngcácfullyconnectedlayerđểkếthợpcácđặcđiểmcủaảnhđểrađượcoutputcủa
model.
8.3 Mạng VGG 16
VGG16làmạngconvolutionalneuralnetworkđượcđềxuấtbởiK.SimonyanandA.Zisserman,
UniversityofOxford.ModelsaukhitrainbởimạngVGG16đạtđộchínhxác92.7%top-5testtrong
dữliệuImageNetgồm14triệuhìnhảnhthuộc1000lớpkhácnhau.Giờápdụngkiếnthứcởtrênđể
phântíchmạngVGG16.
Hình 8.11: Kiến trúc VGG16 conv: convolutional layer, pool: pooling layer, fc: fully connected
layer
Phântích:
• Convolutionallayer:kíchthước3*3,padding=1,stride=1.Tạisaokhôngghistride,padding
màvẫnbiết?Vìmặcđịnhsẽlàstride=1vàpaddingđểchooutputcùngwidthvàheightvới
input.
• Pool/2:maxpoolinglayervớisize2*2
• 3*3conv,64:thì64làsốkernelápdụngtronglayerđấy,haydepthcủaoutputcủalayerđấy.
• Càngcácconvolutionallayersauthìkíchthướcwidth,heightcànggiảmnhưngdepthcàng
tăng.

132 Chương 8. Convolutional neural network
• Saukhánhiềuconvolutionallayervàpoolinglayerthìdữliệuđượcflattenvàchovàofully
connectedlayer.
Bàisautôisẽgiớithiệuvềkerasvàhướngdẫndùngkerasđểápdụngconvolutionalneuralvàocác
ứngdụngnhưnhậndiệnsốviết,dựđoángócdichuyểntrongôtôtựlái.
8.4 Visualizing Convolutional Neural Network
Bêncạnhnhữngthứrấtthúvịmàmôhìnhhọcsâumanglại,thứmàthựcsựbêntrongmôhìnhhọc
sâuvẫnđượccoilàmộtchiếchộpđen.Rõràngchúngtaluônmuốngiảimãchiếchộpđenđó,rằng
tạisaomôhìnhlạiphânbiệtđượccácchữsố,haytạisaotìmravịtrícủachúchóbullvàxahơnlà
tạisaomôhìnhlạicóthểchuẩnđoánmộttếbàolàtếbàoungthưhaykhông.Càngứngdụngcác
môhìnhhọcsâuvàođờisống,việcgiảimãchiếchộpđencàngquantrọng.Nódẫnđến2vấnđề
màtacầnbiết:
• Đểhiểumôhìnhhọcsâulàmgì,từđócónhữnggiảiphápcảitiếnmôhình.
• Nhiềubàitoánliênquanđếnpháplýcầnlờigiảithíchhợplýchophươnghướnggiảiquyết
hơnlàchấpnhậnchiếchộpđen
ThậtmaymắnkhimạngCNNcóthểtrựcquanhoámôhìnhlàmnhữnggì.Có3thànhphầnquan
trọngtrongmôhìnhCNNmàtacóthểvisualizeđểhiểumôhìnhCNNthựchiệnviệcgì:
• FeaturesMap
• ConvnetFilters
• ClassOutput
8.4.1 Visualizing Feature Maps
Nhưđãviếtởphầntrên,vớimộtảnhcósốkênhlàC,saukhiđượcđưaquaconvolutionallayervới
Kconvnetfilters,tađượcmộtfeaturemapcóKkênh,vớimỗikênhlàmộtfeaturemapđượctrích
xuấttừmộtconvetfiltertươngứng.
Hình8.12:TensorgồmcácFeatureMaps
Nhưđềcậpởtrên,đầuracủaconvolutionallayerlàmộttensor3Dvớichiềurộng,chiềucaovà
chiềusâulàsốkênh.Nhưvậymỗikênhcủatensorlàmộtkếtquảđộclậptừphéptíchchậptương
ứngvớimỗifiltervàcó2chiềutươngứng.Tacóthểtáchtừngkênhravàxuấtrađượcmộthình
ảnhđạidiệnchokênhđó.Đâychínhlàcáchđểvisualizefeaturemap.
Trong kiến trúc của mạng VGG-16, ta có 5 khối (block) chính, mỗi block có các convolutional
layer.Đểtiệngọitêncáclớp,quyướcblockX-convYvớiXvàYlàthứtựtươngứngcủablockXvà
convlayerY.Vídụvớiconvthứ2trongkhốithứ4cótênlàblock4-conv2.

8.4 Visualizing Convolutional Neural Network 133
Hình8.13:Visualizeblock1-conv1củamạngVGG16
Phầncómàusánghơnđượcgọilàvùngkíchhoạt,nghĩalàvùngđóđãđượcfilterlọcrathứmànó
cầntìm.Nhưhìnhtrên,cóvẻfilternàyđangmuốntríchxuấtraphầnmắtvàmũicủachúmèo.
Mỗi tensor của conv layer gồm nhiều featuer maps khác nhau, hình bên dưới ta thực hiện vi-
sualize8featuremapscủa5blockkhácnhautrongmạngVGG16.
Hình8.14:Visualizemộtsốfeaturemaptừcácblock
Kháthúvịphảikhông.Đểýhơntacóthểđưaravàinhậnxétnhưsau:
• Cáclớpđầutiên(block1-conv1)chủyêugiữlạihầuhếtthôngtincủaảnh.TrongmạngCNN,
cáclớpđầutiênthườnglàtríchxuấtviềncạnhcủaảnh.

134 Chương 8. Convolutional neural network
• Càngđisâu,cáclớpcáckhócóthểnhậnralàhìnhgì.Nhưhìnhởblock2-conv1,tavẫncó
thể nhận ra đó là con mèo. Tuy nhiên đến block thứ 3 thì rất khó đoán được đó là hình gì
vàblockthứ4thìkhôngthểđoánnổi.Lýdolàcàngvềsâu,cácfeaturemapbiểudiễncho
nhữnghìnhtrừutượnghơn.Nhữngthôngtincàngcụthểhơnthìtacàngkhóhìnhdungnólà
gì.Chẳnghạnnhưcáclớpvềsauchỉgiữlạithôngtincủatai,mắthaymũicủamèomàthôi.
• Cácthôngtincàngvềsaucàngthưathớthơn.Điềunàyhợplývìnhữnglớpđầugiữlạicác
viền,cạnhcủaảnh,thứmàbứcảnhnàocũngcó.Tuynhiêncàngđisâu,môhìnhtìmnhững
thứphứctạphơnvídụnhưcáiđuôicủaconmèo-thứmàkhôngphảihìnhnàocũngcó.Vậy
nênđólàlýdotạisaotathấymộtsốhìnhởtrênbịtrống.
8.4.2 Visualizing Convolutional Filters
CáchthứhaiđểbiểudiễnthứmàmạngCNNlàmlàvisualizeconvfilters.Tuynhiêntasẽkhông
trựctiếpvisualizeconvfiltersbởivìnhưđãbiết,cácfiltersthườngcókíchthướcrấtnhỏ(3x3hoặc
5x5).Việcvisualizenókhôngđemlạinhiềuýnghĩanhưbạnthấyởhìnhdướiđấy.
Hình8.15:Visualize3x3filters
Thayvàođó,tasẽthửbiểudiễncácfiltersthôngquamộthìnhđầuvàomàkhiquahàmtíchchập
vớifilterstươngứngđạtđượcgiátrịkíchhoạttrungbìnhcựcđại.Cómộtsốkỹthuậtnângcao,
đượcđềxuấtbởiErhanetal.2009,nhưngtựuchunggồmcácbướccơbảnnhưsau:
• Mộthìnhảnhvớigiátrịcácpixelngẫunhiênvàmộtpre-trainedmodelCNN.
• Tasẽtìmcácgiátrịcủapixelsaochohàmlosslàđểcựcđạitrungbìnhgiátrịkíchhoạtcủa
filterbằngcáchthựchiệngradientascent.
• Lặplạiđếnkhiđạtgiátrịcựcđại
Lưuýrằng,trongphầntrướctavisualizeđầuracủaảnhkhiđãđiquafilter,phầnnàylàvisualize
xemfilterđódùngđểlàmgìbằngcáchtìmmộthìnhkhiếnchofilterđókíchhoạttốiđacácgiátrị
pixel.

8.4 Visualizing Convolutional Neural Network 135
Hình8.16:Visualize2filtersvớimỗilayertươngứng
Càngvềcáclayercuối,hìnhảnhcàngtrôngrõrànghơn:
• Cácfilterđầutiênchủyếudùngđểpháthiệnnhữngcạnh,viền,màusắcvànhữnghìnhdạng
đơngiản.
• Cácfiltervềsaumãhoánhữnghìnhảnhphứctạphơn.Nhưtathấyfilter41ởlayerblock5-
conv3cóvèdùngđểnhậnracácconchim.Khimàrấtnhiềuhìnhconchimvớidángkhác
nhauởđó,nókhiếnchogiátrịtrungbìnhhàmkíchhoạtgầnđếncựcđại.
CóthểthấymôhìnhCNNcũnggiốngconngười.Khicònlàtrẻsơsinh,tatậptrungvàonhững
hìnhđơngiảntrướcrồiquaquátrìnhluyệntậpnhữnghìnhảnhphứctạpdễdàngđượcnhậnrabởi
nãobộconngười.
8.4.3 Visualizing Class Outputs
Giốngnhưcáchmàtavisualizefilter,trongphầnnàytasẽthựchiệnvisualizeởlớpcuốicùnglà
lớpsoftmax.Nhưcáchlàmtrước,tatạorahìnhảnhkhiếnchogiátrịởclassmongmuốnđạtcực
đại.ChẳnghạnnhưyêucầumôhìnhCNNtạorahìnhmàkhiđiquasoftmaxđượcgiátrịởlớp"cái
đèn"đạtcựcđại.Vídụnhưtronghình8.17
Khálàdễhiểukhinhữnghìnhđượclặplạinhiềulầnlàmmôhìnhcảmthấychắcchắnhơn.Keras
cómộtthưviệnriêngdùngchoviệcvisualize,cácbạncóthểthamkhảotạiđây
8.4.4 Visualizing Attention Map
MộtcáchrấttrựcquanđểvisualizemộtmạnngCNNdùngphânloạiảnhlàAttentionMap.Giảsử
tacómạngCNNđểphânloạiảnh,làmthếnàovàtạisaomạngCNNlạiđưaảnhđóvàolớpchó?
LiệucóphảimạngCNNcóchúýhơnvàonhữngpixelliênquanđếnchó?Đểbiếtđiềunàytaxoá
đimộtphầncủaảnh,sauđóđưavàomạngCNNphânloạiảnhđểxemxácsuấtrơivàoclassnàovà
baonhiêu.Khilặplạiđếnhếttoànbộảnh,tacóthểvẽđượcheatmapvớivùngcàngnóngthìxác
suấtmôhìnhdựđoánđúngcàngcao,hayphầnbịcheđiđócàngítquantrọng.Kỹthuậtnàyđược
đềxuấtbởiMatthewZeiler

136 Chương 8. Convolutional neural network
Hình8.17:Nhữnghìnhkhiếnchomỗilớptươngứngđạtgiátrịcựcđại
Hình8.18:Bavídụápdụngkỹthuậtnêutrên,phầnbịcheđidùngmộthìnhvuôngmàuxám(a)và
xemfeaturemapởlayer5chúýđếngì(b&c),cộtthứ4làattentionmap,vídụkhimặtcủacon
chóPombịchethìtỉlệrơivàoclasschóPomgầnnhưbằngkhôngvàmôhìnhCNNdựđoánlà
bóngtennishoặcloàichókhác(e)

8.5 Bài tập 137
8.5 Bài tập
1. Convolutionallayerđểlàmgì?Lạisaomỗilayercầnnhiềukernel?
2. Hệsốcủaconvolutionallayerlàgì?
3. Tựtínhlạisốlượngparameter,outputsizecủaconvolutionallayervớistridevàpaddingtrong
trườnghợptổngquát.
4. HìnhdướilàmôhìnhnhậndiệnchữsốMNIST,K:sốkernel,S:stride,P:padding.Tínhsố
lượngparameterởlayervàoutputtươngứng(Tìma,b,c,d,e,f,g,h,i).
(a)
(b)
5. TạisaocầnflattentrongCNN?
6. TạisaotrongmodelVGG16,ởlayercàngsâuthìwight,heightgiảmnhưngdepthlạităng.
7. Tínhbackpropagationquaconvolutionallayervàpoolinglayer.

9. Giới thiệu keras và bài toán phân loại ảnh
Bàitrướcđãgiớithiệuvềconvolutionalneuralnetwork(CNN)chobàitoánvớiinputlàảnh.Bài
nàysẽgiớithiệuvềthưviệnkerasvàứngdụngkerasđểxâydựngmôhìnhCNNchobàitoánphân
loạiảnh.
9.1 Giới thiệu về keras
BảnchấtcủabàitoánDeeplearning:Bạncódữliệu,bạnmuốnmáytínhhọcđượccácmôhình
(model)từdữliệu,sauđódùngmôhìnhđấyđểdựđoánđượccácdữliệumới.Cácbướccơbản
làmmộtbàitoándeeplearning:
1. Xâydựngbàitoán
2. Chuẩnbịdữliệu(dataset)
3. Xâydựngmodel
4. Địnhnghĩalossfunction
5. Thựchiệnbackpropagationvàápdụnggradientdescentđểtìmcácparametergồmweightvà
biasđểtốiưulossfunction.
6. Dựđoándữliệumớibằngmodelvớicáchệsốtìmđượcởtrên
Bước xây dựng model thì áp dụng các kiến thức được trình bày trong bài neural network và
convolutionalneuralnetworktacóthểxâydựngmodelhoànchỉnhtừđầubằngpython.Tuynhiên
bướcbackpropagationtrởnênphứctạphơnrấtrấtnhiều.Khóđểimplementvàtốiưuđượctốcđộ
tínhtoán.Đấylàlýdocácframeworkvềdeeplearningrađờivớicácđặcđiểm:
• Ngườidùngchỉcầnđịnhnghĩamodelvàlossfunction,frameworksẽlophầnbackpropagation.
• Việcđịnhnghĩalayer,activationfunction,lossfunctionđơngiảnhơnchongườidùng.Ví
dụđểthêmlayertrongneuralnetworkchỉcầnbáolàlayercóbaonhiêunodevàdùnghàm
activationgì.

140 Chương 9. Giới thiệu keras và bài toán phân loại ảnh
Hình9.1:Cácdeeplearningframeworkphổbiến[5]
Cóthểthấytensorflowlàframeworkphổbiếnnhấttuynhiêntensorflowkhákhósửdụngchongười
mớibắtđầu.Nêntôisẽgiớithiệuvềkeras:dễsửdụng,thânthiệnvớingườidùngnhưngđủtốtđể
làmcácbàitoánvềdeeplearning.
Keras là một framework mã nguồn mở cho deep learning được viết bằng Python. Nó có thể
chạytrênnềncủacácdeeplearningframeworkkhácnhư:tensorflow,theano,CNTK.VớicácAPI
bậccao,dễsửdụng,dễmởrộng,kerasgiúpngườidùngxâydựngcácdeeplearningmodelmột
cáchđơngiản.
9.2 MNIST Dataset
9.2.1 Xây dựng bài toán
Bạncóảnhxámkíchthước28*28củachữsốtừ1đến9vàbạnmuốndựđoánsốđấylàsốmấy.Ví
dụ:
9.2.2 Chuẩn bị dữ liệu
MNISTlàbộcơsởdữliệuvềchữsốviếttay,baogồm2tậpcon:trainingsetgồm60.000ảnhcác
chữsốviếttayvàtestsetgồm10.000ảnhcácchữsố.
Training set, test set là gì? Mục đích cuối cùng của machine learning không phải là predict
tốtvớidữliệumìnhđangcómàlàđểpredicttốtcácdữliệumớikhiđivàothựctế,vậynênmình
mong muốn model học được tổng quan hóa dữ liệu (generalization) thay vì chỉ nhớ các dữ liệu
trongdataset.Đểđánhgiáxemmodelcóhọckhônghaychỉnhớcũngnhưkhidùngngoàithựctế
thìperformancesẽthếnào,ngườitachiadatasetlàm3tậptraningset,validationsetvàtestset.
Mình sẽ cho model học trên tập training set và đánh giá model trên tập validation set. Nếu

9.2 MNIST Dataset 141
Hình9.2:DữliệuđầutiêntrongMNISTdataset.
Hình9.3:Chiacáctậpdữliệu
cónhiềuhơn1môhình(vídụVGG16,VGG19,...)thìmôhìnhnàochoperformancetốthơntrên
tậpvalidationsetsẽđượcchọn.Vàcuốicùngmodeltốtnhấtsẽđượcđánhgiátrêntậptestsetlàm
hiệusuấtcủamodelkhidùngthựctế.Nhậnthấylàtậptestsetkhôngđượcdùngtrongcảquátrình
trainingchỉđếncuốidùngđểđánhgiá.
Giả sử bạn đang luyện thi đại học và bạn có 10 bộ đề để luyện thi. Nếu bạn học và chữa cả
10đềmộtcáchchitiếtthìbạnsẽkhôngthểướclượngđượcđiểmthicủabạnkhoảngbaonhiêu,
dẫnđếnbạnkhôngchọnđượctrườngphùhợp.Thếlàbạnnghĩramộtgiảipháptốthơn,trong10
đềđấychỉlấy8đềhọcvàchữachitiếtthôicònđể2đềlạicoinhưlàđềthithật.Nhưvậybạncó
thểướclượngđiểmthicủamìnhbằngcáchđánhgiáđiểmở2đềđấy.
Trongvídụtrênthì:
• 8đềônluyệnđượcgọilàtrainingset,cóthểhiểulàdữliệudùngđểdạychomodelhọc.
• 2đềđểrànhgọilàvalidationset,làđểđánhgiáxemmodelhiệntạicótốtkhông,thường
đượcdùngđểchỉnhcácthamsốcủamodel.
• đềthiđạihọcthậtlàtestset,làđểđánhgiáxemmodelhoạtđộngvớidữliệuthựctếcótốt
không.
NhưvậyMNISTdatasetcó60.000dữliệuởtrainingsetởtrongMNIST,tasẽchiara50.000dữ
liệuchotrainingsetvà10.000dữliệuchovalidationset.Vẫngiữnguyên10.000dữliệucủatestset.

142 Chương 9. Giới thiệu keras và bài toán phân loại ảnh
9.2.3 Xây dựng model
Vìinputcủamodellàảnhnênnghĩngayđếnconvolutionalneuralnetwork(CNN).
MôhìnhchungbàitoánCNN:Inputimage->Convolutionallayer(Conv)+Poolinglayer(Pool)->
Fullyconnectedlayer(FC)->Output.
Hình9.4:Modelchobàitoán
Inputcủamodellàảnhxámkíchthước28*28.
Softmaxfunction
Giốngnhưbàilogisticregression,thayvìchỉmuốnkếtquảlàảnhlàsốmấy,tamuốndựđoánphần
trămcủaảnhlàsốnào.Vídụ:90%ảnhlàsố5,1%ảnhlàsố1,...
Nhắclạibàineuralnetwork,ởmỗilayersẽthựchiện2bước:tínhtổnglinearcácnodeởlayertrước
vàthựchiệnactivationfunction(vídụsigmoidfunction,softmaxfunction).Dosaubướctínhtổng
linearchoracácgiátrịthựcnêncầndùngsoftmaxfunctiondùngđểchuyểnđổigiátrịthựctrong
cácnodeởoutputlayersanggiátrịphầntrăm.
Vì mỗi ảnh sẽ thuộc 1 class từ 0 đến 9, nên tất cả sẽ có 10 class. Nên output layer sẽ có 10
nodeđểtươngứngvớiphầntrămảnhlàsố0,1,..,9.Vídụ:a làxácsuấtảnhlàsố5.(Sựkhácbiệt
6
chỉsốdocácsốbắtđầutừ0trongkhichỉsốcủanodetronglayerbắtđầutừ1)

9.2 MNIST Dataset 143
Hình9.5:Softmaxfunction
ezk
Tổngquátsauhàmactivation:a = .
k ∑10 ezi
i=1
Nhậnxét:
10
• ∑a =1
i
i=1
• 0<a <1
i
Dođótacóthểcoia làxácsuấtảnhlàsố(i-1).
i
Với các bài toán classification (phân loại) thì nếu có 2 lớp thì hàm activation ở output layer
là hàm sigmoid và hàm loss function là binary_crossentropy, còn nhiều hơn 2 lớp thì hàm
activationởouputlayerlàhàmsoftmaxvớilossfunctionlàhàmcategorical_crossentropy
=>Outputlayercó10nodesvàactivationlàsoftmaxfunction.
9.2.4 Loss function
Đểđịnhnghĩalossfunction,trướchếttadùngone-hotencodingchuyểnđổilabelcủaảnhtừgiátrị
sốsangvectorcùngkíchthướcvớioutputcủamodel.Vídụ:

144 Chương 9. Giới thiệu keras và bài toán phân loại ảnh
Đểýlàlabelcủadatalàsốilàvectorvkíchthước10*1vớiv =1vàcácgiátrịkhácbằng0.So
i+1
vớiquyướcvềphầntrămởtrênthìone-hotencodingcóýnghĩalàtachắcchắn100%ảnhnàylàsố5.
Giờtacógiátrịthật(label)dạngone-hotencodinggiátrịdựđoánởoutputlayersauhàmsoftmax
functioncùngkíchthước10*1.Tacầnđịnhnghĩahàmlossfunctionđểđánhgiáđộtốtcủamodel.
Mongmuốnlàa gần1còncácgiátrịakhácgần0vìnhưthếnghĩalàmodeldựđoánđúngđược
6
ảnhđầuvàolàảnhsố5.Tađịnhnghĩalossfunction:
10
L=−∑y ∗log(yˆ)
i i
i=1

| 9.3 Python | code |     |     |     |     |     | 145 |
| ---------- | ---- | --- | --- | --- | --- | --- | --- |
ThửđánhgiáhàmL.Giảsửảnhlàsố5thìL=−log(yˆ).
6
Nhậnxét:
• HàmLgiảmdầntừ0đến1
• Khimodeldựđoányˆ gần1,tứcgiátrịdựđoángầnvớigiátrịthậty thìLnhỏ,xấpxỉ0
|     |     |     | 6   |     |     | 6   |     |
| --- | --- | --- | --- | --- | --- | --- | --- |
• Khimodeldựđoányˆ gần0,tứcgiátrịdựđoánngượclạigiátrịthậty thìLrấtlớn
|     |     |     | 6   |     |     | 6   |     |
| --- | --- | --- | --- | --- | --- | --- | --- |
=>HàmLnhỏkhigiátrịmodeldựđoángầnvớigiátrịthậtvàrấtlớnkhimodeldựđoánsai,hay
nóicáchkhácLcàngnhỏthìmodeldựđoáncànggầnvớigiátrịthật.=>Bàitoántìmmodeltrở
thànhtìmgiátrịnhỏnhấtcủaL.
Hàmlossfunctionđịnhnghĩanhưtrêntrongkerasgọilà"categorical_crossentropy"
| 9.3 Python          | code              |                         |            |              |                      |         |     |
| ------------------- | ----------------- | ----------------------- | ---------- | ------------ | -------------------- | ------- | --- |
| @author:            | DELL              |                         |            |              |                      |         |     |
| # 1. Thêm           | các thư           | viện                    | cần        | thiết        |                      |         |     |
| import              | numpy as          | np                      |            |              |                      |         |     |
| import              | matplotlib.pyplot |                         | as         | plt          |                      |         |     |
| from keras.models   |                   | import                  | Sequential |              |                      |         |     |
| from keras.layers   |                   | import                  | Dense,     | Dropout,     | Activation,          | Flatten |     |
| from keras.layers   |                   | import                  | Conv2D,    | MaxPooling2D |                      |         |     |
| from keras.utils    |                   | import                  | np_utils   |              |                      |         |     |
| from keras.datasets |                   |                         | import     | mnist        |                      |         |     |
| # 2. Load           | dữ liệu           | MNIST                   |            |              |                      |         |     |
| (X_train,           | y_train),         |                         | (X_test,   | y_test)      | = mnist.load_data()  |         |     |
| X_val,              | y_val =           | X_train[50000:60000,:], |            |              | y_train[50000:60000] |         |     |
| X_train,            | y_train           | = X_train[:50000,:],    |            |              | y_train[:50000]      |         |     |

| 146 |     | Chương | 9.  | Giới thiệu | keras và bài | toán phân | loại ảnh |
| --- | --- | ------ | --- | ---------- | ------------ | --------- | -------- |
print(X_train.shape)
# 3. Reshape lại dữ liệu cho đúng kích thước mà keras yêu cầu
| X_train   | = X_train.reshape(X_train.shape[0], |         |             |               | 28, 28, 1) |     |     |
| --------- | ----------------------------------- | ------- | ----------- | ------------- | ---------- | --- | --- |
| X_val     | = X_val.reshape(X_val.shape[0],     |         |             | 28,           | 28, 1)     |     |     |
| X_test    | = X_test.reshape(X_test.shape[0],   |         |             |               | 28, 28, 1) |     |     |
| # 4. One  | hot encoding                        | label   | (Y)         |               |            |     |     |
| Y_train   | = np_utils.to_categorical(y_train,  |         |             |               | 10)        |     |     |
| Y_val     | = np_utils.to_categorical(y_val,    |         |             | 10)           |            |     |     |
| Y_test    | = np_utils.to_categorical(y_test,   |         |             |               | 10)        |     |     |
| print('Dữ |                                     | ',      |             |               |            |     |     |
|           | liệu y ban                          | đầu     | y_train[0]) |               |            |     |     |
| print('Dữ | liệu y sau                          | one-hot | encoding    | ',Y_train[0]) |            |     |     |
| # 5. Định | nghĩa model                         |         |             |               |            |     |     |
| model     | = Sequential()                      |         |             |               |            |     |     |
# Thêm Convolutional layer với 32 kernel, kích thước kernel 3*3
# dùng hàm sigmoid làm activation và chỉ rõ input_shape cho layer đầu tiên
model.add(Conv2D(32, (3, 3), activation='sigmoid', input_shape=(28,28,1)))
| # Thêm               | Convolutional | layer   |                        |     |     |     |     |
| -------------------- | ------------- | ------- | ---------------------- | --- | --- | --- | --- |
| model.add(Conv2D(32, |               | (3, 3), | activation='sigmoid')) |     |     |     |     |
| # Thêm               | Max pooling   | layer   |                        |     |     |     |     |
model.add(MaxPooling2D(pool_size=(2,2)))
| # Flatten | layer chuyển | từ tensor | sang | vector |     |     |     |
| --------- | ------------ | --------- | ---- | ------ | --- | --- | --- |
model.add(Flatten())
# Thêm Fully Connected layer với 128 nodes và dùng hàm sigmoid
activation='sigmoid'))
model.add(Dense(128,
# Output layer với 10 node và dùng softmax function để chuyển sang xác suất.
activation='softmax'))
model.add(Dense(10,
# 6. Compile model, chỉ rõ hàm loss_function nào được sử dụng, phương thức
| # đùng | để tối ưu hàm | loss function. |     |     |     |     |     |
| ------ | ------------- | -------------- | --- | --- | --- | --- | --- |
model.compile(loss='categorical_crossentropy',
optimizer='adam',
metrics=['accuracy'])
| # 7. Thực | hiện train | model với | data |     |     |     |     |
| --------- | ---------- | --------- | ---- | --- | --- | --- | --- |
H = model.fit(X_train, Y_train, validation_data=(X_val, Y_val),
|     | batch_size=32, | epochs=10, |     | verbose=1) |     |     |     |
| --- | -------------- | ---------- | --- | ---------- | --- | --- | --- |
# 8. Vẽ đồ thị loss, accuracy của training set và validation set
fig = plt.figure()
| numOfEpoch | = 10 |     |     |     |     |     |     |
| ---------- | ---- | --- | --- | --- | --- | --- | --- |

|     | 9.4                   | Ứng | dụng | của | việc phân    | loại | ảnh |                    |     |                 | 147    |     |
| --- | --------------------- | --- | ---- | --- | ------------ | ---- | --- | ------------------ | --- | --------------- | ------ | --- |
|     |                       |     |      |     |              |      |     | H.history['loss'], |     | label='training | loss') |     |
|     | plt.plot(np.arange(0, |     |      |     | numOfEpoch), |      |     |                    |     |                 |        |     |
plt.plot(np.arange(0, numOfEpoch), H.history['val_loss'], label='validation loss')
plt.plot(np.arange(0, numOfEpoch), H.history['acc'], label='accuracy')
|     |                       |     |     |     |              |        |     | H.history['val_acc'], |     | label='validation |     | accuracy') |
| --- | --------------------- | --- | --- | --- | ------------ | ------ | --- | --------------------- | --- | ----------------- | --- | ---------- |
|     | plt.plot(np.arange(0, |     |     |     | numOfEpoch), |        |     |                       |     |                   |     |            |
|     | plt.title('Accuracy   |     |     |     |              | Loss') |     |                       |     |                   |     |            |
and
plt.xlabel('Epoch')
plt.ylabel('Loss|Accuracy')
plt.legend()
|     | #     | 9. Đánh | giá                    | model | với | dữ liệu | test    | set        |     |     |     |     |
| --- | ----- | ------- | ---------------------- | ----- | --- | ------- | ------- | ---------- | --- | --- | --- | --- |
|     | score | =       | model.evaluate(X_test, |       |     |         | Y_test, | verbose=0) |     |     |     |     |
print(score)
|     | #   | 10. Dự | đoán | ảnh |     |     |     |     |     |     |     |     |
| --- | --- | ------ | ---- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
cmap='gray')
plt.imshow(X_test[0].reshape(28,28),
|     | y_predict  |      | =   | model.predict(X_test[0].reshape(1,28,28,1)) |       |                       |     |     |     |     |     |     |
| --- | ---------- | ---- | --- | ------------------------------------------- | ----- | --------------------- | --- | --- | --- | --- | --- | --- |
|     | print('Giá |      |     |                                             |       | ',                    |     |     |     |     |     |     |
|     |            |      | trị | dự                                          | đoán: | np.argmax(y_predict)) |     |     |     |     |     |     |
| 9.4 | Ứng        | dụng | của | việc                                        | phân  | loại                  | ảnh |     |     |     |     |     |
• ChuẩnđoánảnhX-raycủabệnhnhâncóbịungthưhaykhông
• Phânloại,nhậndiệnđượccácchữ,sốviếttay=>tựđộngđọcđượcbiểnsốxe,vănbản.
• Phânloạiđượccácbiểnbáogiaothông=>hỗtrợchoôtôtựlái
| 9.5 | Bài | tập |     |     |     |     |     |     |     |     |     |     |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
1. Tạisaocầndùngsoftmaxactivationởlayercuốicùng?
2. (a) ThiếtkếvàtrainingmodelCNNphânloạichó,mèo,nguồndữliệuhttps://www.kaggle.com/c/dogs-
vs-cats/data
(b) Thayđổilearningrate,epoch,batchsizexemaccuracythayđổithếnào?Thửgiảithích
tạisao?
(c) Thayđổimodelbằngcáchthêmlầnlượtcáclayerpooling,dropout,batchnormalization,
activationfunctionvàthayđổikernelsizebằng(5x5),(7x7)xemsốlượngparameter,
accuracythayđổithếnào?Thửgiảithíchtạisao?
3. Xây dựng model CNN cho bài toán phân loại ảnh với dữ liệu CIFAR10 dataset bao gồm
50,000trainingsetvà10.000testsetảnhmàukíchthước32x32cho10thểloạikhácnhau
(máybay,ôtô,thuyền,chim,chó,mèo,ngựa,...).
|     |     |     | # Load    | dữ             | liệu      | cifar10 |          |         |                       |     |     |     |
| --- | --- | --- | --------- | -------------- | --------- | ------- | -------- | ------- | --------------------- | --- | --- | --- |
|     |     |     | from      | keras.datasets |           |         | import   | cifar10 |                       |     |     |     |
|     |     |     | (x_train, |                | y_train), |         | (x_test, | y_test) | = cifar10.load_data() |     |     |     |

|     | 10. Ứng | dụng | CNN | cho | ô tô tự | lái |
| --- | ------- | ---- | --- | --- | ------- | --- |
Bàitrướcđãgiớithiệuvềthưviệnkerasvàdùngkerasđểxâydựngmôhìnhconvolutionalneural
network(CNN)chobàitoánphânloạiảnh.BàinàysẽdùngmôhìnhCNNđểdựđoáncácgiátrị
thựcvàápdụngchobàitoánôtôtựlái.
| 10.1 Giới | thiệu mô | phỏng | ô tô tự lái |     |     |     |
| --------- | -------- | ----- | ----------- | --- | --- | --- |
ỨngdụngmôphỏngôtôtựláilàphầnmềmmãnguồnmởđượcpháttriểnbởiUdacity,đượcviết
bằngUnity(côngcụdùngđểpháttriểngame).

| 150 | Chương | 10. Ứng dụng | CNN cho | ô tô tự lái |
| --- | ------ | ------------ | ------- | ----------- |
Mọingườitảiphầnmềmởđây.Kéoxuốngdướivàchọnhệđiềuhànhtươngứng.
Saukhitảivề,giảinénthìbạncóthểchạyđượcluônnhưtrênwindowthìbạnsẽthấyfile.exe

| 10.1 Giới | thiệu mô phỏng | ô tô tự lái | 151 |
| --------- | -------------- | ----------- | --- |
Hình10.1:Chọnkíchthước,cấuhình(máykhỏethìđểnéthơnkhôngthìcứđểFastest)
SauđóbạnchọnPlay!
Bạnsẽthấycó2chếđộ:trainingmode(sẽchodữliệuvềôtôtựláiđểtrainmôhình)vàautonomous
mode(saukhihọcđượcmôhìnhrồithìđâylàphầnôtôtựlái).

| 152 |     |     | Chương | 10. Ứng dụng | CNN cho | ô tô tự lái |
| --- | --- | --- | ------ | ------------ | ------- | ----------- |
Ởôtôcógắn3cameras(trái,giữa,phải)
Ôtôcóthểdichuyểnsangbêntrái(←),sangbênphải(→),tăngtốc(↑),giảmtốc(↓)
Trong phần training mode, ở mỗi vị trí ô tô di chuyển thì sẽ cho ta các dữ liệu: ảnh ở 3 cam-
era,gócláicủavôlăng,tốcđộxe,độgiảmtốc(throttle)vàphanh(brake)
| 10.2 Bài   | toán ô   | tô tự lái |     |     |     |     |
| ---------- | -------- | --------- | --- | --- | --- | --- |
| 10.2.1 Xây | dựng bài | toán      |     |     |     |     |
Bạnmuốndựđoángócláicủavôlăngbằngảnhởcameratrênôtô.Vìinputlàảnhnênnghĩngay
đếnviệcdùngCNN.
Dữliệutrainingsetsẽđượclấytừtrainingmodecủaphầnmềmmôphỏng.
| 10.2.2 Chuẩn | bị dữ | liệu |     |     |     |     |
| ------------ | ----- | ---- | --- | --- | --- | --- |
Saukhibạnchọntrainingmodethìhãylàmquenvớiviệcdichuyểncủaôtôbằngcácphímmũi
tên.Đếnkhibạnláimượtrồithìchọnnútrecord.Chọnfolderbạnmuốnlưudữliệuvàchọnselect.
Bạnláixekhoảng10phútsẽrakhoảng18000ảnh(6000ảnhtừmỗicamera).
Bạncũngthấyfiledriving_log.csvđểmôtảdữliệu
đườngdẫnảnhcameragiữa ảnhcameratrái ảnhcameraphải góclái độgiảmtốc phanh tốcđộ
| 10.2.3 Tiền | xử lý dữ | liệu (Preprocessing) |     |     |     |     |
| ----------- | -------- | -------------------- | --- | --- | --- | --- |
Ảnhmàutừcameraởôtôcókíchthước320*160
Đểtănglượngảnhchoviệctraining,vớicácảnhởcameragiữatadùnggócláinhưtrongfilecsv.
Tuynhiênvớiảnhcameratráitatănggócláilên0.2vàảnhcameraphảitagiảmgócláiđi0.2.
Thêmvàođótacóthểlậtngượcảnhlạivàđổidấugócláicủavôlăng.

10.2 Bài toán ô tô tự lái 153
Tiếp,tacóthểdịchchuyểnảnhhoặcthêmđộsángtốichoảnhvàgiữnguyêngóclái
Hình10.2:Thêmsáng
Hình10.3:Thêmtối
Hình10.4:Dịchchuyển
Quá trình thêm ảnh như trên gọi là data augmentation để tránh overfitting, hiểu đơn giản là khi
luyệnthithayvìchỉluyệnkĩ10đềthìlênmạngtảithêm100đềnữađểlàmvàchữachitiếtnhưvậy
khithiđạihọcthậtđiểmcóthểsẽtốthơnvìlàmnhiềuđềvàgặpnhiềudạngbàihơn.

154 Chương 10. Ứng dụng CNN cho ô tô tự lái
Phần mũi xe ô tô và bầu trời thì không liên quan đến việc dự đoán góc lái vô lăng nên ta sẽ
cắtbỏđi.
DodùngCNN,cácảnhinputcầncùngkíchthướcnênsẽreshapeảnhthànhkíchthước66*200.
10.2.4 Xây dựng model
Hình10.5:Modelcủabàitoán[6]

| 10.3 Python |     | code |     |     |     |     |     |     | 155 |
| ----------- | --- | ---- | --- | --- | --- | --- | --- | --- | --- |
Inputlayer:Ảnhmàukíchthước66*200
Outputlayer:1nodedựđoángócláicủavôlăng
10.2.5 Loss function
Vìgiátrịdựđoánlàgiátrịthựcnêntasẽdùngmeansquareerrorgiốngnhưtrongbài1khidự
đoángiánhà.
| 10.3 Python                  | code              |       |        |                 |     |                  |     |     |     |
| ---------------------------- | ----------------- | ----- | ------ | --------------- | --- | ---------------- | --- | --- | --- |
| # -*-                        | coding:           | utf-8 | -*-    |                 |     |                  |     |     |     |
| import                       | pandas            | as    | pd     |                 |     |                  |     |     |     |
| import                       | numpy             | as np |        |                 |     |                  |     |     |     |
| import                       | os                |       |        |                 |     |                  |     |     |     |
| import                       | matplotlib.pyplot |       |        | as plt          |     |                  |     |     |     |
| from sklearn.model_selection |                   |       |        | import          |     | train_test_split |     |     |     |
| from keras.models            |                   |       | import | Sequential      |     |                  |     |     |     |
| from keras.optimizers        |                   |       | import | Adam            |     |                  |     |     |     |
| from keras.callbacks         |                   |       | import | ModelCheckpoint |     |                  |     |     |     |
from keras.layers import Lambda, Conv2D, Dropout, Dense, Flatten
| from keras.regularizers |        |                 |              | import | l2              |       |     |     |     |
| ----------------------- | ------ | --------------- | ------------ | ------ | --------------- | ----- | --- | --- | --- |
| from utils              |        | import          | INPUT_SHAPE, |        | batch_generator |       |     |     |     |
| # Thư                   | mục để | dữ liệu         |              |        |                 |       |     |     |     |
| data_dir                | =      | 'dataset'       |              |        |                 |       |     |     |     |
| # Đọc                   | file   | driving_log.csv |              | với    | các cột         | tương | ứng |     |     |
data_df = pd.read_csv(os.path.join(os.getcwd(), data_dir, 'driving_log.csv'), \
names=['center', 'left', 'right', 'steering', 'throttle', 'reverse', 'speed'])
| # Lấy                  | đường   | dẫn đến | ảnh     | ở camera | giữa,            | trái, | phải |     |     |
| ---------------------- | ------- | ------- | ------- | -------- | ---------------- | ----- | ---- | --- | --- |
| X = data_df[['center', |         |         | 'left', |          | 'right']].values |       |      |     |     |
| # Lấy                  | góc lái | của     | ô tô    |          |                  |       |      |     |     |
data_df['steering'].values
y =
| # Vẽ histogram |     | dữ  | liệu |     |     |     |     |     |     |
| -------------- | --- | --- | ---- | --- | --- | --- | --- | --- | --- |
plt.hist(y)
| # Loại        | bỏ và | chỉ                                    | lấy 1000 | dữ liệu | có  | góc lái | ở 0 |     |     |
| ------------- | ----- | -------------------------------------- | -------- | ------- | --- | ------- | --- | --- | --- |
| pos_zero      | =     | np.array(np.where(y==0)).reshape(-1,   |          |         |     |         | 1)  |     |     |
| pos_none_zero |       | = np.array(np.where(y!=0)).reshape(-1, |          |         |     |         |     | 1)  |     |
np.random.shuffle(pos_zero)
| pos_zero     | =   | pos_zero[:1000]        |     |     |     |                 |     |     |     |
| ------------ | --- | ---------------------- | --- | --- | --- | --------------- | --- | --- | --- |
| pos_combined |     | = np.vstack((pos_zero, |     |     |     | pos_none_zero)) |     |     |     |
| pos_combined |     | = list(pos_combined)   |     |     |     |                 |     |     |     |

| 156 |     |     | Chương | 10. Ứng dụng | CNN cho | ô tô tự lái |
| --- | --- | --- | ------ | ------------ | ------- | ----------- |
y = y[pos_combined].reshape(len(pos_combined))
| X = X[pos_combined, |         | :].reshape((len(pos_combined), |     | 3)) |     |     |
| ------------------- | ------- | ------------------------------ | --- | --- | --- | --- |
| # After             | process |                                |     |     |     |     |
plt.hist(y)
| # Chia | ra traing | set và validation | set |     |     |     |
| ------ | --------- | ----------------- | --- | --- | --- | --- |
X_train, X_valid, y_train, y_valid = train_test_split(X, y, test_size=0.2, \
random_state=0)
| # Xây dựng | model        |     |     |     |     |     |
| ---------- | ------------ | --- | --- | --- | --- | --- |
| model =    | Sequential() |     |     |     |     |     |
model.add(Lambda(lambda x: x/127.5-1.0, input_shape=INPUT_SHAPE))
activation='elu',
| model.add(Conv2D(24, |     | 5, 5, |     | subsample=(2, | 2))) |     |
| -------------------- | --- | ----- | --- | ------------- | ---- | --- |
activation='elu',
| model.add(Conv2D(36, |     | 5, 5, |     | subsample=(2, | 2))) |     |
| -------------------- | --- | ----- | --- | ------------- | ---- | --- |
model.add(Conv2D(48, 5, 5, activation='elu', subsample=(2, 2)))
| model.add(Conv2D(64, |     | 3, 3, activation='elu')) |     |     |     |     |
| -------------------- | --- | ------------------------ | --- | --- | --- | --- |
activation='elu'))
| model.add(Conv2D(64, |     | 3, 3, |     |     |     |     |
| -------------------- | --- | ----- | --- | --- | --- | --- |
model.add(Dropout(0.5))
model.add(Flatten())
activation='elu'))
model.add(Dense(100,
model.add(Dropout(0.5))
| model.add(Dense(50, |     | activation='elu')) |     |     |     |     |
| ------------------- | --- | ------------------ | --- | --- | --- | --- |
| model.add(Dense(10, |     | activation='elu')) |     |     |     |     |
model.add(Dense(1))
model.summary()
| nb_epoch          | = 10   |        |     |     |     |     |
| ----------------- | ------ | ------ | --- | --- | --- | --- |
| samples_per_epoch |        | = 1000 |     |     |     |     |
| batch_size        | = 32   |        |     |     |     |     |
| save_best_only    | =      | True   |     |     |     |     |
| learning_rate     | = 1e-4 |        |     |     |     |     |
# Checkpoint này để nói cho model lưu lại model nếu validation loss thấp nhất
ModelCheckpoint('models/model-{epoch:03d}.h5',
| checkpoint | =   |     |     |     |     |     |
| ---------- | --- | --- | --- | --- | --- | --- |
monitor='val_loss',
verbose=0,
save_best_only=save_best_only,
mode='auto')
| # Dùng | mean_squrared_error | làm loss | function |     |     |     |
| ------ | ------------------- | -------- | -------- | --- | --- | --- |
model.compile(loss='mean_squared_error',
optimizer=Adam(lr=learning_rate))
| # Train | model |     |     |     |     |     |
| ------- | ----- | --- | --- | --- | --- | --- |
H = model.fit_generator(batch_generator(data_dir, X_train, y_train, batch_size, True),
|     |     | steps_per_epoch    | = samples_per_epoch, |     |     |     |
| --- | --- | ------------------ | -------------------- | --- | --- | --- |
|     |     | epochs = nb_epoch, |                      |     |     |     |
max_q_size=1,
validation_data=batch_generator(data_dir, X_valid, y_valid, \

|     | 10.4 | Áp dụng | model | cho         | ô tô tự | lái     |     |     |     | 157 |
| --- | ---- | ------- | ----- | ----------- | ------- | ------- | --- | --- | --- | --- |
|     |      |         |       | batch_size, |         | False), |     |     |     |     |
nb_val_samples=len(X_valid),
callbacks=[checkpoint],
verbose=1)
| 10.4 | Áp dụng | model |     | cho | ô tô tự lái |     |     |     |     |     |
| ---- | ------- | ----- | --- | --- | ----------- | --- | --- | --- | --- | --- |
Khitabậtchếđộautonomousmodetrongphầnmềmmôphỏng,tasẽdùngsocketđểlấyđượcdữ
liệutừcameragiữacủaôtôsauđódùngmodelđểdựđoángóclại.Cuốicùngtasẽchuyểnlạidữ
liệuvềgóclái,tốcđộlạichophầnmềmđểôtôdichuyển.
Codecụthểtrongfiledrive.pytronggithubnhưngđâylànhữngphầnquantrọngnhất
|     | # Load | model | mà  | ta đã | train được | từ  | bước | trước |     |     |
| --- | ------ | ----- | --- | ----- | ---------- | --- | ---- | ----- | --- | --- |
load_model('model.h5')
|     | model          | =                                                      |      |                                 |      |     |     |     |     |     |
| --- | -------------- | ------------------------------------------------------ | ---- | ------------------------------- | ---- | --- | --- | --- | --- | --- |
|     | # Góc          | lái                                                    | hiện | tại của                         | ô tô |     |     |     |     |     |
|     | steering_angle |                                                        |      | = float(data["steering_angle"]) |      |     |     |     |     |     |
|     | # Tốc          | độ hiện                                                | tại  | của                             | ô tô |     |     |     |     |     |
|     | speed          | = float(data["speed"])                                 |      |                                 |      |     |     |     |     |     |
|     | # Ảnh          | từ camera                                              |      | giữa                            |      |     |     |     |     |     |
|     | image          | = Image.open(BytesIO(base64.b64decode(data["image"]))) |      |                                 |      |     |     |     |     |     |
try:
|     | #     | Tiền | xử lý                     | ảnh, | cắt, reshape |     |     |     |     |     |
| --- | ----- | ---- | ------------------------- | ---- | ------------ | --- | --- | --- | --- | --- |
|     | image |      | = np.asarray(image)       |      |              |     |     |     |     |     |
|     | image |      | = utils.preprocess(image) |      |              |     |     |     |     |     |
|     | image |      | = np.array([image])       |      |              |     |     |     |     |     |
print('*****************************************************')
|     | steering_angle |             |             | =            | float(model.predict(image, |        |     | batch_size=1)) |     |     |
| --- | -------------- | ----------- | ----------- | ------------ | -------------------------- | ------ | --- | -------------- | --- | --- |
|     | #              | Tốc         | độ ta       | để trong     | khoảng                     | từ 10  | đến | 25             |     |     |
|     | global         |             | speed_limit |              |                            |        |     |                |     |     |
|     | if             | speed       | >           | speed_limit: |                            |        |     |                |     |     |
|     |                | speed_limit |             | =            | MIN_SPEED                  | # giảm | tốc | độ             |     |     |
else:
|     |           | speed_limit |     | =                          | MAX_SPEED         |     |     |                        |         |     |
| --- | --------- | ----------- | --- | -------------------------- | ----------------- | --- | --- | ---------------------- | ------- | --- |
|     | throttle  |             | =   | 1.0 -                      | steering_angle**2 |     | -   | (speed/speed_limit)**2 |         |     |
|     | print('{} |             | {}  | {}'.format(steering_angle, |                   |     |     | throttle,              | speed)) |     |
# Gửi lại dữ liệu về góc lái, tốc độ cho phần mềm để ô tô tự lái
|     | send_control(steering_angle, |     |     |     |     | throttle) |     |     |     |     |
| --- | ---------------------------- | --- | --- | --- | --- | --------- | --- | --- | --- | --- |
Đầutiêncácbạnmởphầnmềmchọnautonomousmode,ôtôsẽđứngyên.Sauđómởcommand
linechạypythondrive.pymodel.h5vàôtôsẽbắtđầutựlái.model.h5làtênmodelmàbạnđãlưuở
bướctrên.
| 10.5 | Bài tập |     |     |     |     |     |     |     |     |     |
| ---- | ------- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
1. Modelđượcxâydựngchỉdựatrêngócláihãymởrộngmodelđểcóthểdựđoáncảcácthông
sốkhácnhưgóclái,tốcđộ...

V
| Deep |     | Learning |     | Tips |
| ---- | --- | -------- | --- | ---- |
11
|     | Transfer | learning | và data | augmentation |
| --- | -------- | -------- | ------- | ------------ |
161
| 11.1 | Transferlearning |     |     |     |
| ---- | ---------------- | --- | --- | --- |
| 11.2 | Dataaugmentation |     |     |     |
| 11.3 | Bàitập           |     |     |     |
12
|     | Các kỹ | thuật cơ | bản trong | deep learning |
| --- | ------ | -------- | --------- | ------------- |
177
| 12.1 | Vectorization             |     |     |     |
| ---- | ------------------------- | --- | --- | --- |
| 12.2 | Mini-batchgradientdescent |     |     |     |
| 12.3 | Biasvàvariance            |     |     |     |
| 12.4 | Dropout                   |     |     |     |
| 12.5 | Activationfunction        |     |     |     |
| 12.6 | BatchNormalize            |     |     |     |
| 12.7 | Bàitập                    |     |     |     |

11. Transfer learning và data augmentation
Bàinàysẽgiớithiệucáckĩthuậtđểgiảiquyếtkhibạnkhôngcóđủdữliệuchoviệctrainingmodel.
11.1 Transfer learning
Bạn có bài toán cần nhận diện 1000 người nổi tiếng ở Việt Nam, tuy nhiên dữ liệu để train chỉ
khoảng10ảnh/1người.SốlượngdữliệulàquáítđểtrainmộtmôhìnhCNNhoànchỉnh.
Bạn tìm trên mạng thấy VGGFace2 dataset có 3.31 triệu ảnh của 9131 người, với trung bình
362.6ảnhchomỗingười.Họlàmbàitoántươngtựđólànhậndiệnảnhtừngngườivàhọđãtrain
đượcCNNmodelvớiaccuracyhơn99%.
Bạn nhớ ra là trong convolutional neural network, convolutional layer có tác dụng lấy ra các
đặctrưngcủaảnh,vàsauhàngloạtcácconvolutionallayer+poolinglayer(ConvNet)thìmodelsẽ
họcđượccácđặcđiểmcủaảnh,trướckhiđượcchovàofullyconnectedlayer=>ConvNettrong
VGGFace2modelcũnglấyrađượccácđặcđiểmcủamặtngười(tai,mũi,tóc,...)=>Tacũngcóthể
ápdụngphầnConvNetcủaVGGFace2modelvàobàitoánnhậndiệnmặtngườinổitiếngởViệt
Namđểlấyracácđặcđiểmcủamặt.
Quátrìnhsửdụngpre-trainedmodelnhưtrêngọilàtransferlearning.
Cácpre-trainedmodelđượcsửdụngthườnglàcácbàitoánđượctrainvớidữliệulớnvídụImageNet,
dữliệuchứa1.2triệuảnhvới1000thểloạikhácnhau.
Có2loạitransferlearning:
• Feature extractor: Sau khi lấy ra các đặc điểm của ảnh bằng việc sử dụng ConvNet của
pre-trainedmodel,thìtasẽdùnglinearclassifier(linearSVM,softmaxclassifier,..)đểphân
loại ảnh. Hiểu đơn giản thì các đặc điểm ảnh (tai, mũi, tóc,...) giờ như input của bài toán
linearregressionhaylogisticregression.
• Finetuning:SaukhilấyracácđặcđiểmcủaảnhbằngviệcsửdụngConvNetcủapre-trained
model, thì ta sẽ coi đây là input của 1 CNN mới bằng cách thêm các ConvNet và Fully
Connectedlayer.LýdolàConvNetcủaVGGFace2modelcóthểlấyrađượccácthuộctính

162 Chương 11. Transfer learning và data augmentation
Hình11.1:Hiệuquảkhisửdụngtransferlearning[2]
củamặtngườinóichungnhưngngườiViệtNamcónhữngđặctínhkhácnêncầnthêm1số
ConvnetmớiđểhọcthêmcácthuộctínhcủangườiViệtNam.
Bàitoán:Tamuốnnhậndiệnảnhcủa17loàihoa,mỗiloàihoacókhoảng80ảnh.
Sửdụngpre-trainedmodellàVGG16củaImageNet.MôhìnhVGG16mọingườicóthểxemlại
bàiCNN.MôhìnhVGG16củaImageNetdataset,phânloạiảnhthuộc1000thểloạikhácnhau.
Nêncóthểhiểulànóđủtổngquátđểtáchracácđặcđiểmcủabứcảnh,cụthểởđâylàhoa.
11.1.1 Feature extractor
TachỉgiữlạiphầnConvNettrongCNNvàbỏđiFCs.SauđódùngoutputcủaConvNetcònlạiđể
làminputchoLogisticRegressionvớinhiềuoutput,nhưtronghình11.2.
Môhìnhlogisticregressionvớinhiềuoutputcó2dạng:
Dạng thứ nhất là một neural network, không có hidden layer, hàm activation ở output layer là
softmaxfunction,lossfunctionlàhàmcategorical-crossentropy,giốngnhưbàiphânloạiảnh.

| 11.1 Transfer | learning | 163 |
| ------------- | -------- | --- |
Hình11.2:BêntráilàmôhìnhVGG16,bênphảilàmôhìnhVGG16chỉbaogồmConvNet(bỏ
FullyConnectedlayer)[21]

| 164 |     |     | Chương | 11. Transfer | learning | và data augmentation |
| --- | --- | --- | ------ | ------------ | -------- | -------------------- |
Dạngthứhaigiốngnhưbàilogisticregression,tứclàmodelchỉphânloại2class.Mỗilầntasẽ
phânloại1classvớitấtcảcácclasscònlại.
Hình11.3:1vsallclassification[13]
| # -*-                          | coding: utf-8                         | -*-     |                       |                    |     |     |
| ------------------------------ | ------------------------------------- | ------- | --------------------- | ------------------ | --- | --- |
| # Thêm                         | thư viện                              |         |                       |                    |     |     |
| from sklearn.linear_model      |                                       |         | import                | LogisticRegression |     |     |
| from sklearn.model_selection   |                                       |         | import                | GridSearchCV       |     |     |
| from sklearn.metrics           |                                       | import  | classification_report |                    |     |     |
| from imutils                   | import                                | paths   |                       |                    |     |     |
| from keras.applications        |                                       |         | import VGG16          |                    |     |     |
| from keras.applications        |                                       |         | import imagenet_utils |                    |     |     |
| from keras.preprocessing.image |                                       |         | import                | img_to_array       |     |     |
| from keras.preprocessing.image |                                       |         | import                | load_img           |     |     |
| from sklearn.preprocessing     |                                       |         | import                | LabelEncoder       |     |     |
| from sklearn.model_selection   |                                       |         | import                | train_test_split   |     |     |
| import                         | numpy as                              | np      |                       |                    |     |     |
| import                         | random                                |         |                       |                    |     |     |
| import                         | os                                    |         |                       |                    |     |     |
| # Lấy                          | các đường                             | dẫn đến | ảnh.                  |                    |     |     |
| image_path                     | = list(paths.list_images('dataset/')) |         |                       |                    |     |     |
| # Đổi                          | vị trí ngẫu                           | nhiên   | các đường             | dẫn ảnh            |     |     |
random.shuffle(image_path)
# Đường dẫn ảnh sẽ là dataset/tên_loài_hoa/tên_ảnh ví dụ dataset/Bluebell/image_0241.jpg nên p.split(os.path.sep)[-2] sẽ lấy ra được tên loài hoa
| labels   | = [p.split(os.path.sep)[-2] |          |       | for p | in image_path] |     |
| -------- | --------------------------- | -------- | ----- | ----- | -------------- | --- |
| # Chuyển | tên các                     | loài hoa | thành | số    |                |     |
le = LabelEncoder()
| labels | = le.fit_transform(labels) |     |     |     |     |     |
| ------ | -------------------------- | --- | --- | --- | --- | --- |

| 11.1 Transfer | learning |     |     |     |     |     | 165 |
| ------------- | -------- | --- | --- | --- | --- | --- | --- |
# Load model VGG 16 của ImageNet dataset, include_top=False để bỏ phần Fully connected layer ở cuối.
| model | = VGG16(weights='imagenet', |     |     | include_top=False) |     |     |     |
| ----- | --------------------------- | --- | --- | ------------------ | --- | --- | --- |
# Load ảnh và resize về đúng kích thước mà VGG 16 cần là (224,224)
| list_image | = []                                     |     |                        |                   |     |       |     |
| ---------- | ---------------------------------------- | --- | ---------------------- | ----------------- | --- | ----- | --- |
| for (j,    | imagePath)                               | in  | enumerate(image_path): |                   |     |       |     |
| image      | = load_img(imagePath,                    |     |                        | target_size=(224, |     | 224)) |     |
| image      | = img_to_array(image)                    |     |                        |                   |     |       |     |
| image      | = np.expand_dims(image,                  |     |                        | 0)                |     |       |     |
| image      | = imagenet_utils.preprocess_input(image) |     |                        |                   |     |       |     |
list_image.append(image)
| list_image | = np.vstack(list_image)     |       |        |        |         |         |     |
| ---------- | --------------------------- | ----- | ------ | ------ | ------- | ------- | --- |
| # Dùng     | pre-trained                 | model | để lấy | ra các | feature | của ảnh |     |
| features   | = model.predict(list_image) |       |        |        |         |         |     |
# Giống bước flatten trong CNN, chuyển từ tensor 3 chiều sau ConvNet sang vector 1 chiều
| features | = features.reshape((features.shape[0], |      |        |          |     | 512*7*7)) |     |
| -------- | -------------------------------------- | ---- | ------ | -------- | --- | --------- | --- |
| # Chia   | traing set,                            | test | set tỉ | lệ 80-20 |     |           |     |
X_train, X_test, y_train, y_test = train_test_split(features, labels, test_size=0.2, random_state=42)
# Grid search để tìm các parameter tốt nhất cho model. C = 1/lamda, hệ số trong regularisation. Solver là kiểu optimize
# https://scikit-learn.org/stable/modules/generated/sklearn.linear_model.LogisticRegression.html
{'C'
| params | = : | [0.1, | 1.0, 10.0, | 100.0]} |     |     |     |
| ------ | --- | ----- | ---------- | ------- | --- | --- | --- |
GridSearchCV(LogisticRegression(solver='lbfgs', multi_class='multinomial'),
| #model                              | =                                    |          |         |       |                                 |     | params) |
| ----------------------------------- | ------------------------------------ | -------- | ------- | ----- | ------------------------------- | --- | ------- |
| model                               | = GridSearchCV(LogisticRegression(), |          |         |       | params)                         |     |         |
| model.fit(X_train,                  |                                      | y_train) |         |       |                                 |     |         |
| print('Best                         |                                      |          |         |       | {}'.format(model.best_params_)) |     |         |
|                                     | parameter                            |          | for the | model |                                 |     |         |
| # Đánh                              | giá model                            |          |         |       |                                 |     |         |
| preds                               | = model.predict(X_test)              |          |         |       |                                 |     |         |
| print(classification_report(y_test, |                                      |          |         |       | preds))                         |     |         |
11.1.2 Fine tuning
TachỉgiữlạiphầnConvNettrongCNNvàbỏđiFCs.SauđóthêmcácFullyConnectedlayermới
vàooutputcủaConvNetnhưtronghình11.4.
Khitrainmodeltachialàm2giaiđoạn
Giai đoạn 1: Vì các Fully Connected layer ta mới thêm vào có các hệ số được khởi tạo ngẫu
nhiêntuynhiêncáclayertrongConvNetcủapre-trainedmodelđãđượctrainvớiImageNetdataset
nên ta sẽ không train (đóng băng/freeze) trên các layer trong ConvNet của model VGG16. Sau
khoảng20-30epochthìcáchệsốởcáclayermớiđãđượchọctừdữliệuthìtachuyểnsanggiai
đoạn2.

| 166 | Chương | 11. Transfer learning | và data augmentation |
| --- | ------ | --------------------- | -------------------- |
Hình11.5:Freezecáclayercủapre-trainedmodel,chỉtrainởcáclayermới[21]
Giaiđoạn2:TasẽunfreezecáclayertrênConvNetcủapre-trainedmodelvàtraintrêncáclayer
củaConvNetcủapre-trainedmodelvàcáclayermới.Bạncóthểunfreezetấtcảcáclayertrong
ConvNetcủaVGG16hoặcchỉunfreezemộtvàilayercuốitùyvàothờigianvàGPUbạncó.

| 11.1 Transfer | learning | 167 |
| ------------- | -------- | --- |
Hình11.6:Freezecáclayercủapre-trainedmodel,chỉtrainởcáclayermới[21]
| # -*- coding: | utf-8 -*- |     |
| ------------- | --------- | --- |
| # Thêm thư    | viện      |     |
from sklearn.linear_model import LogisticRegression
from sklearn.model_selection import GridSearchCV
from sklearn.metrics import classification_report
| from imutils | import paths |     |
| ------------ | ------------ | --- |
from keras.applications import VGG16

| 168                            |           |         | Chương |                | 11. Transfer       | learning | và data augmentation |
| ------------------------------ | --------- | ------- | ------ | -------------- | ------------------ | -------- | -------------------- |
| from keras.applications        |           |         | import | imagenet_utils |                    |          |                      |
| from keras.preprocessing.image |           |         |        | import         | img_to_array       |          |                      |
| from keras.preprocessing.image |           |         |        | import         | load_img           |          |                      |
| from sklearn.preprocessing     |           |         | import | LabelEncoder   |                    |          |                      |
| from sklearn.preprocessing     |           |         | import | LabelBinarizer |                    |          |                      |
| from sklearn.model_selection   |           |         |        | import         | train_test_split   |          |                      |
| from keras.preprocessing.image |           |         |        | import         | ImageDataGenerator |          |                      |
| from keras.optimizers          |           | import  |        | SGD            |                    |          |                      |
| from keras.optimizers          |           | import  |        | RMSprop        |                    |          |                      |
| from keras.applications        |           |         | import | VGG16          |                    |          |                      |
| from keras.layers              |           | import  | Input  |                |                    |          |                      |
| from keras.models              |           | import  | Model  |                |                    |          |                      |
| from keras.layers.core         |           |         | import | Dense          |                    |          |                      |
| from keras.layers.core         |           |         | import | Dropout        |                    |          |                      |
| from keras.layers.core         |           |         | import | Flatten        |                    |          |                      |
| import                         | numpy as  | np      |        |                |                    |          |                      |
| import                         | random    |         |        |                |                    |          |                      |
| import                         | os        |         |        |                |                    |          |                      |
| # Lấy                          | các đường | dẫn đến | ảnh.   |                |                    |          |                      |
list(paths.list_images('dataset/'))
| image_path | =           |       |           |     |     |     |     |
| ---------- | ----------- | ----- | --------- | --- | --- | --- | --- |
| # Đổi      | vị trí ngẫu | nhiên | các đường | dẫn | ảnh |     |     |
random.shuffle(image_path)
# Đường dẫn ảnh sẽ là dataset/tên_loài_hoa/tên_ảnh ví dụ dataset/Bluebell/image_0241.jpg nên p.split(os.path.sep)[-2] sẽ lấy ra được tên loài hoa
| labels   | = [p.split(os.path.sep)[-2] |          |       |     | for p | in image_path] |     |
| -------- | --------------------------- | -------- | ----- | --- | ----- | -------------- | --- |
| # Chuyển | tên các                     | loài hoa | thành | số  |       |                |     |
le = LabelEncoder()
| labels    | = le.fit_transform(labels) |     |     |     |     |     |     |
| --------- | -------------------------- | --- | --- | --- | --- | --- | --- |
| # One-hot | encoding                   |     |     |     |     |     |     |
lb = LabelBinarizer()
| labels | = lb.fit_transform(labels) |     |     |     |     |     |     |
| ------ | -------------------------- | --- | --- | --- | --- | --- | --- |
# Load ảnh và resize về đúng kích thước mà VGG 16 cần là (224,224)
| list_image | = []                                     |                           |     |                   |     |     |       |
| ---------- | ---------------------------------------- | ------------------------- | --- | ----------------- | --- | --- | ----- |
| for (j,    | imagePath)                               | in enumerate(image_path): |     |                   |     |     |       |
| image      | = load_img(imagePath,                    |                           |     | target_size=(224, |     |     | 224)) |
| image      | = img_to_array(image)                    |                           |     |                   |     |     |       |
| image      | = np.expand_dims(image,                  |                           |     | 0)                |     |     |       |
| image      | = imagenet_utils.preprocess_input(image) |                           |     |                   |     |     |       |
list_image.append(image)
| list_image | = np.vstack(list_image) |     |     |     |     |     |     |
| ---------- | ----------------------- | --- | --- | --- | --- | --- | --- |

| 11.1 | Transfer | learning |     |     |     |     |     |     |     |     | 169 |
| ---- | -------- | -------- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
# Load model VGG 16 của ImageNet dataset, include_top=False để bỏ phần Fully connected layer ở cuối.
| baseModel |                                   | = VGG16(weights='imagenet', |                               |            |         | include_top=False, |       |           | \   |     |     |
| --------- | --------------------------------- | --------------------------- | ----------------------------- | ---------- | ------- | ------------------ | ----- | --------- | --- | --- | --- |
|           | input_tensor=Input(shape=(224,    |                             |                               |            |         | 224,               | 3)))  |           |     |     |     |
| # Xây     | thêm                              | các layer                   |                               |            |         |                    |       |           |     |     |     |
| # Lấy     | output                            | của                         | ConvNet                       | trong      | VGG16   |                    |       |           |     |     |     |
| fcHead    | = baseModel.output                |                             |                               |            |         |                    |       |           |     |     |     |
| # Flatten |                                   | trước                       | khi dùng                      | FCs        |         |                    |       |           |     |     |     |
| fcHead    | = Flatten(name='flatten')(fcHead) |                             |                               |            |         |                    |       |           |     |     |     |
| # Thêm    | FC                                |                             |                               |            |         |                    |       |           |     |     |     |
| fcHead    | = Dense(256,                      |                             | activation='relu')(fcHead)    |            |         |                    |       |           |     |     |     |
| fcHead    | = Dropout(0.5)(fcHead)            |                             |                               |            |         |                    |       |           |     |     |     |
| # Output  | layer                             | với                         | softmax                       | activation |         |                    |       |           |     |     |     |
| fcHead    | = Dense(17,                       |                             | activation='softmax')(fcHead) |            |         |                    |       |           |     |     |     |
| # Xây     | dựng                              | model                       | bằng                          | việc nối   | ConvNet | của                | VGG16 | và fcHead |     |     |     |
model = model = Model(inputs=baseModel.input, outputs=fcHead)
| # Chia | traing | set, | test | set | tỉ lệ 80-20 |     |     |     |     |     |     |
| ------ | ------ | ---- | ---- | --- | ----------- | --- | --- | --- | --- | --- | --- |
X_train, X_test, y_train, y_test = train_test_split(list_image, labels, \
|                | test_size=0.2, |     |          | random_state=42) |      |     |     |     |     |     |     |
| -------------- | -------------- | --- | -------- | ---------------- | ---- | --- | --- | --- | --- | --- | --- |
| # augmentation |                | cho | training |                  | data |     |     |     |     |     |     |
aug_train = ImageDataGenerator(rescale=1./255, rotation_range=30, \
|     | width_shift_range=0.1, |     |     |                 | height_shift_range=0.1, |     |                       |     | \   |     |     |
| --- | ---------------------- | --- | --- | --------------- | ----------------------- | --- | --------------------- | --- | --- | --- | --- |
|     | shear_range=0.2,       |     |     | zoom_range=0.2, |                         |     | horizontal_flip=True, |     |     | \   |     |
fill_mode='nearest')
| # augementation |     |                                    | cho test |       |     |     |     |     |     |     |     |
| --------------- | --- | ---------------------------------- | -------- | ----- | --- | --- | --- | --- | --- | --- | --- |
| aug_test=       |     | ImageDataGenerator(rescale=1./255) |          |       |     |     |     |     |     |     |     |
| # freeze        | VGG | model                              |          |       |     |     |     |     |     |     |     |
| for layer       |     | in baseModel.layers:               |          |       |     |     |     |     |     |     |     |
| layer.trainable |     |                                    | =        | False |     |     |     |     |     |     |     |
opt = RMSprop(0.001)
|     |     |     | 'categorical_crossentropy', |     |     |     | ['accuracy']) |     |     |     |     |
| --- | --- | --- | --------------------------- | --- | --- | --- | ------------- | --- | --- | --- | --- |
model.compile(opt,
| numOfEpoch |     | = 25 |     |     |     |     |     |     |     |     |     |
| ---------- | --- | ---- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
H = model.fit_generator(aug_train.flow(X_train, y_train, batch_size=32),
steps_per_epoch=len(X_train)//32,
validation_data=(aug_test.flow(X_test, y_test, batch_size=32)),
validation_steps=len(X_test)//32,
epochs=numOfEpoch)
| # unfreeze      |     | some                      | last | CNN layer: |     |     |     |     |     |     |     |
| --------------- | --- | ------------------------- | ---- | ---------- | --- | --- | --- | --- | --- | --- | --- |
| for layer       |     | in baseModel.layers[15:]: |      |            |     |     |     |     |     |     |     |
| layer.trainable |     |                           | =    | True       |     |     |     |     |     |     |     |

170 Chương 11. Transfer learning và data augmentation
numOfEpoch = 35
opt = SGD(0.001)
model.compile(opt, 'categorical_crossentropy', ['accuracy'])
H = model.fit_generator(aug_train.flow(X_train, y_train, batch_size=32),
steps_per_epoch=len(X_train)//32,
validation_data=(aug_test.flow(X_test, y_test, batch_size=32)),
validation_steps=len(X_test)//32,
epochs=numOfEpoch)
Accuracycủafine-tuningtốthơnsovớifeatureextractortuynhiênthờigiantraincủafine-tuning
cũnglâuhơnrấtnhiều.Giảithíchđơngiảnthìfeatureextractorchỉlấyrađặcđiểmchungchungtừ
pre-trainedmodelcủaImageNetdatasetchocácloàihoa,nênkhôngđượcchínhxáclắm.Tuynhiên
ởphầnfine-tuningtathêmcáclayermới,cũngnhưtrainlại1sốlayerởtrongConvNetcủaVGG16
nênmodelgiờhọcđượccácthuộctính,đặcđiểmcủacácloàihoanênđộchínhxáctốthơn.
11.1.3 Khi nào nên dùng transfer learning
Có2yếutốquantrọngnhấtđểdùngtransferlearningđólàkíchthướccủadữliệubạncóvàsự
tươngđồngcủadữliệugiữamôhìnhbạncầntrainvàpre-trainedmodel.
• Dữliệubạncónhỏvàtươngtựvớidữliệuởpre-trainedmodel.Vìdữliệunhỏnênnếudùng
fine-tuningthìmodelsẽbịoverfitting.HơnnữalàdữliệutươngtựnhaunênlàConvNetcủa
pre-trainedmodelcũnglấyracácđặcđiểmởdữliệucủachúngta.Dođónêndùngfeature
extractor.
• Dữliệubạncólớnvàtươngtựvớidữliệuởpre-trainedmodel.Giờcónhiềudữliệutakhông
sợoverfittingdođónêndùngfine-tuning.
• Dữliệubạncónhỏnhưngkhácvớidữliệuởpre-trainedmodel.Vìdữliệunhỏnêntalên
dùngfeatureextractorđểtránhoverfitting.Tuynhiêndodữliệutacóvàdữliệuởpre-trained
modelkhácnhau,nênkhôngnêndùngfeatureextractorvớitoànbộConvNetcủapre-trained
model mà chỉ dùng các layer đầu. Lý do là vì các layer ở phía trước sẽ học các đặc điểm
chungchunghơn(cạnh,góc,...),còncáclayerphíasautrongConvNetsẽhọccácđặcđiểm
cụthểhơntrongdataset(vídụmắt,mũi,..).
• Dữliệubạncólớnvàkhácvớidữliệuởpre-trainedmodel.Tacóthểtrainmodeltừđầu,tuy
nhiênsẽtốthơnnếutakhởitạocácgiátrịweightcủamodelvớigiátrịcủapre-trainedmodel
vàsauđótrainbìnhthường.
Lưuý
• Vì pre-trained model đã được train với kích thước ảnh cố định, nên khi dùng pre-trained
modeltacầnresizelạiảnhcókíchảnhbằngkíchthướcmàConvNetcủapre-trainedmodel
yêucầu.
• HệsốlearningratecủaConvNetcủapre-trainedmodelnênđượcđặtvớigiátrịnhỏvìnóđã
đượchọcởpre-trainedmodelnênítcầncậpnhậthơnsovớicáclayermớithêm.
11.2 Data augmentation
Ngoàitransferlearning,cómộtkĩthuậtnữagiảiquyếtvấnđềcóítdữliệuchoviệctrainingmodel,
đólàdataaugmentation.Augmentationlàkĩthuậttạoradữliệutrainingtừdữliệumàtađangcó.
Cùngxemmộtsốkĩthuậtaugmentationphổbiếnvớiảnhnhé.
Flip:Lậtngượcảnhtheochiềudọchoặcchiềungang

| 11.2 Data | augmentation | 171 |
| --------- | ------------ | --- |
Hình11.7:lậtngượcảnhtheochiềudọc
Rotation:Quayảnhtheonhiềugóckhácnhau
Hình11.8:Rotateảnh30độ
Scale:Phóngtohoặcthunhỏảnh

| 172 | Chương | 11. Transfer learning | và data augmentation |
| --- | ------ | --------------------- | -------------------- |
Hình11.9:Scaleảnh
Crop:Cắtmộtvùngảnhsauđóresizevùngảnhđấyvềkíchthướcảnhbanđầu
Hình11.10:Cropảnh
Translation:dịchchuyểnảnhtheochiềux,y.

11.2 Data augmentation 173
Hình11.11:Translateảnh30pxtheophươngx,10pxtheophươngy
Tuynhiênkhirotatehoặctranslationthìảnhbịnhữngkhoảngđenmàthườngảnhthựctếkhôngcó
cáckhoảngđenđấynêncómộtsốcáchđểxửlýnhư:lấygiátrịtừcạnhcủaảnhmớiđểchocác
pixelbịđen,gáncácgiátrịđenbằnggiátrịcủaảnhđốixứngquacạnh,...
Nên áp dụng kiểu augmentation nào thì tùy thuộc vào ngữ nghĩa của ảnh trong bài toán bạn
đanggiảiquyết.
***NgoàirangườitacòndùngGANchosemi-supervisedlearning
Hình11.12:ỨngdụngGANchosemi-supervisedlearning[24]
Ýtưởnglàgeneratorgiốngnhưmộtnguồncungcấpảnhmới,discriminatorgiờcó2việc:

174 Chương 11. Transfer learning và data augmentation
• nhậndiệnảnhfakevàảnhthật
• phânloạiảnh
Tàiliệuchoaimuốnđọcthêmởđây.
11.3 Bài tập
1. Cómấykiểutranserlearning?khinàonêndùngkiểutransferlearningnào?
2. Dataaugmentationlàgì?Tácdụngcủaaugmentation?
3. Áp dụng kĩ thuật transfer learning và augmentation cho các bài toán phân loại ảnh trong
nhữngbàitrướcxemhiệuquảcótốthơnkhông?

11.3 Bài tập 175
Hình11.4:TabỏcácFullyConnectedlayerởmodelVGG16đivàthêmvàocácFullyConnected
layermới[21]

| 12. Các | kỹ thuật | cơ bản | trong | deep | learning |
| ------- | -------- | ------ | ----- | ---- | -------- |
Bàinàytôitổnghợpmộtsốkĩthuậtđểtrainmodeltốthơn,cũngnhưmộtsốkháiniệmbạnsẽgặp
khi làm việc với deep learning. Đầu tiên tôi nói về tầm quan trọng của vectorization, tiếp tôi sẽ
nóivềkĩthuậtmini-batchgradientdescentvớilượngdữliệulớn.Sauđótôinóivềbias,variance,
cáchđánhgiábias-variancetrongmodelvàmộtsốbiệnphápđểgiảiquyếtvấnđềhighbias,high
variance.Tôicógiảithíchvềkĩthuậtdropoutđểtránhoverfitting.Phầncuốitôinóivềvanishingvà
explodinggradient,cũngnhưgiớithiệumộtsốhàmactivationfunctionphổbiếnvàcáchchọnhàm
activation.
12.1 Vectorization
Ngaytừbàiđầutiênvềlinearregression,tôiđãgiớithiệuvềviệcbiểudiễnvàtínhtoándướidạng
vector.Việcbiểudiễnbàitoándướidạngvectornhưvậygọilàvectorization.Nókhôngchỉgiúp
codegọnlạimàcòntăngtốcđộtínhđoánmộtcáchđángkểkhithựchiệncácphéptínhtrênvector,
matrậnsovớifor-loop.
| # -*- coding:   | utf-8 -*- |     |     |     |     |
| --------------- | --------- | --- | --- | --- | --- |
| import numpy as | np        |     |     |     |     |
import time
a = np.random.rand(10000000)
b = np.random.rand(10000000)
start = time.time()
| c = np.dot(a, | b.T) |     |     |     |     |
| ------------- | ---- | --- | --- | --- | --- |
end = time.time()
| print("Vectorization | time : | ", end-start) |     |     |     |
| -------------------- | ------ | ------------- | --- | --- | --- |

178 Chương 12. Các kỹ thuật cơ bản trong deep learning
start = time.time()
c = 0
for i in range(len(a)):
c += a[i] * b[i]
end = time.time()
print("For-loop time : ", end-start)
Bạnsẽthấynếudùngfor-loopmấthơn4sđểnhân2vectortrongkhidùngthưviệnnumpyđểtính
chỉmất0.01s.Tạisaolạinhưthếnhỉ?
Giảsửbạncó10tấnhàngcầnvậnchuyểntừAđếnBvàbạncómộtxetảivớikhảnăngchởđược5
tấnmỗilần.Vậynếuchấtđầyhàngmỗilầnchởthìchỉcần2lầnchạylàchuyểnhếtsốhàng.Tuy
nhiênnếumỗilầnbạnchỉchất1tấnhànglênxeđểchởđithìxecầnđitới10lầnđểchuyểnhếtsố
hàng.
Tương tự như vậy, khi nhân 2 vector ở trên bạn cần thực hiện 10000000 phép tính nhân 2 số.
Giảsửmáytínhcóthểtínhđượctốiđa1000phéptínhnhânmộtlúc.Việcbạndùngfor-loopgiống
nhưmỗithờiđiểmbạnchỉyêucầumáytínhthựchiệnmộtphépnhân,nênđểnhân2vectorsẽcần
10000000đơnvịthờigian.Tuynhiênthưviệnnumpysẽtốiưuviệctínhtoánbằngcáchyêucầu
10000000
máytínhthựchiện1000phéptínhmộtlúc,tứclàchỉcần =10000đơnvịthờigianđể
1000
hoànthànhphépnhân2vector.Vậynênlàviệcvectorizationthôngthườngsẽtínhtoánnhanhhơn.
12.2 Mini-batch gradient descent
12.2.1 Mini-batch gradient descent là gì
Ởtrongthuậttoángradientdescent,tạibướcthứhaikhitatínhđạohàmcủalossfunctionvớicác
biến.Trongbàilinearregression,tadùngtấtcảcácdữliệutrongdatasetđểtínhđạohàmrồicập
nhậtbước2:
Thuậttoángradientdescentchạytốtnhưngsốlượngdữliệutrongtrainingsetchỉlà30.Tuynhiên
nếudữliệucókíchthướclớnnhưảnhvàsốlượnglớnhơnvídụ5000thìviệctínhđạohàmvớiloss
functionvớitoànbộdữliệusẽrấttốnthờigian.Vàmini-batchgradientdescentrađờiđểgiảiquyết
vấnđềđấy.
Dựavàosốlượngdữliệuchomỗilầnthựchiệnbước2tronggradientdescentlàngườitachiara
làm3loại:
• Batchgradientdescent:Dùngtấtcảdữliệutrongtrainingsetchomỗilầnthựchiệnbướctính
đạohàm.

12.2 Mini-batch gradient descent 179
• Mini-batchgradientdescent:Dùngmộtphầndữliệutrongtrainingsetchomỗilầnthựchiện
bướctínhđạohàm.
• Stochasticgradientdescent:Chỉdùngmộtdữliệutrongtrainingsetchomỗilầnthựchiện
bướctínhđạohàm.
Vídụđiểmthiđạihọctrungbìnhcủamộttrườngtrunghọcphổthônglà24điểm.Batchgradient
descentgiốngnhưtínhđiểmtrungbìnhtấtcảhọcsinhthiđạihọcnămnaycủatrường,consốsẽ
tươngđốigần24,vídụ24,5.Mini-batchsẽchọnngẫunhiênmộtsốhọcsinh,vídụ32họcsinhđể
tínhđiểmtrungbìnhthìđiểmtrungbìnhsẽxa24hơnvídụ22.Tuynhiên,Stochasticgiốngnhưchỉ
chọnmộthọcsinhlàmđiểmtrungbình,thìlúcnàyđiểmtrungbìnhcóthểkhácxaconsố24rất
nhiều,vídụ18hoặc29.Việcđiểmtrungbìnhởmini-batchhaystochastickhácsovớiđiểmtrung
bìnhtoàntrườnggọilànhiễutrongdữliệu.Haygiảithíchđơngiảnlàchỉlấy1hoặcmộtphầndữ
liệuthìkhôngthểmôtảhếtđượctấtcảdữliệu.
Do đó hàm loss-function với hệ số learning_rate phù hợp thì batch gradient descent theo epoch
sẽ giảm đều đặn. Vì có nhiễu trong dữ liệu nên mini-batch thì vẫn giảm nhưng có dao động và
stochasticcógiảmnhưngdaođộngcựckìlớn.
Hình12.1:Sosánhlossfunctionkhidùngbatchvàmini-batch[13]
Hìnhdướilàbiểudiễnbiệccậpnhậthệsốtronggradientdescent,điểmđỏlàgiátrịnhỏnhấtta
cầntìm,cácđiểmởngoàicùnglàgiátrịkhởitạocủahệsốtronggradientdescent.Tacóthểthấy
vì không có nhiễu nên batch gradient descent thì hệ số cập nhật trực tiếp theo 1 đường thẳng.
Mini-batchthìmấtnhiềuthờigianhơnvàcònđichệchhướngtuynhiênthìvẫnđếnđượcđiểmđỏ.
Cònstochasticthìđikhálòngvòngđểđếnđượcđiểmđỏvàvìdữliệuquánhiễunêncóthểthuật
toángradientdescentchỉquanhđiểmđỏmàkhôngđếnđượcđiểmđỏ(minimumpoint).

180 Chương 12. Các kỹ thuật cơ bản trong deep learning
Hình12.2:Cậpnhậtlossfunctionđếnminimumpointcủacácthuậttoán[13]
Batchgradientdescentthườngđượcdùngkhi sốlượngdữliệutrongtrainingsetnhỏhơn2000.
Với lượng dữ liệu lớn thì mini-batch gradient descent được sử dụng. Nó có thể giải quyết được
vấnđềlượngdữliệuquálớnnhưtrongbatchgradientdescent,hơnnữađỡnhiễuvàcóthểdùng
vectorizationsovớistochasticgradientdescentnênthườngđượcsửdụngtrongdeeplearning.
12.2.2 Các thông số trong mini-batch gradient descent
Vídụcodetrongbài7,trongbàitoánphânloạichữsốchodữliệuMNIST
# 7. Thực hiện train model với data
H = model.fit(X_train, Y_train, validation_data=(X_val, Y_val),
batch_size=32, epochs=10, verbose=1)
X_train,Y_trainlàdữliệuvàlabelchotrainingset.TươngtựX_val,Y_vallàdữliệuchovalidation
set.
batch_size:Làsizetrongmini-batchgradientdescent,nghĩalàdùngbaonhiêudữliệuchomỗilần
tínhvàcậpnhậthệsố.
steps_per_epoch: Là bao nhiêu lần thực hiện bước 2 trong gradient descent trong mỗi epoch.
Mặcđịnhsẽlàsốlượngdữliệuchiachobatch_size.Hiểuđơngiảnlàmỗiepochsẽdùnghếtcácdữ
liệuđểtínhgradientdescent.
epochs:sốlượngepochthựchiệntrongquátrìnhtraining.
Vậythựcsựsốlầnthựchiệnbước2tronggradientdescenttrongquátrìnhtraininglà:epochs*
steps_per_epoch.
Lờikhuyên:
• Batch_sizenênđượcchọnlàsốmũcủa2vídụ16,32,64,128đểCPU/GPUtínhtoántốt
hơn.Giátrịmặcđịnhlà32.
• Nênvẽđồthịloss/epochđểchọnbatch_sizephùhợp.

| 12.3         | Bias và variance |       | 181 |
| ------------ | ---------------- | ----- | --- |
| 12.3 Bias    | và variance      |       |     |
| 12.3.1 Bias, | variance         | là gì |     |
Bias:nghĩalàđộlệch,biểuthịsựchênhlệchgiữagiátrịtrungbìnhmàmôhìnhdựđoánvàgiátrị
thựctếcủadữliệu.
Variance:nghĩalàphươngsai,biểuthịđộphântáncủacácgiátrịmàmôhìnhdựđoánsovớigiá
trịthựctế.
Giátrịthậtdữliệu(groundtruth)ởgiữatâmcácđườngtròn.CácdấuXlàcácgiátrịdựđoán.Ta
thấynếuhighbiasthìgiátrịdựđoánrấtxatâm.Tuynhiênnếuhighvariancethìcácgiátrịdựđoán
phântánrộngdẫnđếnviệcragiátrịthựctế.=>Tamongmuốnlowbiasvàlowvariance.
Đâylàbàitoánlogisticregression,cầntìmđườngphânchiadữliệu.

182 Chương 12. Các kỹ thuật cơ bản trong deep learning
• Ởhình1,thìđườngphânchiacókhánhiềuđiểmbịlỗi=>sựchênhlệchgiữamôhìnhdự
đoánvàgiátrịthựctếcủadữliệucao=>highbias,haycònđượcgọilàunderfitting,ýhiểu
làmôhìnhhiệntạiđơngiảnhơnvàchưamôtảđượcmôhìnhcủadữliệuthựctế.
• Ởhình2,đườngphânchiavẫncólỗinhưngởmứcchấpnhậnđượcvànócóthểmôtảdữ
liệu=>lowbias,lowvariance.
• Ởhình3,đườngphânchiacóthểdựđoánđúngtấtcảcácđiểmtrongtrainingsetnhưngvìnó
khôngtổngquáthóamôhìnhdữliệuthựcsựnênkhiápdụngdựđoánvàovalidationsetthì
sẽcórấtnhiềulỗi=>highvariancehaycònđượcgọilàoverfitting,ýhiểulàmôhìnhhiện
tạithựchiệntốtvớidữliệutrongtrainingsetnhưngdựđoánkhôngtốtvớivalidationset.
Thựcrakháiniệmhighbiasvàhighvariancekhátrìutượngvànhiềulúcdùngnhầmlẫngiữathống
kêvàmachinelearning.Nênkháiniệmhayđượcdùnghơnlàunderfittingvàoverfitting.
Hình12.3:Cácđiểmmàuxanhlàtrainingset,điểmmàuđỏlàvalidationset
Vídụkhiluyệnthiđạihọc,nếubạnchỉluyệnkhoảng1-2đềtrướckhithithìbạnsẽbịunderfitting
vìbạnchưahiểuhếtcấutrúc,nộidungcủađềthi.Tuynhiênnếubạnchỉluyệnkĩ50đềthầycô
giáobạnsoạnvàđưachothìkhảnăngbạnsẽbịoverfittingvớicácđềmàthầycôgiáocácbạnsoạn
màkhithiđạihọccóthểđiểmsốcủacácbạnvẫntệ.
12.3.2 Bias, variance tradeoff
Nếumodelquáđơngiảnthìtasẽbịhighbiasvàlowvariance.Tuynhiênnếumodelquáphứctạp
thìsẽbịhighvariancevàlowbias.Đấylàbias,variancetradeoff.Dođóđểtrainđượcmodeltốtta
cầncânbằnggiữabiasvàvariance.
12.3.3 Đánh giá bias and variance
Có2thôngsốthườngđượcsửdụngđểđánhgiábiasandvariancecủamôhìnhlàtrainingseterror
vàvalidationseterror.Vídụerror(1-accuracy)tronglogisticregression.
Trainseterror 1% 15% 15% 0.5%
Valseterror 11% 16% 30% 1%
Highvariance Highbias HighbiasHighvariance LowbiasLowvariance
Tamongmuốnmodellàlowbiasvàlowvariance.Cùngxemmộtsốcáchđểgiảiquyếtvấnđềhigh
biashoặchighvariancenhé.
Giảiquyếthighbias(underfitting):Tacầntăngđộphứctạpcủamodel
• Tăngsốlượnghiddenlayervàsốnodetrongmỗihiddenlayer.
• Dùngnhiềuepochhơnđểtrainmodel.
Giảiquyếthighvariance(overfitting):
• Thuthậpthêmdữliệuhoặcdùngdataaugmentation

12.4 Dropout 183
• Dùngregularizationnhư:L1,L2,dropout
12.4 Dropout
12.4.1 Dropout là gì
Dropoutvớihệsốpnghĩalàtrongquátrìnhtrainmodel,vớimỗilầnthựchiệncậpnhậthệsốtrong
gradientdescenttangẫunhiênloạibỏp%sốlượngnodetronglayerđấy,haynóicáchkháclàgiữ
lại(1-p%)node.Mỗilayercóthểcócáchệsốdropoutpkhácnhau.
Hình12.4:Sosánhmodeldropoutvàneuralnetworkthôngthường[26]
Ví dụ mô hình neural network 1-2-1: 1 input layer, 2 hidden layer và 1 output layer. Ví dụ như
hiddenlayer1,tadùngdropoutvớip=0.6,nênchỉgiữlại2trên5nodechomỗilầncậpnhật.
12.4.2 Dropout hạn chế việc overfitting
Overfittinglàmôhìnhđangdùngquáphứctạpsovớimôhìnhthậtcủadữliệu.Khitadùngdropout
nhưhìnhtrênthìrõràngmôhìnhbênphảiđơngiảnhơn=>tránhoverfitting.
Thêmvàođó,vìmỗibướckhitrainmodelthìngẫunhiên(1-p%)cácnodebịloạibỏnênmodel
không thể phụ thuộc vào bất kì node nào của layer trước mà thay vào đó có xu hướng trải đều
weight,giốngnhưtrongL2regularization=>tránhđượcoverfitting.
12.4.3 Lời khuyên khi dùng dropout
• Hệsốpnênởkhoảng[0.2,0.5].Nếupquánhỏthìkhôngcótácdụngchốngoverfitting,tuy
nhiênnếupquálớnthìgầnnhưloạibỏlayerđấyvàcóthểdẫnđếnunderfitting.
• Nêndùngmodellớn,phứctạphơnvìtacódropoutchốngoverfitting.
• DropoutchỉnêndùngchoFullyConnectedlayer,ítkhiđượcdùngchoConvNetlayer
• HệsốpởcáclayernêntỉlệvớisốlượngnodetrongFClayerđó.

|        | 184        |     |            |     |          | Chương |     | 12. Các | kỹ thuật | cơ  | bản trong | deep | learning |
| ------ | ---------- | --- | ---------- | --- | -------- | ------ | --- | ------- | -------- | --- | --------- | ---- | -------- |
| 12.5   | Activation |     | function   |     |          |        |     |         |          |     |           |      |          |
| 12.5.1 | Non-linear |     | activation |     | function |        |     |         |          |     |           |      |          |
Hàmactivationfunctionđượcdùngsaubướctínhtổnglineartrongneuralnetworkhoặcsauconvo-
lutionallayertrongCNN.Vàhàmactivationlànon-linearfunction.
Linear function là gì? Theo wiki, "a linear function from the real numbers to the real num-
bersisafunctionwhosegraphisalineintheplane",tómlạilinearfunctionlàmộtđườngthẳng
dạngy=a*x+b.Vậysẽrasaonếuhàmactivationtrongneuralnetworklàmộtlinearfunction?
Giảsửhàmactivationdạngy=f(x)=2*x+3vàneuralnetworknhưsau:
|     |     |     |     |     | Hình12.5: |     | Môhìnhneuralnetwork,1-2-1. |     |     |     |     |     |     |
| --- | --- | --- | --- | --- | --------- | --- | -------------------------- | --- | --- | --- | --- | --- | --- |
z (1) =b (1) +x∗w (1) =>a (1) = f(z (1) =2∗z (1) +3=2∗(b (1) +x∗w (1) )+3
|     | 1   | 1   |     | 11  | 1   | 1   |     | 1   |     | 1   | 11  |     |     |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
Tươngtự
|     |     | a (1) | =2∗(b | (1) +x∗w | (1) | )+3 |     |     |     |     |     |     |     |
| --- | --- | ----- | ----- | -------- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
|     |     | 2     |       | 2        | 12  |     |     |     |     |     |     |     |     |
Dođó
yˆ=a (2) = f(z (2) )=2∗z (2) +3=2∗(b (2) +a (1) ∗w (2) +a (1) ∗w (2) )+3=2∗(b (2) +(2∗(b (1) +
|     |       |        | 1     | 1      |     | 1     | 1      | 1   | 11         | 2   | 21  | 1    | 1       |
| --- | ----- | ------ | ----- | ------ | --- | ----- | ------ | --- | ---------- | --- | --- | ---- | ------- |
|     |       | (1)    |       | (2)    |     | (1)   | (1)    |     | (2)        |     | (1) | (2)  | (1) (2) |
|     | x∗w   | )+3)∗w |       | +(2∗(b |     | +x∗w  | )+3)∗w |     | )+3=x∗(4∗w |     | ∗w  | +4∗w | ∗w )+   |
|     |       | 11     |       | 11     |     | 2     | 12     |     | 21         |     | 11  | 11   | 12 21   |
|     |       | (2)    |       | (1)    | (2) |       | (1)    | (2) |            |     |     |      |         |
|     | (2∗(b |        | +(2∗b | +3)∗w  |     | +(2∗b | +3)∗w  |     | )+3)       |     |     |      |         |
|     |       | 1      |       | 1      | 11  |       | 2      | 21  |            |     |     |      |         |
Tóm lại yˆ=x∗a+b hay nói cách khác mô hình neural network chỉ là mô hình linear regres-
sionđơngiản=>Hàmactivationfunctionphảilànon-linearfunction.
| 12.5.2 | Vanishing |     | và  | exploding |     | gradient |     |     |     |     |     |     |     |
| ------ | --------- | --- | --- | --------- | --- | -------- | --- | --- | --- | --- | --- | --- | --- |
Backpropagationlàthuậttoánđượcdùngđểtínhđạohàmcáchệsốtrongneuralnetworkvớiloss
functionđềrồiápdụnggradientdescentđểtìmcáchệsố.

| 12.5 | Activation |     | function  |           |                            |                         |     |     | 185 |
| ---- | ---------- | --- | --------- | --------- | -------------------------- | ----------------------- | --- | --- | --- |
|      |            |     | Hình12.6: |           | Môhìnhneuralnetwork2-3-3-1 |                         |     |     |     |
|      |            |     |           | Hình12.7: |                            | Quátrìnhbackpropagation |     |     |     |
Tacó:
|      | ∂J     | ∂J   | ∂A(3)     |             |     | ∂J     | ∂J        | ∂A(2)     |     |
| ---- | ------ | ---- | --------- | ----------- | --- | ------ | --------- | --------- | --- |
|      |        |      | )∗(W(3))T |             |     |        |           | )∗(W(2))T |     |
|      |        | =(   | ⊗         |             | và  |        | =(        | ⊗         |     |
|      | ˆ      | ∂Yˆ  | ∂Z(3)     |             |     | ˆ      | ∂A(2)     | ∂Z(2)     |     |
|      | ∂A( 2) |      |           |             |     | ∂A( 1) |           |           |     |
|      |        |      | ∂A(3)     |             |     | ∂A(2)  |           |           |     |
|      | ∂J     |      | ∂J        |             |     |        |           |           |     |
| Dođó |        | =((( | ⊗         | )∗(W(3))T)⊗ |     |        | )∗(W(2))T |           |     |
|      |        | ˆ    | ∂Yˆ ∂Z(3) |             |     | ∂Z(2)  |           |           |     |
|      | ∂A(    | 1)   |           |             |     |        |           |           |     |
∂A(i)
| Tatạmkíhiệuđạohàmcủabiếnquahàmactivation |     |     |     |     |     |     |     | =D(i) |     |
| ---------------------------------------- | --- | --- | --- | --- | --- | --- | --- | ----- | --- |
∂Z(i)
|     |     |     | ∂J  | ∂J                   |     |     |     |     |     |
| --- | --- | --- | --- | -------------------- | --- | --- | --- | --- | --- |
|     |     |     | =   | ∗D(3)∗D(2)∗W(3)∗W(2) |     |     |     |     |     |
Cóthểtạmhiểulà:
|                             |     |     | ∂A( ˆ 1) | ∂Yˆ |       |     |         |            |     |
| --------------------------- | --- | --- | -------- | --- | ----- | --- | ------- | ---------- | --- |
|                             |     |     |          |     | ∂J    | ∂J  | n       | n          |     |
|                             |     |     |          |     |       |     | ∏ D(i)∗ | ∏ W(i).(1) |     |
| Nếuneuralnetworkcónlayerthì |     |     |          |     |       | = ∗ |         |            |     |
|                             |     |     |          |     | ˆ (l) | ∂Yˆ |         |            |     |
|                             |     |     |          |     | ∂A    |     | i=l+1   | i=l+1      |     |
Nhậnxét:
• NếucáchệsốWvàDđềunhỏhơn1thìkhitínhgradientởcáclayerđầutasẽphảinhântích
củarấtnhiềusốnhỏhơn1nêngiátrịsẽtiếndầnvề0vàbướccậpnhậthệsốtronggradient
descenttrởnênvônghĩavàcáchệsốneuralnetworksẽkhônghọcđượcnữa.=>Vanishing
gradient

|     | 186 |     | Chương | 12. Các kỹ thuật | cơ bản trong | deep learning |
| --- | --- | --- | ------ | ---------------- | ------------ | ------------- |
• NếucáchệsốWvàDđềulớnhơn1thìkhitínhgradientởcáclayerđầutasẽphảinhântích
củarấtnhiềusốlớnhơn1nêngiátrịsẽtiếndầnvềvôcùngvàbướccậpnhậthệsốtrong
gradientdescenttrởnênkhôngchínhxácvàcáchệsốneuralnetworksẽkhônghọcđược
nữa.=>Explodinggradient
Cáchgiảiquyếtvaninshing/exprodinggradientlàlựachọncácgiátrịkhởitạochohệsốphùhợpvà
chọnactivationfunctionphùhợp.
| 12.5.3 | Một số activation | thông | dụng |     |     |     |
| ------ | ----------------- | ----- | ---- | --- | --- | --- |
Sigmoidactivationfunction
|     |     |     | Hình12.8: | Hàmsigmoid |     |     |
| --- | --- | --- | --------- | ---------- | --- | --- |
Đạohàmhàmsigmoid
1 d(σ(x)) 1
|     | σ(x)= | =>  | =σ(x)∗(1−σ(x)),doσ(x)>0=>σ(x)∗(1−σ(x))<= |     |     |     |
| --- | ----- | --- | ---------------------------------------- | --- | --- | --- |
1+e−x
dx 4
1
)20=9∗10−13
Vídụ( nênnếubạnnhìnvàocôngthức(1)ởtrênthìởnhữnglayerđầutiênsẽ
4
bịvanishinggradient.

12.5 Activation function 187
Tanhactivationfunction
Hình12.9: Hàmtanh
ex−e−x
Hàmtanh:g(x)= ,giátrịg(x)trongđoạn(-1,1)
ex+e−x
d(g(x))
Đạo hàm hàm tanh: = 1−g(x)2 <= 1. Do đó khi dùng tanh activation function sẽ
dx
bịvanishinggradient.
ReLUactivationfunction
Hình12.10: Hàmtanh
Hàmrelu(rectifiedlinearunit):y=max(0,x)
Nhậnxét:
• HàmReLUactivationđơngiảnđểtính=>thờigiantrainmodelnhanhhơn.
• Đạohàmlà1vớix>=0nênkhôngbịvanishinggradient.
Tuynhiênvớicácnodecógiátrịnhỏhơn0,quaReLUactivationsẽthành0,hiệntượngđấygọilà
"DyingReLU".Nếucácnodebịchuyểnthành0thìsẽkhôngcóýnghĩavớibướclinearactivation
ởlớptiếptheovàcáchệsốtươngứngtừnodeđấycũngkhôngđượccậpnhậtvớigradientdescent.
=>LeakyReLUrađời.

188 Chương 12. Các kỹ thuật cơ bản trong deep learning
LeakyReLU
Hình12.11: HàmLeakyReLU
HàmLeakyReLUcócácđiểmtốtcủahàmReLUvàgiảiquyếtđượcvấnđềDyingReLUbằng
cáchxétmộtđộdốcnhỏchocácgiátrịâmthayvìđểgiátrịlà0.
Lờikhuyên:MặcđịnhnêndùngReLUlàmhàmactivation.Khôngnêndùnghàmsigmoid.
12.6 Batch Normalize
Mộttrongnhữnggiảđịnhchínhtrongđượcđưaratrongquátrìnhhuấnluyệnmộtmôhìnhhọc
máyđólàphânphốicủadữliệuđượcgiữnguyêntrongsuốtquátrìnhtraining.Đốivớicácmôhình
tuyếntính,đơngiảnlàánhxạinputvớioutputthíchhợp,điềukiệnnàyluônđượcthỏamãn.Tuy
nhiên,trongtrườnghợpNeuralNetworkvớicáclớpđượcxếpchồnglênnhau,ảnhhưởngcủacác
hàmactivationnon-linear,điềukiệntrênkhôngcònđúngnữa.
Trong kiến trúc neural network, đầu vào của mỗi lớp phụ thuộc nhiều vào tham số của toàn
bộcáclớptrướcđó.Hậuquảlàtrongquátrìnhbackprop,cáctrọngsốcủamộtlớpđượccậpnhật
dẫnđếnnhữngthayđổivềmặtdữliệusaukhiđiqualớpđó,nhữngthayđổinàybịkhuyếchđạikhi
mạngtrởnênsâuhơnvàcuốicùnglàmphânphốicủabảnđồđặctrưng(featuremap)thayđổi,đây
đượcgọilàhiệntượngcovarianceshifting.Khihuấnluyện,cáclớpluônphảiđiềuchỉnhtrọngsố
đểđápứngnhữngthayđổivềphânphốidữliệunhậnđượctừcáclớptrước,điềunàylàmchậmquá
trìnhhộitụcủamôhình.
12.6.1 Phân tích nguyên nhân
Vấnđề1 :Khidữliệuchứanhiềuthànhphầnlớnhơnhoặcnhỏhơn0vàkhôngphânbốquanhgiá
trịtrungbình0(Nonzeromean),kếthợpvớiviệcphươngsailớn(highvariance)làmcho
dữliệuchứanhiềuthànhphầnrấtlớnhoặcrấtnhỏ.Trongquátrìnhcậpnhậttrọngsốbằng
gradientdescent,giátrịcủadữliệuảnhhưởngtrựctiếplêngiátrịđạohàm(gradient),dođó
làmgiátrịgradienttrởnênquálớnhoặcqúanhỏ,nhưchúngtađãbiếtđiềunàykhônghềtốt
chútnào.Hiệntượngtrênxuấthiệnkháphổbiến,phụthuộcnhiềuvàoviệckhởitạotrọng
số,vàcóxuhướngnghiêmtrọnghơnkhimạngngàycàngsâu.
=>Cầnmộtbướcnormalizecácthànhphầndữliệuvềcùngmeanvàchuẩnhóavariance.
Vấnđề2 :Cáchàmactivationnon-linearnhưsigmoid,relu,tanh,...đềucóngưỡnghayvùngbãohòa.
Khilantruyềnthẳng,nếudữliệucócácthànhphầnquálớnhoặcquánhỏ,saukhiđiquacác
hàmactivation,cácthànhphầnnàysẽrơivàovùngbãohòavàcóđầuragiốngnhau.Điều
nàydẫnđếnluồngdữliệusauđótrởnêngiốngnhaukhilantruyềntrongmạng(covariance

12.6 Batch Normalize 189
shifting),lúcnàycáclớpcònlạitrongmạngkhôngcònphânbiệtđượccácđặctrưngkhác
nhau.Ngoàira,đạohàmtạingưỡngcủacáchàmactivationbằng0,điềunàycũngkhiếnmô
hìnhbịvanishinggradient.
=>Cầnmộtbướcnormalizedữliệutrướckhiđiquahàmactivation.
Hình12.12: Đồthịcáchàmactivation
12.6.2 Batch Normalization ra đời
Batchnormalizationthựchiệnviệcchuẩnhóa(normalizing)vàzerocentering(meansubstracting)
dữliệutrướckhiđưaquahàmactivation(giátrịtrungbình(mean)sẽđượcđưavề0vàphươngsai
(variance)sẽđượcđưavề1).Đểthựchiện2côngviệctrên,batchnormalizationtínhtoánphương
saivàđộlệchchuẩncủadữliệudựatrêncácbatchs,rồisửdụng2thamsốγ vàβ tinhchỉnhđầura.
Batchnormalization:
µ B = m 1 B ∑ m i= B 1 x(i)
σ B 2= m 1 B ∑ m i= B 1 (x(i)−µ B )
(cid:113)
xˆ(i)=(x(i)−µ )/( σ2+ξ)
B B
z =γxˆ+β
(i)
Trongđó:
µ làgiátrịtrungbìnhcủabatchB
B
σ2 làphươngsaicủabatchB
B
xˆ(i) làgiátrịcủamẫuthứitrongbatchBsaukhiđượcnormalizevàzerocentering
z làđầuracủamẫuthứitrongbatchB
(i)
γ làscalingparametercủalớp
β làshiftingparametercủalớp
ξ làsmoothingparameter,tránhxảyraviệcchiacho0,giátrịrấtnhỏ
Chúý:γ vàβ là2thamsốđượchọctrongquátrìnhtraining.

| 190         |               | Chương        | 12. Các kỹ thuật | cơ bản trong | deep learning |
| ----------- | ------------- | ------------- | ---------------- | ------------ | ------------- |
| 12.6.3 Hiệu | quả của batch | normalization |                  |              |               |
• Batch normalization đưa dữ liệu về zero mean và chuẩn hóa variance trước khi đưa qua
activationfunctionnhờđógiảiquyếtcácvấnđềvanishinggradienthayexplodinggradient.
• Batchnormalizationchophéplearningratelớntrongquátrìnhhuấnluyện.
• Batch-Normgiảmthiểusựảnhhưởngcủaquátrìnhkhởitạotrọngsốbanđầu.
• Batch-Normchuẩnhóadữliệuđầuracủacáclayergiúpmodeltrongquátrìnhhuấnluyện
khôngbịphụthuộcvàomộtthànhphầntrọngsốnhấtđịnh.Dođó,Batch-normcònđượcsử
dụngnhưmộtregularizergiúpgiảmoverfitting
| 12.7 Bài | tập |     |     |     |     |
| -------- | --- | --- | --- | --- | --- |
1. Dùngtấtcảkiếnthứccủabàinàyđểcảithiệnaccuracyvàlossfunctioncủacácmodeltrong
bàiphânloạiảnhvàôtôtựlái.

VI
| Computer |     |        |           | Vision |        | Task  |     |
| -------- | --- | ------ | --------- | ------ | ------ | ----- | --- |
|          | 13  | Object | detection | với    | Faster | R-CNN |     |
.. 193
13.1 Bàitoánobjectdetection
13.2 FasterR-CNN
13.3 Ứngdụngobjectdetection
13.4 Bàitập
|     | 14  | Bài toán | phát                            | hiện | biển | số xe máy | Việt |
| --- | --- | -------- | ------------------------------- | ---- | ---- | --------- | ---- |
|     |     | Nam      | ............................... |      |      |           | 205  |
14.1 Lờimởđầu
14.2 Chuẩnbịdữliệu
14.3 Huấnluyệnmôhình
14.4 Dựđoán
15
|     |     | Image | segmentation |     | với | U-Net ...... | 217 |
| --- | --- | ----- | ------------ | --- | --- | ------------ | --- |
15.1 Bàitoánimagesegmentation
15.2 MạngU-Netvớibàitoánsemanticsegmentation
15.3 Bàitập

|          | 13. Object  | detection | với Faster | R-CNN |
| -------- | ----------- | --------- | ---------- | ----- |
| 13.1 Bài | toán object | detection |            |       |
Trongbài7,sáchđãgiớithiệuvềứngdụngmôhìnhCNNchobàitoánphânloạiảnh,tuynhiêncác
ảnhinputcủabàitoánphânloạichỉbaogồm01đốitượngcụthểnhưchữsốhay01loàihoa.
Hình13.1: Vídụảnhtrongbàitoánphânloạiảnh
Tuynhiênlàảnhtrongcuộcsốngbìnhthườngthìkhôngchỉcó01đốitượngmàthườngchứanhiều
cácđốitượngkhác.Từđónảysinhvấnđềcầntìmvịtrícủatừngđốitượngtrongảnh.Đólàbài
toánobjectdetection.

194 Chương 13. Object detection với Faster R-CNN
Hình13.2: Vídụoutputcủaobjectdetection[22]
Bàitoánobjectdetectioncóinputlàảnhmàuvàoutputlàvịtrícủacácđốitượngtrongảnh.Ta
thấynóbaogồm2bàitoánnhỏ:
• Xácđịnhcácboundingbox(hìnhchữnhật)quanhđốitượng.
• Vớimỗiboudingboxthìcầnphânloạixemđấylàđốitượnggì(chó,ngựa,ôtô,...)vớibao
nhiêuphầntrămchắcchắn.
Việclựachọncóbaonhiêuloạiđốitượngthìphụthuộcvàobàitoánmàtađanggiảiquyết.
BạntựhỏiliệumôhìnhCNNcógiảiquyếtđượcbàitoánobjectdetectionkhông?Vấnđềchínhlà
vìkhôngbiếttrướccóbaonhiêuđốitượngtrongảnh,nênkhôngthiếtkếđượcoutputlayerhiệuquả
=>môhìnhCNNtruyềnthốngkhônggiảiquyếtđược=>R-CNN(regionalconvolutionalneural
network)rađời.
13.2 Faster R-CNN
13.2.1 R-CNN (Region with CNN feature)
ÝtưởngthuậttoánR-CNNkháđơngiản
• Bước1:DùngSelectiveSearchalgorithmđểlấyrakhoảng2000boundingboxtronginput
màcókhảnăngchứađốitượng.
• Bước2:Vớimỗiboundingboxtaxácđịnhxemnólàđốitượngnào(người,ôtô,xeđạp,...)
Selectivesearchalgorithm
Inputcủathuậttoánlàảnhmàu,outputlàkhoảng2000regionproposal(boundingbox)màcókhả
năngchứacácđốitượng.

13.2 Faster R-CNN 195
ĐầutiênảnhđượcsegmentquathuậttoánGraphBasedImageSegmentation,vìthuậttoándựavào
lýthuyếtđồthịvàkhôngápdụngdeeplearningnênsáchkhônggiảithíchchitiết,bạncóthểđọc
theolinkởdướiđểtìmhiểuthêm.
Hình13.3:Outputsaukhithựchiệngraphbasedimagesegmentation[23]
Nhậnxét:Takhôngthểdùngmỗimàutrongoutputđểlàm1regionproposalđượcvì:
• Mỗiđốitượngtrongảnhcóthểchứanhiềuhơn1màu.
• Cácđốitượngbịchemấtmộtphầnnhưcáiđĩadướicáichénkhôngthểxácđịnhđược.
=>Cầnnhómcácvùngmàuvớinhauđểlàmregionproposal.
Tiếptheo,cácvùngmàuđượcnhómvớinhaudựatrênđộtươngđồngvềmàusắc,hướnggradient,
kíchthước,...
Cuốicùngcácregionproposalđượcxácđịnhdựatrêncácnhómvùngmàu.
Tàiliệuchobạnnàomuốnđọcthêmở
Phânloạiregionproposal
Bàitoántrởthànhphânloạiảnhchocácregionproposal.Dothuậttoánselectivesearchchotới
2000regionproposalnêncórấtnhiềuregionproposalkhôngchứađốitượngnào.Vậynêntacần
thêm1lớpbackground(khôngchứađốitượngnào).Vídụnhưhìnhdướitacó4regionproposal,ta
sẽphânloạimỗiboundingboxlàngười,ngựahaybackground.
Hình13.4:CácbướctrongRCNN[8]

196 Chương 13. Object detection với Faster R-CNN
Sauđócácregionproposalđượcresizelạivềcùngkíchthướcvàthựchiệntransferlearningvới
featureextractor,sauđócácextractedfeatuređượcchovàothuậttoánSVMđểphânloạiảnh.
Bên cạnh đó thì extracted feature cũng được dùng để dự đoán 4 offset values cho mỗi cạnh.
Ví dụ như khi region proposal chứa người nhưng chỉ có phần thân và nửa mặt, nửa mặt còn lại
khôngcótrongregionproposalđóthìoffsetvaluecóthểgiúpmởrộngregionproposalđểlấyđược
toànbộngười.
VấnđềvớiR-CNN
Hồimớixuấthiệnthìthuậttoánhoạtđộngkhátốtchovớicácthuậttoánvềcomputervisiontrước
đónhờvàoCNN,tuynhiênnóvẫncókhánhiềuhạnchế:
• Vìvớimỗiảnhtacầnphânloạicácclasscho2000regionproposalnênthờigiantrainrấtlâu.
• Khôngthểápdụngchoreal-timevìmỗiảnhtrongtestsetmấttới47sđểxửlý.
13.2.2 Fast R-CNN
Khoảng1.5nămsauđó,FastR-CNNđượcgiớithiệubởicùngtácgiảcủaR-CNN,nógiảiquyết
đượcmộtsốhạnchếcủaR-CNNđểcảithiệntốcđộ.
TươngtựnhưR-CNNthìFastR-CNNvẫndùngselectivesearchđểlấyracácregionproposal.Tuy
nhiênlànókhôngtách2000regionproposalrakhỏiảnhvàthựchiệnbàitoánimageclassification
chomỗiảnh.FastR-CNNchocảbứcảnhvàoConvNet(mộtvàiconvolutionallayer+maxpooling
layer)đểtạoraconvolutionalfeaturemap.
Sauđócácvùngregionproposalđượclấyratươngứngtừconvolutionalfeaturemap.Tiếpđóđược
Flattenvàthêm2Fullyconnectedlayer(FCs)đểdựđoánlớpcủaregionproposalvàgiátrịoffset
valuescủaboundingbox.
Hình13.5:CácbướctrongFastRCNN[7]
TuynhiênlàkíchthướccủacácregionproposalkhácnhaunênkhiFlattensẽracácvectorcókích
thướckhácnhaunênkhôngthểápdụngneuralnetworkđược.ThửnhìnlạixemởtrênR-CNNđã
xử lý nhưthế nào? Nó đãresize cácregion proposalvề cùngkíchthước trướckhi dùng transfer
learning.Tuynhiênởfeaturemaptakhôngthểresizeđược,nêntaphảicócáchgìđấyđểchuyển
cácregionproposaltrongfeaturemapvềcùngkíchthước=>RegionofInterest(ROI)poolingra
đời.

13.2 Faster R-CNN 197
RegionofInterest(ROI)pooling
ROIpoolinglàmộtdạngcủapoolinglayer.Điểmkhácsovớimaxpoolinghayaveragepoolinglà
bấtkểkíchthướccủatensorinput,ROIpoolingluônchoraoutputcókíchthướccốđịnhđượcđịnh
nghĩatrước.
Ta kí hiệu a/b là phần nguyên của a khi chia cho b và a%b là phần dư của a khi chia cho b.
Vídụ:10/3=3và10%3=1.
Gọi input của ROI pooling kích thước m*n và output có kích thước h*k (thông thường h, k
nhỏvídụ7*7).
• Tachiachiềurộngthànhhphần,(h-1)phầncókíchthướcm/h,phầncuốicókíchthướcm/h
+m%h.
• Tương tự ta chia chiều dài thành k phần, (k-1) phần có kích thước n/k, phần cuối có kích
thướcn/k+n%k.
Vídụm=n=10,h=k=3,dom/h=3vàm%h=1,nêntasẽchiachiềurộngthành3phần,2phầncó
kíchthước3,và1phầncókíchthước4.
Sauđóvớimỗikhốiđượctạorabằngcácđườngđỏvàcạnh,tathựchiệnmaxpoolinglấyra1giá
trị.

198 Chương 13. Object detection với Faster R-CNN
Hình13.6:ThựchiệnROIpooling
TacóthểthấylàkíchthướcsaukhithựchiệnROIpoolingvềđúngh*knhưtamongmuốn.
ĐánhgiáFastR-CNN
Hình13.7:SosánhthờitraintrainvàtestgiữaR-CNNvàFastR-CNN[17]
Fast R-CNN khác với R-CNN là nó thực hiện feature map với cả ảnh sau đó với lấy các region
proposal ra từ feature map, còn R-CNN thực hiện tách các region proposal ra rồi mới thực hiện
CNNtrêntừngregionproposal.DođóFastR-CNNnhanhhơnđángkểnhờtốiưuviệctínhtoán
bằngVectorization.
Tuy nhiên nhìn hình trên ở phần test time với mục Fast R-CNN thì thời gian tính region pro-
posalrấtlâuvàlàmchậmthuậttoán=>Cầnthaythếthuậttoánselectivesearch.Giờngườitanghĩ
đếnviệcdùngdeeplearningđểtạoraregionproposal=>FasterR-CNNrađời.

13.2 Faster R-CNN 199
13.2.3 Faster R-CNN
FasterR-CNNkhôngdùngthuậttoánselectivesearchđểlấyracácregionproposal,mànóthêm
mộtmạngCNNmớigọilàRegionProposalNetwork(RPN)đểtìmcácregionproposal.
Hình13.8:KiếntrúcmớiFasterR-CNN[18]
Đầutiêncảbứcảnhđượcchoquapre-trainedmodelđểlấyfeaturemap.Sauđófeaturemapđược
dùngchoRegionProposalNetworkđểlấyđượccácregionproposal.Saukhilấyđượcvịtrícác
regionproposalthìthựchiệntươngtựFastR-CNN.
RegionProposalNetwork(RPN)
InputcủaRPNlàfeaturemapvàoutputlàcácregionproposal.Tathấycácregionproposallàhình
chữnhật.

200 Chương 13. Object detection với Faster R-CNN
Màmộthìnhchữnhậtđượcxácđịnhbằng2điểmở2góc,vídụA(x_min,y_min)vàB(x_max,
y_max).Nhậnxét:
• KhiRPNdựđoántaphảirằngbuộcx_min<x_maxvày_min<y_max.
• Hơnnữacácgiátrịx,ykhidựđoáncóthểrangoàikhỏibứcảnh
=>Cầnmộtkĩthuậtmớiđểbiểudiễnregionpropsal=>Anchorrađời.
Ýtưởnglàthayvìdựđoán2góctasẽdựđoánđiểmtrungtâm(x_center,y_center)vàwidth,height
củahìnhchữnhật.Nhưvậymỗianchorđượcxácđịnhbằng4thamsố(x_center,y_center,width,
height).
Vì không sử dụng Selective search nên RPN ban đầu cần xác định các anchor box có thể là
regionproposal,sauđóquaRPNthìchỉouputnhữnganchorboxchắcchắnchứađốitượng.
Hình13.9:Vídụvềanchor[21]
Ảnhbêntráikíchthước400*600pixel,táctâmcủaanchorboxmàuxanh,cáchnhau16pixel=>
cókhoảng(400*600)/(16*16)=938tâm.Docácobjecttrongảnhcóthểcókíchthướcvàtỉlệkhác
nhaunênvớimỗitâmtađịnhnghĩa9anchorsvớikíchthước64×64,128×128,256×256,mỗi
kíchthướccó3tỉlệtươngứng:1:1,1:2và2:1.
Giống như hình bên phải với tâm ở giữa 3 kích thước ứng với màu da cam, xanh lam, xanh
lụcvàvớimỗikíchthướccó3tỉlệ.
=>Sốlượnganchorboxgiờlà938*9=8442anchors.TuynhiênsauRPNtachỉgiữlạikhoảng

13.2 Faster R-CNN 201
1000anchorsboxđểthựchiệnnhưtrongFastR-CNN.
Việc của RPN là lấy ra các region proposal giống như selective search thôi chứ không phải
làphânloạiảnh.
Mô hình RPN khá đơn giản, feature map được cho qua Conv layer 3*3, 512 kernels. Sau đó
vớimỗianchorlấyđượcởtrên,RPNthựchiện2bước:
1. Dựđoánxemanchorđấylàforeground(chứaobject)haybackground(khôngchứaobject)
2. Dựđoán4offsetvaluechox_center,y_center,width,heightchocácanchor.
Nhậnxét:córấtnhiềuanchorbịchồnglênnhaunênnon-maximasuppressionđượcdùngđểloạibỏ
cácanchorchồnglênnhau.
SaucùngdựavàophầntrămdựđoánbackgroundRPNsẽlấyNanchor(Ncóthể2000,1000,thậm
chí100vẫnchạytốt)đểlàmregionproposal.
IntersectionoverUnion(IoU)
IoUđượcsửdụngtrongbàitoánobjectdetection,đểđánhgiáxemboundingboxdựđoánđốitượng
khớpvớigroundtruththậtcủađốitượng.
Hình13.10:VídụvềIoU[11]
VídụvềhệsốIoU,nhậnxét:
• ChỉsốIoUtrongkhoảng[0,1]
• IoUcànggần1thìboundingboxdựđoáncànggầngroundtruth

202 Chương 13. Object detection với Faster R-CNN
Hình13.11:ChỉsốIoU[11]
NgoàirathìhệsốIoUcũngđượcdùngđểđánhgiáđộkhớpcủa2hìnhchữnhật.
Non-maximasuppression
ỞtrongRegionProposalNetworkđầutiêntacókhoảng9000anchorbox(tậpInput)tuynhiên
tachỉmuốngiữlại100anchor(tậpOuput)làmregionproposal.Tasẽlàmnhưsau:
• Chọnraanchorbox(A)cóxácsuấtlàforegroundlớnnhấttrongtậpInput.
• ThêmAvàotậpOuput.
• LoạibỏAvàcácanchorboxtrongtậpInputmàcóhệsốIoUvớiAlớnhơn0.5rakhỏitập
Input.
• KiểmtranếutậpInputrỗnghoặctậpOutputđủ100anchorthìdừnglại,nếukhôngquaylại
bước1.
KếtquảcủaFasterR-CNN
NhìnởhìnhtrêntathấyFasterR-CNNnhanhhơnhẳncácdòngR-CNNtrướcđó,vìvậycóthể

| 13.3 | Ứng dụng | object detection | 203 |
| ---- | -------- | ---------------- | --- |
dùngchoreal-timeobjectdetection
| 13.3 Ứng | dụng object | detection |     |
| -------- | ----------- | --------- | --- |
• Tự động điểm danh: Xác định được vị trí mặt của các học sinh và phân loại các học sinh
tronglớp.
• Hỗtrợôtôtựlái:Xácđịnhđượcvịtrívàphânloạiđượccácphươngtiệngiaothông,người
đibộ.
• Dựđoánhànhvi:Xácđịnhđượcvịtrívàphânloạingười=>trackđượcngười=>dùngRNN
đểtựđoánhànhvi.
| 13.4 Bài | tập |     |     |
| -------- | --- | --- | --- |
1. TìmcodeimplementFasterRCNNtrêngithub,downloadpre-trainedmodelvềvàchạythử
vớiảnhmới.
2. Customizedatasettùyývàdùngpre-trainedmodelởtrênđểtrainFasterRCNNvớidữliệu
mới.

|      | 14. Bài    | toán | phát | hiện biển | số xe | máy | Việt Nam |
| ---- | ---------- | ---- | ---- | --------- | ----- | --- | -------- |
| 14.1 | Lời mở đầu |      |      |           |       |     |          |
BàitoánnhậndiệnbiểnsốxeViệtNamlàmộtbàitoánkhôngcònmới,đãđượcpháttriểndựatrên
cácphươngphápxửlýảnhtruyềnthốngvàcảnhữngkỹthuậtmớisửdụngDeepLearning.Trong
bàitoánnàytôichỉpháttriểnbàitoánpháthiệnbiểnsố(mộtphầntrongbàitoánnhậndiệnbiển
số)dựatrênthuậttoánYOLO-Tinyv4vớimụcđích:
• HướngdẫnchuẩnbịdữliệuchobàitoánObjectDetection.
• HướngdẫnhuấnluyệnYOLO-TinyV4dùngdarknettrênGoogleColab.
| 14.2   | Chuẩn bị dữ | liệu    |     |     |     |     |     |
| ------ | ----------- | ------- | --- | --- | --- | --- | --- |
| 14.2.1 | Đánh giá bộ | dữ liệu |     |     |     |     |     |
TrongbàiviếttôisửdụngbộdữliệubiểnsốxemáyViệtNamchứa1750ảnh,bạnđọccóthểtảitại
đây.
Hình14.1:Ảnhbiểnsốtrongbộdữliệu
Ảnhbiểnsốxeđượctrongbộdữliệuđượcchụptừmộtcameratạivịtríkiểmsoátxeravàotrong
hầm.Dovậy:

|     | 206 |     |     |     | Chương | 14. | Bài toán phát | hiện | biển | số xe máy | Việt Nam |
| --- | --- | --- | --- | --- | ------ | --- | ------------- | ---- | ---- | --------- | -------- |
• Kíchthướccácbiểnsốxekhôngcósựđadạng,dokhoảngcáchtừcamerađếnbiểnsốxe
xấpxỉgầnbằngnhaugiữacácảnh.
• Ảnhcóđộsángthấpvàgầngiốngnhaudoảnhđượcchụptronghầmchungcư.
=>Cầnlàmđadạngbộdữliệu.
| 14.2.2 | Các | phương | pháp | tăng | sự đa | dạng | của bộ dữ | liệu |     |     |     |
| ------ | --- | ------ | ---- | ---- | ----- | ---- | --------- | ---- | --- | --- | --- |
Đadạngkíchthướccủabiểnsố
Đadạngkíchthướcbằng2cách:
• Cách1:Thunhỏkíchthướcbiểnbằngcáchthêmbiênkíchthướcngẫunhiênvàoảnhgốc,
sauđóresizeảnhbằngkíchthướcảnhbanđầu.
• Cách2:Cropảnhchứabiểnsốvớikíchthướcngẫunhiên,sauđóresizeảnhbằngkíchthước
ảnhbanđầu.
# Cách1
|     | def | add_boder(image_path, |     |     | output_path, |     | low, | high): |     |     |     |
| --- | --- | --------------------- | --- | --- | ------------ | --- | ---- | ------ | --- | --- | --- |
"""
|     |     | low: kích | thước | biên  | thấp | nhất     | (pixel) |     |     |     |     |
| --- | --- | --------- | ----- | ----- | ---- | -------- | ------- | --- | --- | --- | --- |
|     |     | hight:    | kích  | thước | biên | lớn nhất | (pixel) |     |     |     |     |
"""
|     |     | # random | các                      | kích | thước | biên  | trong khoảng | (low, | high) |     |     |
| --- | --- | -------- | ------------------------ | ---- | ----- | ----- | ------------ | ----- | ----- | --- | --- |
|     |     | top =    | random.randint(low,      |      |       | high) |              |       |       |     |     |
|     |     | bottom   | = random.randint(low,    |      |       |       | high)        |       |       |     |     |
|     |     | left =   | random.randint(low,      |      |       | high) |              |       |       |     |     |
|     |     | right    | = random.randint(low,    |      |       |       | high)        |       |       |     |     |
|     |     | image    | = cv2.imread(image_path) |      |       |       |              |       |       |     |     |
original_width, original_height = image.shape[1], image.shape[0]
|     |     | #sử dụng | hàm | của opencv |     | để thêm | biên |     |     |     |     |
| --- | --- | -------- | --- | ---------- | --- | ------- | ---- | --- | --- | --- | --- |
image = cv2.copyMakeBorder(image, top, bottom, left, right, cv2.BORDER_REPLICATE)
|     |     | #sau đó                  | resize              | ảnh | bằng | kích             | thước ban | đầu của           | ảnh |     |     |
| --- | --- | ------------------------ | ------------------- | --- | ---- | ---------------- | --------- | ----------------- | --- | --- | --- |
|     |     | image                    | = cv2.resize(image, |     |      | (original_width, |           | original_height)) |     |     |     |
|     |     | cv2.imwrite(output_path, |                     |     |      | image)           |           |                   |     |     |     |
Hình14.2:Ảnhthuđược(bênphải)saukhichạyhàmtrên

| 14.2 Chuẩn | bị dữ | liệu |     |     |     |     | 207 |
| ---------- | ----- | ---- | --- | --- | --- | --- | --- |
# Cách2
| def random_crop(image_path, |                          |     |     | out_path): |     |     |     |
| --------------------------- | ------------------------ | --- | --- | ---------- | --- | --- | --- |
| image                       | = cv2.imread(image_path) |     |     |            |     |     |     |
original_width, original_height = image.shape[1], image.shape[0]
| x_center,y_center |                     |     | = original_height//2, |              |     | original_width//2 |     |
| ----------------- | ------------------- | --- | --------------------- | ------------ | --- | ----------------- | --- |
| x_left            | = random.randint(0, |     |                       | x_center//2) |     |                   |     |
x_right = random.randint(original_width-x_center//2, original_width)
| y_top | = random.randint(0, |     |     | y_center//2) |     |     |     |
| ----- | ------------------- | --- | --- | ------------ | --- | --- | --- |
y_bottom = random.randint(original_height-y_center//2, original_width)
| # crop        | ra vùng | ảnh  | với                   | kích thước ngẫu | nhiên           |     |     |
| ------------- | ------- | ---- | --------------------- | --------------- | --------------- | --- | --- |
| cropped_image |         | =    | image[y_top:y_bottom, |                 | x_left:x_right] |     |     |
| # resize      | ảnh     | bằng | kích                  | thước ảnh ban   | đầu             |     |     |
cropped_image = cv2.resize(cropped_image, (original_width, original_height))
| cv2.imwrite(out_path, |     |     | cropped_image) |     |     |     |     |
| --------------------- | --- | --- | -------------- | --- | --- | --- | --- |
Hình14.3:Ảnhthuđược(bênphải)saukhichạyhàmtrên
Thayđổiđộsángcủaảnh
| def change_brightness(image_path, |     |     |     | output_path, |     | value): |     |
| --------------------------------- | --- | --- | --- | ------------ | --- | ------- | --- |
"""
| value: | độ sáng | thay | đổi |     |     |     |     |
| ------ | ------- | ---- | --- | --- | --- | --- | --- |
"""
img=cv2.imread(image_path)
| hsv                      | = cv2.cvtColor(img,       |               |     | cv2.COLOR_BGR2HSV) |     |     |     |
| ------------------------ | ------------------------- | ------------- | --- | ------------------ | --- | --- | --- |
| h, s,                    | v = cv2.split(hsv)        |               |     |                    |     |     |     |
| v =                      | cv2.add(v,                | value)        |     |                    |     |     |     |
| v[v                      | > 255]                    | = 255         |     |                    |     |     |     |
| v[v                      | < 0] =                    | 0             |     |                    |     |     |     |
| final_hsv                | =                         | cv2.merge((h, |     | s, v))             |     |     |     |
| img                      | = cv2.cvtColor(final_hsv, |               |     | cv2.COLOR_HSV2BGR) |     |     |     |
| cv2.imwrite(output_path, |                           |               |     | img)               |     |     |     |

| 208 |     | Chương | 14. | Bài toán phát | hiện biển | số xe máy | Việt Nam |
| --- | --- | ------ | --- | ------------- | --------- | --------- | -------- |
Hình14.4:Độsángthayđổi(bênphải)
Xoayảnh
import imutils
| def rotate_image(image_path, |     |     | range_angle, | output_path): |     |     |     |
| ---------------------------- | --- | --- | ------------ | ------------- | --- | --- | --- |
"""
| range_angle: | Khoảng | góc | quay |     |     |     |     |
| ------------ | ------ | --- | ---- | --- | --- | --- | --- |
"""
| image =                  | cv2.imread(image_path)       |           |          |              |     |     |     |
| ------------------------ | ---------------------------- | --------- | -------- | ------------ | --- | --- | --- |
| #lựa chọn                | ngẫu                         | nhiên góc | quay     |              |     |     |     |
| angle =                  | random.randint(-range_angle, |           |          | range_angle) |     |     |     |
| img_rot                  | = imutils.rotate(image,      |           |          | angle)       |     |     |     |
| cv2.imwrite(output_path, |                              |           | img_rot) |              |     |     |     |
Hình14.5:Ảnhđượcxoay(bênphải)
| 14.2.3 Gán nhãn dữ | liệu |     |     |     |     |     |     |
| ------------------ | ---- | --- | --- | --- | --- | --- | --- |
ToolgánnhãnởđâytôidùnglàlabelImg,bạnđọccóthểtảivàđọchướngdẫnsửdụngtạiđây.

14.3 Huấn luyện mô hình 209
Hình14.6:Xácđịnhvùngbiểnchứabiểnsố
LabelImg hỗ trợ gán nhãn trên cả 2 định dạng PASCAL VOC và YOLO với phần mở rộng file
annotationtươngứnglà.xmlvà.txt.
TrongbàitoánsửdụngmôhìnhYOLO,tôilưufileannotationdướidạng.txt.
Hình14.7:Nộidungtrongmộtfileannotation
Mỗidòngtrongmộtfileannotationbaogồm:<object-class><x><y><width><height>.
Trong đó: <x> <y> <width> <height> tương ứng là tọa độ trung tâm và kích thước của đối
tượng.Cácgiátrịnàyđãđượcchuẩnhóalại,dovậygiátrịluônnằmtrongđoạn[0,1].object-class
làchỉsốđánhdấucácclasses.
Lưu ý: Với bài toán có nhiều nhãn, nhiều người cùng gán nhãn thì cần thống nhất với nhau
trướcvềthứtựnhãn.Nguyênnhândotrongfileannotationchỉlưuchỉsố(0,1,3,4,...)củanhãnchứ
khônglưutênnhãn.
Saukhigánnhãnxongcácbạnđểfileannotationvàảnhtươngứngvàocùngmộtthưmục.
14.3 Huấn luyện mô hình
14.3.1 Giới thiệu về YOLO-Tinyv4 và darknet
YOLO-Tinyv4
YOLOv4làthuậttoánObjectDetection,mớiđượccôngbốtrongthờigiangầnđâyvớisựcảithiện
vềkếtquảđángkểsovớiYOLOv3.

210 Chương 14. Bài toán phát hiện biển số xe máy Việt Nam
Hình14.8:SựcảithiệncủaYOLOv4(source)
YOLOv4chokếtquảreal-timekhichạytrêncácnềntảngGPUcaocấp.Vớimụcđíchtrade-offgiữa
độchínhxácvàtốcđộđểcóthểchạytrêncácnềntảngCPUvàGPUthấphơnthìYOLO-Tinyv4
đượcrađời.
Hình14.9:YOLOv4vớiYOLO-Tinyv4(source)

14.3 Huấn luyện mô hình 211
Hình14.10:YOLO-Tinyv4trêncácnềntảng(source)
Darknet
DarknetlàmộtframeworkopensourcechuyênvềObjectDetectionđượcviếtbằngngônngữCvà
CUDA.DarknetdùngđểhuấnluyệncácmôhìnhYOLOmộtcáchnhanhchóng,dễsửdụng.
14.3.2 Cấu hình darknet
ViệccấuhìnhtrựctiếptrênGoogleColabtươngđốikhókhănvớinhữngbạnchưaquenlàmviệc
vớilinux,bêncạnhđóvấnđềdelaykếtnốigiữaGoogleColabvớidrivetrongmộtsốtrườnghợp.
Vìvậytôisẽhướngdẫncácbạncấuhìnhtrênmáycánhân,xongnénthànhfile.zip,sauđóđẩylên
GoogleDrive.
Việccấuhìnhtrảiquacácbước:
Bước1:Clonedarknetvềmáy.
Hình14.11:Nộidungtrongthưmụcvừaclonevề.
Bước2:SửafileMakefiletrongthưmụcvừaclonevề.

212 Chương 14. Bài toán phát hiện biển số xe máy Việt Nam
Hình14.12:Sửamộtvàidòngđầutrongfile.
TrongtrườnghợphuấnluyệnmôhìnhtrênGPUcóTensorCoresthìbạnđọccóthểsửa"CUDNN_HALF=1"
đểtăngtốcđộhuấnluyện.TrênGoogleColabcóhỗtrợGPUTeslaT4,làGPUcókiếntrúcmới
nhấttrênColabvàcóTensorCores.Vìvậy,trongtrườnghợpchắcchắnsẽcóđượcGPUTeslaT4
thìbạnđọccóthểsửa"CUDNN_HALF=1".
Bước3:Tạofileyolo-tinyv4-obj.cfg.
Tạofileyolo-tinyv4-obg.cfgvớinộidungtươngtựfileyolov4-tiny.cfgtrongthưmụcdarknet/cfg,
sauđóchỉnhsửmộtsốdòng:
• Dòng6:Thayđổibatch=64.Nghĩalà:batch=sốảnh(cảfileannotation)đượcđưavàohuấn
luyệntrongmộtbatch.
• Dòng7:Thayđổisubdivisions=16.Trongmộtbatchđượcchiathànhnhiềublock,mỗiblock
chứa batch/subdivisions ảnh được đưa vào GPU xử lý tại một thời điểm. Weights của mô
hìnhđượcupdatesaumỗibatch.
• Dòng20:Thayđổimax_batches=classes*2000,khôngnhỏhơnsốảnhtrongtậphuấnluyện,
vàkhôngnhỏhơn6000(theođây).VD:max_batches=6000
• Dòng 22: Thay đổi steps= 80%, 90% max_batches. VD: steps=4800,5400. Sau khi huấn
luyệnđược80%,90%max_batches,learning_ratesẽđượcnhânvớimộttỷlệ(dòng23trong
file),mặcđịnhlà0.1.
• Thayđổiclasses=1trongmỗilayer[yolo],dòng217,266.
• Thayđổifilterstrongmỗilayer[convolutional]trướclayer[yolo]theocôngthứcfilters=(số
class+5)*3.Trongbàitoánnàyfilters=18.
Chitiếtýnghĩacủacácthamsốtrongfilecfg,bạnđọccóthểxemtạiđây.
Bước4:Tạofileobj.nameschứatêncủacácclass,sauđólưutrongthưmụcdarknet/data.
Hình14.13:Nộidungfileobj.names

| 14.3 | Huấn luyện | mô hình |     | 213 |
| ---- | ---------- | ------- | --- | --- |
Bước5:Tạofileobj.data,sauđólưutrongthưmụcdarknet/data.
Hình14.14:Nộidungfileobj.data
Bước6:Đưatoànbộthưmụcchứaảnhvàfileannotationởtrênvàothưmụcdarknet/data.
Bước 7: Download pre-trained weights của YOLO-Tinyv4 tại đây, lưu trong thư mục dark-
net.
Bước8:Nénthưmụcdarknetthànhfiledarknet.zip,sauđóđưalênGoogleDrive.
| 14.3.3 Huấn | luyện model | trên colab |     |     |
| ----------- | ----------- | ---------- | --- | --- |
Đểthựcthicáclệnhcommandlinetrongcolabsửdụngthêm!trướcmỗicâulệnh.
KiểmtracấuhìnhGPUdùngcommandline:!nvidia-smi
Hình14.15:GPUđượccungcấplàTeslaP100
#Sau khi mount với drive. Chuyển đến thư mục chứa file darknet.zip vừa tải lên
| #Ví   | dụ tôi để       | ở thư mục gốc của | Google Drive |     |
| ----- | --------------- | ----------------- | ------------ | --- |
| cd    | drive/My\ Drive |                   |              |     |
| #Giải | nén file        | darknet.zip       |              |     |
!unzip darknet.zip
| #Chuyển | đến thư | mục darknet |     |     |
| ------- | ------- | ----------- | --- | --- |
cd darknet

| 214      |            | Chương |     | 14. Bài | toán phát | hiện biển | số xe máy | Việt Nam |
| -------- | ---------- | ------ | --- | ------- | --------- | --------- | --------- | -------- |
| #Tạo thư | mục backup | để lưu | lại | weights | khi huấn  | luyện     |           |          |
#Tên thư mục phải trùng với link folder backup trong file obj.data trên
| !mkdir     | backup                    |           |        |      |                  |     |     |     |
| ---------- | ------------------------- | --------- | ------ | ---- | ---------------- | --- | --- | --- |
| #Tạo file  | train.txt,                | valid.txt |        | theo | đoạn code        |     |     |     |
| import     | os                        |           |        |      |                  |     |     |     |
| import     | numpy as np               |           |        |      |                  |     |     |     |
| #"obj"     | là tên thư                | mục chứa  | cả ảnh | và   | file annotation. |     |     |     |
| lst_files  | = os.listdir("data/obj/") |           |        |      |                  |     |     |     |
| lst_images | = []                      |           |        |      |                  |     |     |     |
| for file   | in lst_files:             |           |        |      |                  |     |     |     |
| if ".txt"  | not in                    | file:     |        |      |                  |     |     |     |
lst_images.append(file)
| #Tách                           | 200 ảnh ra                     | làm tập validation |       |                  |                  |      |     |     |
| ------------------------------- | ------------------------------ | ------------------ | ----- | ---------------- | ---------------- | ---- | --- | --- |
| random_idx                      | = np.random.randint(0,         |                    |       | len(lst_images), |                  | 200) |     |     |
| #Tạo file                       | train.txt                      | được đặt           | trong | thư              | mục darknet/data |      |     |     |
| with open("data/train.txt","w") |                                |                    |       | as f:            |                  |      |     |     |
| for                             | idx in range(len(lst_images)): |                    |       |                  |                  |      |     |     |
| if                              | idx not in                     | random_idx:        |       |                  |                  |      |     |     |
f.write("data/obj/"+lst_images[idx]+"\n")
| #Tạo file                       | valid.txt          | được đặt | trong | thư   | mục darknet/data |     |     |     |
| ------------------------------- | ------------------ | -------- | ----- | ----- | ---------------- | --- | --- | --- |
| with open("data/valid.txt","w") |                    |          |       | as f: |                  |     |     |     |
| for                             | idx in random_idx: |          |       |       |                  |     |     |     |
f.write("data/obj/"+lst_images[idx]+"\n")
#Biên dịch darknet (chỉ cần biên dịch một lần, lần sau dùng bỏ qua bước này)
!make
| #Phân  | quyền thực   | thi module | darknet |     |     |     |     |     |
| ------ | ------------ | ---------- | ------- | --- | --- | --- | --- | --- |
| !chmod | +x ./darknet |            |         |     |     |     |     |     |
Bắtđầuquátrìnhhuấnluyệnsửdụngcommandline:
!./darknet detector train data/obj.data yolo-tinyv4-obj.cfg yolov4-tiny.conv.29 -map \
| -dont_show | > yolotinv4_lisenceplate.log |     |     |     |     |     |     |     |
| ---------- | ---------------------------- | --- | --- | --- | --- | --- | --- | --- |
Cúpháptổngquátđểhuấnluyện:
!./darknet detector train [data config file] [model config file] [pre-trained weights]
| -map > | [file log | saved] |     |     |     |     |     |     |
| ------ | --------- | ------ | --- | --- | --- | --- | --- | --- |
-map:DùngđểhiểnthịmAPđượctínhtrêntậpvalidation.
Nếu bạn gặp lỗi: CUDA Error: out of memory: File exists thì hãy quay lại sửa subdivisions=32
trongfileyolo-tinyv4-obj.cfg

14.4 Dự đoán 215
Theodõiquátrìnhhuấnluyện
Quátrìnhhuấnluyệnsẽđượclưuvàofileyolotinv4_lisenceplate.log,ngoàiradarknettựđộngtạo
raảnhchart.pnglưutrongthưmụcdarknetvàđượccậpnhậtliêntụcđểtheodõitrựctiếpthôngsố
củaquátrìnhhuấnluyện.
Hình14.16:chart.png
Nhậnxét:Quátrìnhhuấnluyệnhộitụrấtnhanh.Vìvậycóthểdừngsớmsau2000batches.
14.4 Dự đoán
Saukhihuấnluyệnxong,toànbộweightssẽđượclưutrongfolderbackup.
#Danh sách các weights được lưu
!ls backup/

| 216 |     | Chương | 14. Bài | toán phát | hiện biển | số xe máy | Việt Nam |
| --- | --- | ------ | ------- | --------- | --------- | --------- | -------- |
Đểdựbáomộtbứcảnhsửdụngcúpháp:
!./darknet detector test [data config file] [model config file] [best-weights]
| [image                              | path]    |                    |     |                     |     |     |     |
| ----------------------------------- | -------- | ------------------ | --- | ------------------- | --- | --- | --- |
| #cụ thể                             | như sau  |                    |     |                     |     |     |     |
| !./darknet                          | detector | test data/obj.data |     | yolo-tinyv4-obj.cfg |     | \   |     |
| backup/yolo-tinyv4-obj_best.weights |          |                    |     | test1.jpg           |     |     |     |
Kếtquảdựđoánđượclưuthànhfilepredictions.jpg
| #Hàm sau | được dùng | để hiển thị | kết quả | dự đoán | lên colab |     |     |
| -------- | --------- | ----------- | ------- | ------- | --------- | --- | --- |
def show(path):
| import | cv2                |     |     |     |     |     |     |
| ------ | ------------------ | --- | --- | --- | --- | --- | --- |
| import | matplotlib.pyplot  | as  | plt |     |     |     |     |
| image  | = cv2.imread(path) |     |     |     |     |     |     |
original_width, original_height = image.shape[1], image.shape[0]
resized_image = cv2.resize(image, (2*original_width, 2*original_height)\
| , interpolation |     | = cv2.INTER_CUBIC) |     |     |     |     |     |
| --------------- | --- | ------------------ | --- | --- | --- | --- | --- |
resized_image = cv2.cvtColor(resized_image, cv2.COLOR_BGR2RGB)
plt.figure(figsize=(20,10))
plt.axis("off")
plt.imshow(resized_image)
plt.show()
show("predictions.jpg")
Hình14.17:Kếtquảdựđoán
Codevàdatasetđãgánnhãnmọingườicóthểlấyởđây.

|          | 15. Image  | segmentation | với U-Net |
| -------- | ---------- | ------------ | --------- |
| 15.1 Bài | toán image | segmentation |           |
Bàitrướcbạnđãđượcgiớithiệuvềobjectdetection,đitìmcácboundingboxquanhcácđốitượng
trongảnhvàsauđóphânloạicácboundingbox.Tuynhiênlàcácboundingboxthìkhôngbiểuthị
đượcđúnghìnhdạngcủađốitượngvàcónhiềunhiễuởtrongboundingboxđấyvídụnhưtrong
boundingboxmàuđỏcócảmộtphầncủacâythôngcũngnhưcáigối=>Imagesegmentationra
đờiđểchiaảnhthànhnhiềuvùngkhácnhauhaytìmđượcđúnghìnhdạngcủacácđốitượng.
Hình15.1:Sosánhobjectdetectionvàsegmentation[4]

218 Chương 15. Image segmentation với U-Net
Cùngthửlấyvídụtạisaocầnimagesegmentationnhé.Ungthưlàmộtcănbệnhhiểmnghèovà
cầnđượcpháthiệnsớmđểđiềutrị.Vìhìnhdạngcủacáctếbàoungthưlàmộttrongnhữngyếutố
quyếtđịnhđộáctínhcủabệnh,nêntacầnimagesegmentationđểbiếtđượcchínhxáchìnhdạng
củacáctếbàoungthưđểcócácchẩnđoánxácđịnh.Rõràngobjectdetectionởđâykhônggiải
quyếtđượcvấnđề.
Hình15.2:Vídụvềsegmentation[15]
15.1.1 Phân loại bài toán image segmentation
Bàitoánimagesegmentationđượcchiaralàm2loại:
• Semanticsegmentation:Thựchiệnsegmentvớitừnglớpkhácnhau,vídụ:tấtcảngườilà1
lớp,tấtcảôtôlà1lớp.
• Instancesegmentation:Thựchiệnsegmentvớitừngđốitượngtrongmộtlớp.Vídụcó3
ngườitrongảnhthìsẽcó3vùngsegmentkhácnhauchomỗingười.
Hình15.3:Phânloạisemanticsegmentationvàinstancesegmentation[27]
Cần áp dụng kiểu segmentation nào thì phụ thuộc vào bài toán. Ví dụ: cần segment người trên

15.1 Bài toán image segmentation 219
đườngchoôtôtựlái,thìcóthểdùngsematicsegmentationvìkhôngcầnthiếtphảiphânbiệtaivới
ai,nhưngnếucầntheodõimọihànhvicủamọingườitrênđườngthìcầninstancesegmentationthì
cầnphânbiệtmọingườivớinhau.
15.1.2 Ứng dụng bài toán segmentation
Ôtôtựlái
Segmentationdùngđểxácđịnhđường,cácxeôtô,ngườiđibộ,...đểhỗtrợchoôtôtựlái
Chẩnđoántrongyhọc
Segmentationđượcứngdụngrấtnhiềutrongyhọcđểhỗtrợviệcchẩnđoánbệnh.Vídụphântích
ảnhX-quang.
Hình15.4:Ứngdụngsegmentation[16]

220 Chương 15. Image segmentation với U-Net
15.2 Mạng U-Net với bài toán semantic segmentation
Nhưtrongbàixửlýảnhtađãbiếtthìảnhbảnchấtlàmộtmatrậncủacácpixel.Trongbàitoán
imagesegmentation,tacầnphânloạimỗipixeltrongảnh.Vídụnhưtronghìnhtrênvớisematic
segmentation,vớimỗipixeltrongảnhtacầnxácđịnhxemnólàbackgroundhaylàngười.Thêm
nữalàảnhinputvàoutputcócùngkíchthước.
U-Net được phát triển bởi Olaf Ronneberger et al. để dùng cho image segmentation trong y
học.Kiếntrúccó2phầnđốixứngnhauđượcgọilàencoder(phầnbêntrái)vàdecoder(phầnbên
phải).
15.2.1 Kiến trúc mạng U-Net
Hình15.5:MạngU-Net[20]
Nhậnxét:
• ThựcraphầnencoderchỉlàConvNetbìnhthường(conv,maxpool)vớiquytắcquenthuộc
từbàiVGG,cáclayersauthìwidth,heightgiảmnhưngdepthtăng.
• Phầndecodercómụcđíchlàkhôiphụclạikíchthướccủaảnhgốc,tathấycóup-convlạ.
Convvớistride>1thìđểgiảmkíchthướccủaảnhgiốngnhưmaxpool,thìup-convdùngđể
tăngkíchthướccủaảnh.
• Bạnthấycácđườngmàuxám,nónốilayertrướcvớilayerhiệntạiđượcdùngrấtphổbiến

15.2 Mạng U-Net với bài toán semantic segmentation 221
trongcácCNNngàynaynhưDenseNetđểtránhvanishinggradientcũngnhưmangđượccác
thôngtincầnthiếttừlayertrướctớilayersau.
Lossfunction
Vìbàitoánlàphânloạichomỗipixelnênlossfunctionsẽlàtổngcross-entropylosschomỗipixel
trongtoànbộbứcảnh.
Transposedconvolution
Hìnhởtrêncókíchthướclà6*6,hìnhởdướicókíchthướclà4*4,kernelcókíchthước3*3.
Nếu ta thực hiện phép tính convolution với input là hình ở trên, padding = 0, stride = 1 và
kernel3*3thìouputsẽlàhìnhởdưới.
Phéptínhtransposedconvolutionthìsẽngượclại,inputlàhìnhởdưới,padding=0,stride=1và
kernel3*3thìoutputsẽlàhìnhởtrên.Cácôvuôngởhìnhtrênbịđèlênnhauthìsẽđượccộngdồn.
Cácquytắcvềstridevàpaddingthìtươngtựvớiconvolution.
Mọingườicóthểxemthêmởđây.
15.2.2 Code
Nhậnxét:
• Đâylàphầncodeđểtạomodel,môhìnhencodervàdecoderđốixứngnhauhoàntoàn.
• Cácconvlayerđềudùng3*3vàpaddinglàsameđểgiữnguyênkíchthước.
• Maxpoolingkíchthước2*2,mỗilầnpoolingwidth,heightgiảm1nửa,nhưnglayersauđó
depthtănggấpđôi.
• Upsamplingkíchthước2*2,mỗilầnpoolingwidth,heighttănggấpđôi,nhưnglayersauđó
depthgiảmmộtnửa.
• Concatenatedùngđểnốilayerđốixứngởencodervớilayerhiệntạicócùngkíchthước.
• Dropoutcũngđượcsửdụngđểtránhoverfitting

| 222 |     |     | Chương | 15. Image | segmentation | với U-Net |
| --- | --- | --- | ------ | --------- | ------------ | --------- |
• Reluactivationđượcdùngtrongcáclayertrừoutputlayerdùngsigmoid.
• Nhưbạnbiếtsigmoiddùngchobinaryclassificationtuynhiênnếubạnoutputranhiềuragiá
trị(vídụcả1matrậntrongbàinày)vàđểlosslàbinary_crossentropythìKerassẽhiểuloss
functionlàtổngcủabinary_crossentropycủatừngpixeltrongảnh.
| inputs | = Input(input_size) |     |     |     |     |     |
| ------ | ------------------- | --- | --- | --- | --- | --- |
conv1 = Conv2D(64, 3, activation = 'relu', padding = 'same', \
| kernel_initializer |              | = 'he_normal')(inputs) |         |         |         |     |
| ------------------ | ------------ | ---------------------- | ------- | ------- | ------- | --- |
|                    |              |                        | 'relu', |         | 'same', |     |
| conv1              | = Conv2D(64, | 3, activation          | =       | padding | =       | \   |
'he_normal')(conv1)
| kernel_initializer |                              | =             |            |         |         |     |
| ------------------ | ---------------------------- | ------------- | ---------- | ------- | ------- | --- |
| pool1              | = MaxPooling2D(pool_size=(2, |               | 2))(conv1) |         |         |     |
|                    |                              |               | 'relu',    |         | 'same', |     |
| conv2              | = Conv2D(128,                | 3, activation | =          | padding | =       | \   |
'he_normal')(pool1)
| kernel_initializer |     | =   |     |     |     |     |
| ------------------ | --- | --- | --- | --- | --- | --- |
conv2 = Conv2D(128, 3, activation = 'relu', padding = 'same', \
| kernel_initializer |                              | = 'he_normal')(conv2) |            |     |     |     |
| ------------------ | ---------------------------- | --------------------- | ---------- | --- | --- | --- |
| pool2              | = MaxPooling2D(pool_size=(2, |                       | 2))(conv2) |     |     |     |
conv3 = Conv2D(256, 3, activation = 'relu', padding = 'same', \
| kernel_initializer |               | = 'he_normal')(pool2) |         |         |         |     |
| ------------------ | ------------- | --------------------- | ------- | ------- | ------- | --- |
|                    |               |                       | 'relu', |         | 'same', |     |
| conv3              | = Conv2D(256, | 3, activation         | =       | padding | =       | \   |
'he_normal')(conv3)
| kernel_initializer |                              | =   |            |     |     |     |
| ------------------ | ---------------------------- | --- | ---------- | --- | --- | --- |
| pool3              | = MaxPooling2D(pool_size=(2, |     | 2))(conv3) |     |     |     |
conv4 = Conv2D(512, 3, activation = 'relu', padding = 'same', \
'he_normal')(pool3)
| kernel_initializer |     | =   |     |     |     |     |
| ------------------ | --- | --- | --- | --- | --- | --- |
conv4 = Conv2D(512, 3, activation = 'relu', padding = 'same', \
| kernel_initializer |                              | = 'he_normal')(conv4) |            |     |     |     |
| ------------------ | ---------------------------- | --------------------- | ---------- | --- | --- | --- |
| drop4              | = Dropout(0.5)(conv4)        |                       |            |     |     |     |
| pool4              | = MaxPooling2D(pool_size=(2, |                       | 2))(drop4) |     |     |     |
conv5 = Conv2D(1024, 3, activation = 'relu', padding = 'same', \
'he_normal')(pool4)
| kernel_initializer |     | =   |     |     |     |     |
| ------------------ | --- | --- | --- | --- | --- | --- |
conv5 = Conv2D(1024, 3, activation = 'relu', padding = 'same', \
| kernel_initializer |                       | = 'he_normal')(conv5) |     |     |     |     |
| ------------------ | --------------------- | --------------------- | --- | --- | --- | --- |
| drop5              | = Dropout(0.5)(conv5) |                       |     |     |     |     |
up6 = Conv2D(512, 2, activation = 'relu', padding = 'same', \
'he_normal')(UpSampling2D(size
| kernel_initializer |                            | =   |      |      | = (2,2))(drop5)) |     |
| ------------------ | -------------------------- | --- | ---- | ---- | ---------------- | --- |
| merge6             | = concatenate([drop4,up6], |     | axis | = 3) |                  |     |
conv6 = Conv2D(512, 3, activation = 'relu', padding = 'same', \
| kernel_initializer |               | = 'he_normal')(merge6) |         |         |         |     |
| ------------------ | ------------- | ---------------------- | ------- | ------- | ------- | --- |
|                    |               |                        | 'relu', |         | 'same', |     |
| conv6              | = Conv2D(512, | 3, activation          | =       | padding | =       | \   |
'he_normal')(conv6)
| kernel_initializer |             | =             |         |         |         |     |
| ------------------ | ----------- | ------------- | ------- | ------- | ------- | --- |
|                    |             |               | 'relu', |         | 'same', |     |
| up7 =              | Conv2D(256, | 2, activation | =       | padding | =       | \   |
'he_normal')(UpSampling2D(size
| kernel_initializer |                            | =   |      |      | = (2,2))(conv6)) |     |
| ------------------ | -------------------------- | --- | ---- | ---- | ---------------- | --- |
| merge7             | = concatenate([conv3,up7], |     | axis | = 3) |                  |     |
conv7 = Conv2D(256, 3, activation = 'relu', padding = 'same', \
'he_normal')(merge7)
| kernel_initializer |     | =   |     |     |     |     |
| ------------------ | --- | --- | --- | --- | --- | --- |
conv7 = Conv2D(256, 3, activation = 'relu', padding = 'same', \
| kernel_initializer |     | = 'he_normal')(conv7) |     |     |     |     |
| ------------------ | --- | --------------------- | --- | --- | --- | --- |

| 15.2 Mạng | U-Net       | với bài | toán       | semantic | segmentation |         |         |     | 223 |
| --------- | ----------- | ------- | ---------- | -------- | ------------ | ------- | ------- | --- | --- |
|           |             |         |            |          | 'relu',      |         | 'same', |     |     |
| up8 =     | Conv2D(128, | 2,      | activation | =        |              | padding | =       | \   |     |
kernel_initializer = 'he_normal')(UpSampling2D(size = (2,2))(conv7))
| merge8 | = concatenate([conv2,up8], |     |            |     | axis    | = 3)    |         |     |     |
| ------ | -------------------------- | --- | ---------- | --- | ------- | ------- | ------- | --- | --- |
|        |                            |     |            |     | 'relu', |         | 'same', |     |     |
| conv8  | = Conv2D(128,              | 3,  | activation |     | =       | padding | =       | \   |     |
'he_normal')(merge8)
| kernel_initializer |     | =   |     |     |     |     |     |     |     |
| ------------------ | --- | --- | --- | --- | --- | --- | --- | --- | --- |
conv8 = Conv2D(128, 3, activation = 'relu', padding = 'same', \
| kernel_initializer |            | =             | 'he_normal')(conv8) |           |     |         |           |     |     |
| ------------------ | ---------- | ------------- | ------------------- | --------- | --- | ------- | --------- | --- | --- |
| up9 =              | Conv2D(64, | 2, activation |                     | = 'relu', |     | padding | = 'same', | \   |     |
kernel_initializer = 'he_normal')(UpSampling2D(size = (2,2))(conv8))
| merge9             | = concatenate([conv1,up9], |     |                      |     | axis    | = 3)    |         |     |     |
| ------------------ | -------------------------- | --- | -------------------- | --- | ------- | ------- | ------- | --- | --- |
|                    |                            |     |                      |     | 'relu', |         | 'same', |     |     |
| conv9              | = Conv2D(64,               | 3,  | activation           | =   |         | padding | =       | \   |     |
| kernel_initializer |                            | =   | 'he_normal')(merge9) |     |         |         |         |     |     |
|                    |                            |     |                      |     | 'relu', |         | 'same', |     |     |
| conv9              | = Conv2D(64,               | 3,  | activation           | =   |         | padding | =       | \   |     |
'he_normal')(conv9)
| kernel_initializer |     | =   |     |     |     |     |     |     |     |
| ------------------ | --- | --- | --- | --- | --- | --- | --- | --- | --- |
conv9 = Conv2D(2, 3, activation = 'relu', padding = 'same', \
| kernel_initializer |     | =   | 'he_normal')(conv9) |     |     |     |     |     |     |
| ------------------ | --- | --- | ------------------- | --- | --- | --- | --- | --- | --- |
'sigmoid')(conv9)
| conv10 | = Conv2D(1,   | 1,  | activation | =      |     |         |     |     |     |
| ------ | ------------- | --- | ---------- | ------ | --- | ------- | --- | --- | --- |
| model  | = Model(input | =   | inputs,    | output | =   | conv10) |     |     |     |
'binary_crossentropy',
| model.compile(optimizer |                 |     | = Adam(lr |     | = 1e-4), | loss | =   |     | \   |
| ----------------------- | --------------- | --- | --------- | --- | -------- | ---- | --- | --- | --- |
| metrics                 | = ['accuracy']) |     |           |     |          |      |     |     |     |
Ngoàirathìảnhcũngđượcscalevề[0,1]vàmaskcũngđưavề0và1vớibàitoánsegmentationchỉ
gồm1lớpvàbackground
| img =     | img / 255 |     |     |     |     |     |     |     |     |
| --------- | --------- | --- | --- | --- | --- | --- | --- | --- | --- |
| mask =    | mask /255 |     |     |     |     |     |     |     |     |
| mask[mask | > 0.5]    | = 1 |     |     |     |     |     |     |     |
| mask[mask | <= 0.5]   | = 0 |     |     |     |     |     |     |     |
Bêncạnhđóthìdataaugmentationcũngđượcsửdụngđểtănglượngảnhchotrainingset
| data_gen_args |     | = dict(rotation_range=0.2, |     |     |     |     |     |     |     |
| ------------- | --- | -------------------------- | --- | --- | --- | --- | --- | --- | --- |
width_shift_range=0.05,
height_shift_range=0.05,
shear_range=0.05,
zoom_range=0.05,
horizontal_flip=True,
fill_mode='nearest')
Kếtquảsaukhitrainmodel

| 224 | Chương | 15. Image segmentation | với U-Net |
| --- | ------ | ---------------------- | --------- |
15.3 Bài tập
1. ĐọcvàhiểucodeU-Netởlinktrêngithub.
2. TựtìmbộdatasetmớivềsegmentationảnhvàchạytrêncodeU-Net.

VII
| Recurrent |     | Neural |     | Network |     |     |
| --------- | --- | ------ | --- | ------- | --- | --- |
16
|     |     | Recurrent | neural | network | ........... | 227 |
| --- | --- | --------- | ------ | ------- | ----------- | --- |
16.1 RecurrentNeuralNetworklàgì?
16.2 MôhìnhbàitoánRNN
16.3 Bàitập
|     | 17  | Long short | term | memory | (LSTM) |     |
| --- | --- | ---------- | ---- | ------ | ------ | --- |
|     |     |            |      |        | .....  | 233 |
17.1 GiớithiệuvềLSTM
17.2 MôhìnhLSTM
17.3 LSTMchốngvanishinggradient
17.4 Bàitập
|     | 18  | Ứng dụng | thêm | mô tả cho | ảnh ...... | 237 |
| --- | --- | -------- | ---- | --------- | ---------- | --- |
18.1 Ứngdụng
18.2 Dataset
18.3 Phântíchbàitoán
18.4 Cácbướcchitiết
18.5 Pythoncode
|     | 19  | Seq2seq | và attention |                 |     |     |
| --- | --- | ------- | ------------ | --------------- | --- | --- |
|     |     |         |              | ............... |     | 257 |
19.1 Giớithiệu
19.2 Môhìnhseq2seq
19.3 Cơchếattention

16. Recurrent neural network
Deeplearningcó2môhìnhlớnlàConvolutionalNeuralNetwork(CNN)chobàitoáncóinputlà
ảnhvàRecurrentneuralnetwork(RNN)chobàitoándữliệudạngchuỗi(sequence).Tôiđãgiới
thiệuvềConvolutionalNeuralNetwork(CNN)vàcácứngdụngcủadeeplearningtrongcomputer
visionbaogồm:classification,objectdetection,segmentation.Cóthểnóilàtươngđốiđầyđủcác
dạngbàitoánliênquanđếnCNN.BàinàytôisẽgiớithiệuvềRNN.
16.1 Recurrent Neural Network là gì?
Bàitoán:Cầnphânloạihànhđộngcủangườitrongvideo,inputlàvideo30s,outputlàphânloại
hànhđộng,vídụ:đứng,ngồi,chạy,đánhnhau,bắnsúng,...
Khi xử lý video ta hay gặp khái niệm FPS (frame per second) tức là bao nhiêu frame (ảnh)
mỗigiây.Vídụ1FPSvớivideo30stứclàlấyratừvideo30ảnh,mỗigiâymộtảnhđểxửlý.
Ta dùng 1 FPS cho video input ở bài toán trên, tức là lấy ra 30 ảnh từ video, ảnh 1 ở giây 1,
ảnh2ởgiây2,...ảnh30ởgiây30.Bâygiờinputlà30ảnh:ảnh1,ảnh2,...ảnh30vàoutputlàphân
loạihànhđộng.Nhậnxét:
• Cácảnhcóthứtự:ảnh1xảyratrướcảnh2,ảnh2xảyratrướcảnh3,...Nếutađảolộncác
ảnhthìcóthểthayđổinộidungcủavideo.Vídụ:nộidungvideolàcảnhbắnnhau,thứtự
đúnglàAbắntrúngngườiBvàBchết,nếutađảothứtựảnhthànhngườiBchếtxongAmới
bắnthìrõràngbâygiờAkhôngphảilàkẻgiếtngười=>nộidungvideobịthayđổi.
• TacóthểdùngCNNđểphânloại1ảnhtrong30ảnhtrên,nhưngrõrànglà1ảnhkhôngthể
môtảđượcnộidungcủacảvideo.Vídụ:Cảnhngườicướpđiệnthoại,nếutachỉdùng1ảnh
làngườiđấycầmđiệnthoạilúccướpxongthìtakhôngthểbiếtđượccảhànhđộngcướp.
=>Cầnmộtmôhìnhmớicóthểgiảiquyếtđượcbàitoánvớiinputlàsequence(chuỗiảnh1->30)
=>RecurrentNeuralNetwork(RNN)rađời.

228 Chương 16. Recurrent neural network
16.1.1 Dữ liệu dạng sequence
Dữliệucóthứtựnhưcácảnhtáchtừvideoởtrênđượcgọilàsequence,time-seriesdata.
Trong bài toán dự đoán đột quỵ tim cho bệnh nhân bằng các dữ liệu tim mạch khám trước
đó.Inputlàdữliệucủanhữnglầnkhámtrướcđó,vídụi1làlầnkhámtháng1,i2làlầnkhámtháng
2,...i8làlầnkhámtháng8.(i1,i2,..i8)đượcgọilàsequencedata.RNNsẽhọctừinputvàdựđoán
xembệnhnhâncóbịđộtquytimhaykhông.
Ví dụ khác là trong bài toán dịch tự động với input là 1 câu, ví dụ "tôi yêu Việt Nam" thì vị
trícáctừvàsựxắpxếpcựckìquantrọngđếnnghĩacủacâuvàdữliệuinputcáctừ[’tôi’,’yêu’,
’việt’,’nam’]đượcgọilàsequencedata.Trongbàitoánxửlýngônngữ(NLP)thìkhôngthểxử
lý cả câu được và người ta tách ra từng từ (chữ) làm input, giống như trong video người ta
táchracácảnh(frame)làminput.
16.1.2 Phân loại bài toán RNN
Hình16.1:CácdạngbàitoánRNN
Onetoone:mẫubàitoánchoNeuralNetwork(NN)vàConvolutionalNeuralNetwork(CNN),1
inputvà1output,vídụvớibàitoánphânloạiảnhMNISTinputlàảnhvàoutputlàảnhđấylàsốnào.
Onetomany:bàitoáncó1inputnhưngnhiềuoutput,vídụvớibàitoáncaptionchoảnh,inputlà1
ảnhnhưngoutputlànhiềuchữmôtảchoảnhđấy,dướidạngmộtcâu.
Hình16.2:Vídụimagecaptioning[10]

| 16.2 | Mô hình | bài toán RNN | 229 |
| ---- | ------- | ------------ | --- |
Manytoone:bàitoáncónhiềuinputnhưngchỉcó1output,vídụbàitoánphânloạihànhđộng
trongvideo,inputlànhiềuảnh(frame)táchratừvideo,ouptutlàhànhđộngtrongvideo
Manytomany:bàitoáncónhiềuinputvànhiềuoutput,vídụbàitoándịchtừtiếnganhsangtiếng
việt,inputlà1câugồmnhiềuchữ:"IloveVietnam"vàoutputcũnglà1câugồmnhiềuchữ"Tôi
yêuViệtNam".Đểýlàđộdàisequencecủainputvàoutputcóthểkhácnhau.
| 16.1.3 Ứng | dụng | bài toán RNN |     |
| ---------- | ---- | ------------ | --- |
Vềcơbảnnếubạnthấysequencedatahaytime-seriesdatavàbạnmuốnápdụngdeeplearningthì
bạnnghĩngayđếnRNN.DướiđâylàmộtsốứngdụngcủaRNN:
• Speechtotext:Chuyểngiọngnóisangtext.
• Sentimentclassification:Phânloạibìnhluậncủangườidùng,tíchcựchaytiêucực.
• Machinetranslation:Bàitoándịchtựđộnggiữacácngônngữ.
• Videorecognition:Nhậndiệnhànhđộngtrongvideo.
• Heartattack:Dựđoánđộtquỵtim.
| 16.2 Mô   | hình bài | toán RNN |     |
| --------- | -------- | -------- | --- |
| 16.2.1 Mô | hình RNN |          |     |
Bàitoán:Nhậndiệnhànhđộngtrongvideo30s.ĐâylàdạngbàitoánmanytoonetrongRNN,tức
nhiềuinputvà1output.
Input ta sẽ tách video thành 30 ảnh (mỗi giây một ảnh). Các ảnh sẽ được cho qua pretrained
modelCNNđểlấyracácfeature(featureextraction)vectorcókíchthướcn*1.Vectortươngứng
| vớiảnhởgiâythứilàx. |     | i   |     |
| ------------------- | --- | --- | --- |
Outputlàvectorcókíchthướcd*1(dlàsốlượnghànhđộngcầnphânloại),softmaxfunctionđược
sửdụngnhưtrongbàiphânloạiảnh.
Hình16.3:MôhìnhRNNchobàitoán.
Tacó:
• Môhìnhcó30inputvà1output,cácinputđượcchovàomodelđúngvớithứtựảnhtrong
|     | videox | ,x ,...x . |     |
| --- | ------ | ---------- | --- |
|     |        | 1 2 30     |     |

| 230 |     |     | Chương | 16. Recurrent | neural network |
| --- | --- | --- | ------ | ------------- | -------------- |
• Mỗihìnhtrònđượcgọilà1state,statetcóinputlàx t vàs t−1 (outputcủastatetrước);output
làs = f(U∗x +W∗s ).flàactivationfunctionthườnglàTanhhoặcReLU.
| t   | t t−1 |     |     |     |     |
| --- | ----- | --- | --- | --- | --- |
• Cóthểthấys mangcảthôngtintừstatetrước(s )vàinputcủastatehiệntại=>s giống
|                                      | t   |     | t−1  |     | t   |
| ------------------------------------ | --- | --- | ---- | --- | --- |
| nhưmemorynhớcácđặcđiểmcủacácinputtừx |     |     | đếnx |     |     |
|                                      |     |     | 1 t  |     |     |
• s 0 được thêm vào chỉ cho chuẩn công thức nên thường được gán bằng 0 hoặc giá trị ngẫu
nhiên.Cóthểhiểulàbanđầuchưacódữliệugìđểhọcthìmemoryrỗng.
• Dotachỉcó1output,nênsẽđượcđặtởstatecuốicùng,khiđós họcđượcthôngtintừtất
30
cảcácinput.yˆ=g(V∗s 30 ).glàactivationfunction,trongbàinàylàbàitoánphânloạinên
sẽdùngsoftmax.
TathấylàởmỗistatecáchệsốW,Ulàgiốngnhaunênmodelcóthểđượcviếtlạithành:
Hình16.4:MôhìnhRNNrútgọn
Tómlại:
• x i làvectorcókíchthướcn*1,s i làvectorcókíchthướcm*1,y i làvectorcókíchthướcd*1.
Ulàmatrậncókíchthướcm*n,Wlàmatrậncókíchthướcm*mvàVlàmatrậncókích
thướcd*m.
| • s =0,s   | = f(U∗x +W∗s | )vớit>=1 |     |     |     |
| ---------- | ------------ | -------- | --- | --- | --- |
| 0          | t t          | t−1      |     |     |     |
| • yˆ=g(V∗s | )            |          |     |     |     |
30
16.2.2 Loss function
Lossfunctioncủacảmôhìnhbằngtổnglosscủamỗioutput,tuynhiênởmôhìnhtrênchỉcó1
outputvàlàbàitoánphânloạinêncategoricalcrossentropylosssẽđượcsửdụng.

|     | 16.2 | Mô hình | bài | toán | RNN |     |     |     |     |     | 231 |
| --- | ---- | ------- | --- | ---- | --- | --- | --- | --- | --- | --- | --- |
Hình16.5:Lossfunction
| 16.2.3 | Backpropagation |     |     | Through | Time | (BPTT) |     |     |     |       |     |
| ------ | --------------- | --- | --- | ------- | ---- | ------ | --- | --- | --- | ----- | --- |
|        |                 |     |     |         |      |        |     |     |     | ∂L ∂L | ∂L  |
Có3thamsốtacầnphảitìmlàW,U,V.Đểthựchiệngradientdescent,tacầntính: , , .
|     |     |     |     |     |     |     |     |     |     | ∂U ∂V | ∂W  |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | ----- | --- |
TínhđạohàmvớiVthìkháđơngiản:
|     | ∂L  | ∂L  | ∂yˆ |     |     |     |     |     |     |     |     |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
|     |     | = ∗ |     |     |     |     |     |     |     |     |     |
|     | ∂V  | ∂yˆ | ∂V  |     |     |     |     |     |     |     |     |
TuynhiênvớiU,Wthìlạikhác.
|     | ∂L  | ∂L  | ∂yˆ   | ∂s 30 |     |     |     |     |     |     |     |
| --- | --- | --- | ----- | ----- | --- | --- | --- | --- | --- | --- | --- |
|     |     | = ∗ |       | ∗     |     |     |     |     |     |     |     |
|     | ∂W  | ∂yˆ | ∂s 30 | ∂W    |     |     |     |     |     |     |     |
Do s 30 = f(W ∗s 29 +U∗x 30 ) có s 29 phụ thuộc vào W. Nên áp dụng công thức hồi cấp 3 bạn
|     | học:(f(x)∗g(x))(cid:48)= |            |     | f(cid:48)(x)∗g(x)+ |     | f(x)∗g(cid:48)(x).Tacó |     |     |     |     |     |
| --- | ------------------------ | ---------- | --- | ------------------ | --- | ---------------------- | --- | --- | --- | --- | --- |
|     | ∂s                       | ∂s(cid:48) | ∂s  | ∂s                 |     | ∂s(cid:48)             |     |     |     |     |     |
30 = 30 + 30 ∗ 29 , trong đó 30 là đạo hàm của s với W khi coi s là constant
|     |     |     |     |     |     |     |     |     | 30  | 29  |     |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
|     | ∂W  | ∂W  | ∂s  | ∂W  |     | ∂W  |     |     |     |     |     |
29
vớiW.
Tương tự trong biểu thức s có s phụ thuộc vào W, s có s phụ thuộc vào W ... nên áp
|     |     |     |     |     | 29  | 28  |     | 28  | 27  |     |     |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
dụngcôngthứctrênvàchainrule:
|     | ∂L       | 30 ∂L | ∂yˆ             | ∂s  | ∂s(cid:48) |         | ∂s   | 29 ∂s | ∂s(cid:48) |         |         |
| --- | -------- | ----- | --------------- | --- | ---------- | ------- | ---- | ----- | ---------- | ------- | ------- |
|     |          | ∑     |                 | 30  | i          |         | 30   | ∏     | j+1 i      |         |         |
|     |          | =     | ∗               | ∗   | ∗          | , trong | đó = |       | và là đạo  | hàm của | s i với |
|     | ∂W       | ∂yˆ   | ∂s              | ∂s  | ∂W         |         | ∂s   | ∂s    | ∂W         |         |         |
|     |          | i=0   |                 | 30  | i          |         | i    | j=i   | j          |         |         |
|     | Wkhicois |       | làconstantvớiW. |     |            |         |      |       |            |         |         |
i−1
NhìnvàocôngthứctínhđạohàmcủaLvớiWởtrêntacóthểthấyhiệntượngvanishinggradientở
cácstateđầunêntacầnmôhìnhtốthơnđểgiảmhiệntượngvaninshinggradient=>Longshort
termmemory(LSTM)rađờivàsẽđượcgiớithiệuởbàisau.Vìtrongbàitoánthựctếliênquanđến

232 Chương 16. Recurrent neural network
time-seriesdatathìLSTMđượcsửdụngphổbiếnhơnlàmôhìnhRNNthuầnnênbàinàykhôngcó
code,bàisausẽcócodeứngdụngvớiLSTM.
16.3 Bài tập
1. HệsốtrongRNNlàgì?
2. ThiếtkếvàtrainmodelRNNdựbáogiáBitcoin,tảidữliệuởđây.
3. TựtìmhiểuvàsửdụngmôhìnhBidirectionalchobàitoántrên.

| 17. Long                | short | term | memory | (LSTM) |     |     |
| ----------------------- | ----- | ---- | ------ | ------ | --- | --- |
| 17.1 Giới thiệu về LSTM |       |      |        |        |     |     |
Bàitrướctôiđãgiớithiệuvềrecurrentneuralnetwork(RNN).RNNcóthểxửlýthôngtindạng
chuỗi(sequence/time-series).Nhưởbàidựđoánhànhđộngtrongvideoởbàitrước,RNNcóthể
mangthôngtincủaframe(ảnh)từstatetrướctớicácstatesau,rồiởstatecuốilàsựkếthợpcủatất
cảcácảnhđểdựđoánhànhđộngtrongvideo.
Hình17.1:MôhìnhRNN
|                                 |     | ∂L        | ∂L ∂yˆ ∂s | ∂s(cid:48) | ∂s    | 29 ∂s |
| ------------------------------- | --- | --------- | --------- | ---------- | ----- | ----- |
|                                 |     | =         | ∗ ∗       | 30 ∗ i     | 30 =∏ | j+1   |
| ĐạohàmcủaLvớiWởstatethứi:       |     |           |           | ,trongđó   |       |       |
|                                 |     | ∂W        | ∂yˆ ∂s ∂s | ∂W         | ∂s    | ∂s    |
|                                 |     |           | 30        | i          | i     | j=i j |
| Giảsửactivationlàtanhfunction,s |     | =tanh(U∗x | +W∗s      | )          |       |       |
|                                 |     | t         | t         | t−1        |       |       |

| 234 |     | Chương | 17. Long short | term memory | (LSTM) |
| --- | --- | ------ | -------------- | ----------- | ------ |
29
| ∂s t      | ∂s 30              |     |     |     |     |
| --------- | ------------------ | --- | --- | --- | --- |
| =(1−s2)∗W | => =W30−i∗∏(1−s2). |     |     |     |     |
|           | t                  | j   |     |     |     |
| ∂s t−1    | ∂s i               |     |     |     |     |
j=i
|     |     | ∂s  | ∂L  |     |     |
| --- | --- | --- | --- | --- | --- |
Tacós <1,W <1=>Ởnhữngstatexathì 30 ≈0hay ≈0,hiệntượngvanishinggradient
j
|     |     | ∂s  | ∂W  |     |     |
| --- | --- | --- | --- | --- | --- |
i
Tacóthểthấylàcác statecàngxa ởtrướcđóthì càngbịvanishinggradientvàcác hệsốkhông
đượcupdatevớicácframeởxa.HaynóicáchkháclàRNNkhônghọcđượctừcácthôngtinởtrước
đóxadovanishinggradient.
NhưvậyvềlýthuyếtlàRNNcóthểmangthôngtintừcáclayertrướcđếncáclayersau,nhưngthực
tếlàthôngtinchỉmangđượcquamộtsốlượngstatenhấtđịnh,sauđóthìsẽbịvanishinggradient,
haynóicáchkháclàmodelchỉhọcđượctừcácstategầnnó=>shorttermmemory.
Cùng thử lấy ví dụ về short term memory nhé. Bài toán là dự đoán từ tiếp theo trong đoạn
văn.Đoạnđầutiên"Mặttrờimọcởhướng...",tacóthểchỉsửdụngcáctừtrướctrongcâuđểđoán
làđông.Tuynhiên,vớiđoạn,"TôilàngườiViệtNam.Tôiđangsốngởnướcngoài.Tôicóthểnói
trôichảytiếng..."thìrõrànglàchỉsửdụngtừtrongcâuđấyhoặccâutrướclàkhôngthểdựđoán
đượctừcầnđiềnlàViệt.Tacầncácthôngtintừstateởtrướcđórấtxa=>cầnlongtermmemory
điềumàRNNkhônglàmđược=>Cầnmộtmôhìnhmớiđểgiảiquyếtvấnđềnày=>Longshort
termmemory(LSTM)rađời.
| 17.2 Mô hình | LSTM |     |     |     |     |
| ------------ | ---- | --- | --- | --- | --- |
ỞstatethứtcủamôhìnhLSTM:
| • Output:c | ,h ,tagọiclàcellstate,hlàhiddenstate. |     |     |     |     |
| ---------- | ------------------------------------- | --- | --- | --- | --- |
t t
• Input:c ,h ,x .Trongđóx làinputởstatethứtcủamodel.c ,h làoutputcủalayer
|     | t−1 t−1 t | t   |     | t−1 t−1 |     |
| --- | --------- | --- | --- | ------- | --- |
trước.hđóngvaitròkhágiốngnhưsởRNN,trongkhiclàđiểmmớicủaLSTM.
Hình17.2:MôhìnhLSTM[25]

|     | 17.3 | LSTM | chống vanishing | gradient |     |     | 235 |
| --- | ---- | ---- | --------------- | -------- | --- | --- | --- |
Cách đọc biểu đồ trên: bạn nhìn thấy kí hiệu σ, tanh ý là bước đấy dùng sigma, tanh activation
function.Phépnhânởđâylàelement-wisemultiplication,phépcộnglàcộngmatrận.
|     | f ,i | ,o tươngứngvớiforgetgate,inputgatevàoutputgate. |     |     |     |     |     |
| --- | ---- | ----------------------------------------------- | --- | --- | --- | --- | --- |
t t t
|     |     | • Forgetgate:  | f t =σ(U | f ∗x t +W f ∗h | t−1 +b f ) |     |     |
| --- | --- | -------------- | -------- | -------------- | ---------- | --- | --- |
|     |     | • Inputgate:i  | =σ(U     | ∗x +W ∗h       | +b)        |     |     |
|     |     |                | t        | i t i t−1      | i          |     |     |
|     |     | • Outputgate:o | =σ(U     | ∗x +W ∗h       | +b )       |     |     |
|     |     |                | t        | o t o          | t−1 o      |     |     |
Nhậnxét:0< f t ,i t ,o t <1;b f ,b,b i o làcáchệsốbias;hệsốW,UgiốngnhưtrongbàiRNN.
|     | c˜ =tanh(U |        | ∗x +W ∗h | +b ),bướcnàygiốnghệtnhưtínhs |     | trongRNN. |     |
| --- | ---------- | ------ | -------- | ---------------------------- | --- | --------- | --- |
|     | t          |        | c t c    | t−1 c                        |     | t         |     |
|     | c          | = f ∗c | +i ∗c˜,  |                              |     |           |     |
t t t−1 t t forget gate quyết định xem cần lấy bao nhiêu từ cell state trước và in-
putgatesẽquyếtđịnhlấybaonhiêutừinputcủastatevàhiddenlayercủalayertrước.
h t =o t ∗tanh(c t ),outputgatequyếtđịnhxemcầnlấybaonhiêutừcellstateđểtrởthànhoutput
củahiddenstate.Ngoàirah cũngđượcdùngđểtínhraoutputy chostatet.
|     |     |     |     | t   |     | t   |     |
| --- | --- | --- | --- | --- | --- | --- | --- |
Nhận xét: h ,c˜ khá giống với RNN, nên model có short term memory. Trong khi đó c giống
|     |     |     | t t |     |     |     | t   |
| --- | --- | --- | --- | --- | --- | --- | --- |
nhưmộtbăngchuyềnởtrênmôhìnhRNNvậy,thôngtinnàocầnquantrọngvàdùngởsausẽđược
gửivàovàdùngkhicần=>cóthểmangthôngtintừđixa=>longtermmemory.Dođómôhình
LSTMcócảshorttermmemoryvàlongtermmemory.
Hình17.3:cellstatetrongLSTM
| 17.3 | LSTM | chống | vanishing | gradient |     |     |     |
| ---- | ---- | ----- | --------- | -------- | --- | --- | --- |
Hình17.4:MôhìnhLSTM[9]
TacũngápdụngthuậttoánbackpropagationthroughtimechoLSTMtươngtựnhưRNN.

236 Chương 17. Long short term memory (LSTM)
∂s
ThànhphầnchínhgâylàvanishinggradienttrongRNNlà t+1 =(1−s2)∗W,trongđós ,W <1.
∂s t t
t
∂c
t
Tương tự trong LSTM ta quan tâm đến = f . Do 0 < f < 1 nên về cơ bản thì LSTM
t t
∂c
t−1
vẫnbịvanishinggradientnhưngbịíthơnsovớiRNN.Hơnthếnữa,khimangthôngtintrêncell
statethìítkhicầnphảiquêngiátrịcellcũ,nên f ≈1=>Tránhđượcvanishinggradient.
t
Do đó LSTM được dùng phổ biến hơn RNN cho các toán thông tin dạng chuỗi. Bài sau tôi
sẽgiớithiệuvềứngdụngLSTMchoimagecaptioning.
17.4 Bài tập
1. MôhìnhLSTMtốthơnmôhìnhRNNởđiểmnào?
2. DùngmôhìnhLSTMchobàitoándựđoánbitcoinởbàiRNN.

18. Ứng dụng thêm mô tả cho ảnh
ỞnhữngbàitrướctôiđãgiớithiệuvềmôhìnhRecurrentNeuralNetwork(RNN)chobàitoándữ
liệudạngchuỗi.TuynhiênRNNchỉcóshorttermmemoryvàbịvanishinggradient.Tiếpđótôiđã
giớithiệuvềLongshorttermmemory(LSTM)cócảshorttermmemoryvàlongtermmemory,
hơnthếnữatránhđượcvaninishinggradient.BàinàytôisẽviếtvềứngdụngcủaLSTMchoứng
dụngimagecaptioning.
18.1 Ứng dụng
Hình18.1:Vídụimagecaptioning[10]
Tacóthểthấyngay2ứngdụngcủaimagecaptioning:
• Đểgiúpnhữngngườigiàmắtkémhoặcngườimùcóthểbiếtđượccảnhvậtxungquanhhay
hỗtrợviệcdichuyển.Quytrìnhsẽlà:Image->text->voice.
• Giúpgooglesearchcóthểtìmkiếmđượchìnhảnhdựavàocaption.

238 Chương 18. Ứng dụng thêm mô tả cho ảnh
18.2 Dataset
DữliệudùngtrongbàinàylàFlickr8kDataset.Mọingườitảiởđây.Dữliệugồm8000ảnh,6000
ảnhchotrainingset,1000chodevset(validationset)và1000ảnhchotestset.
Bạn tải về có 2 folder: Flicker8k_Dataset và Flicker8k_Text. Flicker8k_Dataset chứa các ảnh
vớitênlàcácidkhácnhau.Flicker8k_Textchứa:
• Flickr_8k.testImages, Flickr_8k.devImages, Flickr_8k.trainImages, Flickr_8k.devImages
chứaidcácảnhdùngchoviệctest,train,validation.
• Flickr8k.tokenchứacáccaptioncủaảnh,mỗiảnhchứa5captions.
Vídụảnhởhình18.2có5captions:
• Achildinapinkdressisclimbingupasetofstairsinanentryway.
• Agirlgoingintoawoodenbuilding.
• Alittlegirlclimbingintoawoodenplayhouse.
• Alittlegirlclimbingthestairstoherplayhouse.
• Alittlegirlinapinkdressgoingintoawoodencabin.
Thựcra1ảnhnhiềucaptioncũnghợplývìbứcảnhcóthểđượcmôtảtheonhiềucáchkhácnhau.
Một ảnh 5 caption sẽ cho ra 5 training set khác nhau: (ảnh, caption 1), (ảnh, caption 2), (ảnh,
caption3),(ảnh,caption4),(ảnh,caption5).Nhưvậytrainingsetsẽcó6000*5=40000dataset.
18.3 Phân tích bài toán
Inputlàảnhvàoutputlàtext,vídụ"maninblackshirtisplayingguitar".
Nhìn chung các mô hình machine learning hay deep learning đều không xử lý trực tiếp với
textnhư’man’,’in’,’black’,...màthườngphảiquyđổi(encode)vềdạngsố.Từngtừsẽđượcencode
sangdạngvectorvớiđộdàisốđịnh,phươngphápđấygọilàwordembedding.
NhìnthấyoutputlàtextnghĩngayđếnRNNvàsửdụngmôhìnhLSTM.
Input là ảnh thường được extract feature qua pre-trained model với dataset lớn như ImageNet
vàmodelphổbiếnnhưVGG16,ResNet,quátrìnhđượcgọilàembeddingvàoutputlà1vector.
Ý tưởng sẽ là dùng embedding của ảnh và dùng các từ phía trước để dự đoán từ tiếp theo
trongcaption.
Vídụ:
• Embeddingvector+A->girl
• Embeddingvector+Agirl->going
• Embeddingvector+Agirlgoing->into
• Embeddingvector+Agirlgoinginto->a.
• Embeddingvector+Agirlgoingintoa->woodenbuilding.
• Embeddingvector+Agirlgoingintoawooden->building.

|     | 18.4 | Các bước | chi tiết | 239 |
| --- | ---- | -------- | -------- | --- |
Hình18.3:Môhìnhcủabàitoán
Đểdựđoántừtiếptheotasẽxâydựngtừđiểncáctừxuấthiệntrongtrainingset(vídụ2000từ)và
bàitoántrởthànhbàitoánphânloạitừ,xemtừtiếptheolàtừnào,khágiốngnhưbàiphânloạiảnh.
| 18.4   | Các   | bước chi  | tiết          |     |
| ------ | ----- | --------- | ------------- | --- |
| 18.4.1 | Image | embedding | với Inception |     |
Có lẽ cái tên GoogLeNet sẽ quen thuộc hơn và gặp nhiều hơn so với Inception, GoogLeNet là
version1củaInception,hiệngiờmôhìnhphổbiếnlàInceptionv3.
Hình18.4:MôhìnhGooglenet,GoingDeeperwithConvolutions,Szegedyetal
ThayvìtrongmỗiConvlayerchỉdùng1kernelsizenhấtđịnhnhư3*3,5*5,thìgiờởmộtlayercó
nhiềukernelsizekhácnhau,dođómôhìnhcóthểhọcđượcnhiềuthuộctínhkhácnhaucủaảnh
trongmỗilayer.
Cụthểhơnmọingườixemthêmởđây.
Ta sẽ sử dụng pre-trained model Inception v3 với dataset Imagenet. Do là pre-trained model

240 Chương 18. Ứng dụng thêm mô tả cho ảnh
yêucầuảnhđầuvàolà229*229nênrasẽresizeảnhvềkíchthướcnày.Saukhiquapre-trained
modeltasẽlấyđượcembeddingvectorcủaảnh,kíchthước256*1
18.4.2 Text preprocessing
Taxửlýtextquamộtsốbướccơbản.
• Chuyểnchữhoathànhchữthường,"Hello"->"hello"
• Bỏcáckítựđặcbiệtnhư"
• Loạibỏcácchữcósốnhưhey199
Sauđótasẽthêm2từ"startseq"và"endseq"đểbiểuthịsựbắtđầuvàkếtthúccủacaption.Vídụ:
"startseqagirlgoingintoawoodenbuildingendseq"."endseq"dùngkhitestảnhthìbiếtkếtthúc
củacaption.
Tathấycó8763chữkhácnhautrongsố40000caption.Tuynhiêntakhôngquantâmlắmnhữngtừ
màchỉxuấthiện1vàilần,vìnógiốngnhưlànhiễuvậyvàkhôngtốtchoviệchọcvàdựđoántừ
củamodel,nêntachỉgiữlạinhữngtừmàxuấthiệntrên10lầntrongsốtấtcảcáccaption.Saukhi
bỏnhữngtừxuấthiệníthơn10lầntacòn1651từ.
Tuy nhiên do độ dài các sequence khác nhau, ví dụ: "A", " A girl going", " A girl going into
awooden",nêntacầnpaddingthêmđểcácchuỗicócùngđộdàibằngvớiđộdàicủachuỗidàinhất
là34.Dođósốtổngsốtừ(từđiển)tacólà1651+1(từdùngđểpadding).
18.4.3 Word embedding
Đểcóthểđưatextvàomôhìnhdeeplearning,việcđầutiênchúngtacầnlàmlàsốhóacáctừđầu
vào(embedding).Ởphầnnàychúngtasẽthảoluậnvềcácmôhìnhnhúngtừ(wordembedding)và
sựrađờicủamôhìnhword2vecrấtnổitiếngđượcgooglegiớithiệuvàonăm2013.
Cácphươngpháptrướcđây
Onehotencoding
Phươngphápnàylàphươngphápđơngiảnnhấtđểđưatừvềdạngsốhóavectorvớichiềubằngvới
kíchthướcbộtừđiển.Mỗitừsẽđượcbiểudiễnbởi1vectormàgiátrịtạivịtrícủatừđótrongtừ
điểnbằng1vàgiátrịtạicácvịtrícònlạiđềubằng0.
Ví dụ: Ta có 3 câu đầu vào: "Tôi đang đi học", "Mình đang bận nhé", "Tôi sẽ gọi lại sau". Xây
dựngbộtừđiển:"Tôi,đang,đi,học,Mình,bận,nhé,sẽ,gọi,lại,sau".Tacócácbiểudiễnonehot
encodingcủatừngtừnhưsau:
Tôi:[1,0,0,0,0,0,0,0,0,0,0],
đang:[0,1,0,0,0,0,0,0,0,0,0],
...
Mình:[0,0,0,0,1,0,0,0,0,0,0],
...
sau:[0,0,0,0,0,0,0,0,0,0,1].
Cách biểu diễn này rất đơn giản, tuy nhiên ta có thể nhận thấy ngay các hạn chế của phương
phápnày.Trướchết,onehotencodingkhôngthểhiệnđượcthôngtinvềngữnghĩacủatừ,vídụnhư
khoảngcách(vector(Tôi)-vector(Mình))=khoảngcách(vector(Tôi)-vector(đang)),trongkhirõ
ràngtừ"Tôi"vàtừ"Mình"trongngữcảnhnhưtrêncóýnghĩarấtgiốngnhaucòntừ"Tôi"vàtừ
"đang"lạikhácnhauhoàntoàn.Tiếpnữa,mỗitừđềuđượcbiễudiễnbằngmộtvectorcóđộdài
bằngkíchthướcbộtừđiển,nhưbộtừđiểncủagooglegồm13triệutừ,thìmỗionehotvectorsẽdài
13triệuchiều.Cáchbiểudiễnnàytốnrấtnhiềutàinguyênnhưngthôngtinbiễudiễnđượclạirất

18.4 Các bước chi tiết 241
hạnhẹp.
=>Cầnmộtcáchbiểudiễntừítchiềuhơnvàmangnhiềuthôngtinhơn.
Co-occurrenceMatrix
Năm1957,nhàngônngữhọcJ.R.Firthphátbiểurằng:"Bạnsẽbiếtnghĩacủamộttừnhờnhữngtừ
đikèmvớinó.".Điềunàycũngkhádễhiểu.VídụnhắcđếnViệtNam,ngườitathườngcócáccụm
từquenthuộcnhư"ChiếntranhViệtNam","CafeViệtNam","ViệtNamrừngvàngbiểnbạc",dựa
vàonhữngtừxungquanhtacóthểhiểuhoặcmườngtượngrađược"ViệtNam"làgì,nhưthếnào.
Co-occurrenceMatrixđượcxâydựngdựatrênnhậnxéttrên,co-occurrenceđảmbảoquanhệngữ
nghĩagiữacáctừ,dựatrênsốlầnxuấthiệncủacáccặptừtrong"contextwindow".Mộtcontext
windowđượcxácdựatrênkíchthướcvàhướngcủanó,vídụcủacontextwindow:
Hình18.5:Vídụvềcontextwindow
Co-ocurrencematrixlàmộtmatrậnvuôngđốixứng,mỗihàng,mỗicộtsẽlàmvectorđạidiệncho
từtươngứng.Từvídụtrêntatiếptụcxâydựngco-ocurrencematrix:
Hình18.6:Vídụvềco-ocurrencematrix
Trongđó,giátrịtạiô[i,j]làsốlầnxuấthiệncủatừinằmtrongcontextwindowcủatừj.
Cáchbiểudiễntrênmặcdùđãgiữđượcthôngtinvềngữnghĩacủamộttừ,tuyvẫncòncáchạnchế
nhưsau:
• Khikíchthướcbộtừđiểntăng,chiềuvectorcũngtăngtheo.
• Lưutrữco-ocurrencematrixcầnrấtnhiềutàinguyênvềbộnhớ.

242 Chương 18. Ứng dụng thêm mô tả cho ảnh
• Cácmôhìnhphânlớpbịgặpvấnđềvớibiểudiễnthưa(córấtnhiềugiátrị0trongmatrận).
Đểlàmgiảmkíchthướccủaco-ocurrencematrixngườitathườngsửdụngphépSVD(Singular
ValueDecomposition)đểgiảmchiềumatrận.MatrậnthuđượcsauSVDcóchiềunhỏhơn,dễlưu
trữhơnvàýnghĩacủatừcũngcôđọnghơn.Tuynhiên,SVDcóđộphứctạptínhtoáncao,tăng
nhanhcùngvớichiềucủamatrận(O(mn2)vớimlàchiềucủamatrậntrướcSVD,nlàchiềucủa
matrậnsauSVDvàn<m),ngoàiraphươngphápnàycũnggặpkhókhănkhithêmcáctừvựng
mớivàobộtừđiển.
=>Cầnphươngphápkháclưutrữđượcnhiềuthôngtinvàvectorbiểudiễnnhỏ.
Wordtovec(Word2vec)
Vớitưtưởngrằngngữcảnhvàýnghĩacủamộttừcósựtươngquanmậtthiếtđếnnhau,năm2013
nhómcủaMikolovđềxuấtmộtphươngphápmangtênWord2vec.
ÝtưởngchínhcủaWord2vec
• Thay thế việc lưu thông tin số lần xuất hiện của các từ trong context window như co-
occurrencematrix,word2vechọccáchdựđoáncáctừlậncận.
• Tínhtoánnhanhhơnvàcóthểtransferlearningkhithêmcáctừmớivàobộtừđiển.
Phươngpháp:
Vớimỗitừttrongbộtừđiểntadựđoáncáctừlâncậntrongbánkínhmcủanó.
Hàmmụctiêunhằmtốiưuxácsuấtxuấthiệncủacáctừngữcảnh(contextword)đốivớitừđang
1 T m
xéthiệntại:J(θ)=− ∏ ∏ p(w |w ;θ)
t+j t
T
t=1j=−m,j(cid:54)=0
Có2kiếntrúckhácnhaucủaword2vec,làCBoWvàSkip-Gram:
• Cbow:Chotrướcngữcảnhtadựđoánxácsuấttừđích.Vídụ:"I...you",vớiđầuvàolà2từ
"I"và"you"tacốgắngdựđoántừcònthiếu,chẳnghạn"love".
• Skip-Gram:Chotừđíchtadựđoánxácsuấtcáctừngữcảnh(nằmtrongcontextwindow)của
nó.Vídụ:"...love...",chotừ"love"tadựđoáncáctừlàngữcảnhcủanó,chẳnghạn"I",
"you".
Trongbàibáogiớithiệuword2vec,Mikolovvàcộngsựcósosánhvàchothấy2môhìnhnàycho
kếtquảtươngđốigiốngnhau.
Chitiếtmôhình:

| 18.4 Các | bước | chi tiết | 243 |
| -------- | ---- | -------- | --- |
Hình18.7:MôhìnhCbow
Hình18.8:MôhìnhSkip-Gram
Do2kiếntrúckhágiốngnhaunêntachỉthảoluậnvềSkip-Gram.

244 Chương 18. Ứng dụng thêm mô tả cho ảnh
MôhìnhSkip-Gramsẽinputtừđíchvàdựđoánracáctừngữcảnh.Thayvìinputtừđíchvàoutput
ranhiềutừngữcảnhtrong1môhình,họxâydựngmodelđểinputtừđíchvàoutputra1từngữcảnh.
Mô hình là một mạng neural network 2 lớp, với chỉ 1 hidden layer. Input là một từ trong từ
điểnđãđượcmãhóathànhdạngonehotvectorchiềuV∗1vớiVlàkíchthướctừđiển.Hiddenlayer
khôngsửdụngactivationfunctioncóNnode,trongđóNchínhlàđộdàivectorembeddingcủamỗi
từ.OutputlayercóVnode,sauđósoftmaxactivationđượcsửdụngđểchuyểnvềdạngxácsuất.
Categoricalcrossentropylossfunctionđượchọcđểdựđoánđượctừngữcảnhvớiinputlàtừđích.
Vídụcủaxâydựngtranningdata:
Hình18.9:Vídụcủaxâydựngtrainingdata,windowsize=2,tứclàlấy2từbêntráivà2từbên
phảimỗitừtrungtâmlàmtừngữcảnh(contextword)
VídụcủamodelSkip-gram:

18.4 Các bước chi tiết 245
Hình18.10:VídụcủaxâydựngSkip-gram
MộtsốkếtquảcủaWord2vec:
Hình18.11:Vịtrícácwordvectortrongkhônggian
VídụtrênlàvídụkinhđiểncủaWord2vecchothấycácvectorbiểudiễntốtquanhệvềmặtngữ
nghĩacủatừvựngnhưthếnào.

| 246 |     | Chương | 18. Ứng | dụng thêm mô | tả cho ảnh |     |
| --- | --- | ------ | ------- | ------------ | ---------- | --- |
Hình18.12:Mốiquanhệcủađấtnướcvàthủđôtươngứng
Pre-trainedGLOVEModelđượcsửdụngchoquátrìnhwordembedding.
Mọingườivàolinknàyđểtảifileglove.6B.zip
Từngdòngtrongfilesẽlưutextvàencodedvectorkhíchthước200*1
18.4.4 Output
Bàitoánlàdựđoántừtiếptheotrongchuỗiởinputvớiảnhhiệntại,nênoutputlàtừnàotrongsố1652
từtrongtừđiểnmàtacó.Vớibàitoánphânloạithìsoftmaxactivationvàcategorical_crossentropy
lossfunctionđượcsửdụng.
18.4.5 Model
| Layer (type) |     | Output Shape |     | Param # | Connected | to  |
| ------------ | --- | ------------ | --- | ------- | --------- | --- |
==================================================================================================
| input_3 | (InputLayer) | (None, 34) |     | 0   |     |     |
| ------- | ------------ | ---------- | --- | --- | --- | --- |
__________________________________________________________________________________________________
| input_2 | (InputLayer) | (None, 2048) |     | 0   |     |     |
| ------- | ------------ | ------------ | --- | --- | --- | --- |
__________________________________________________________________________________________________
| embedding_1 | (Embedding) | (None, 34, | 200) | 330400 | input_3[0][0] |     |
| ----------- | ----------- | ---------- | ---- | ------ | ------------- | --- |
__________________________________________________________________________________________________
| dropout_1 | (Dropout) | (None, 2048) |     | 0   | input_2[0][0] |     |
| --------- | --------- | ------------ | --- | --- | ------------- | --- |
__________________________________________________________________________________________________
| dropout_2 | (Dropout) | (None, 34, | 200) | 0   | embedding_1[0][0] |     |
| --------- | --------- | ---------- | ---- | --- | ----------------- | --- |
__________________________________________________________________________________________________

| 18.5 Python | code    |     |             |     |        | 247             |
| ----------- | ------- | --- | ----------- | --- | ------ | --------------- |
| dense_1     | (Dense) |     | (None, 256) |     | 524544 | dropout_1[0][0] |
__________________________________________________________________________________________________
| lstm_1 (LSTM) |     |     | (None, 256) |     | 467968 | dropout_2[0][0] |
| ------------- | --- | --- | ----------- | --- | ------ | --------------- |
__________________________________________________________________________________________________
| add_1 (Add) |     |     | (None, 256) |     | 0   | dense_1[0][0] |
| ----------- | --- | --- | ----------- | --- | --- | ------------- |
lstm_1[0][0]
__________________________________________________________________________________________________
| dense_2 | (Dense) |     | (None, 256) |     | 65792 | add_1[0][0] |
| ------- | ------- | --- | ----------- | --- | ----- | ----------- |
__________________________________________________________________________________________________
| dense_3 | (Dense) |     | (None, 1652) |     | 424564 | dense_2[0][0] |
| ------- | ------- | --- | ------------ | --- | ------ | ------------- |
==================================================================================================
| Total params:    | 1,813,268         |     |     |     |     |     |
| ---------------- | ----------------- | --- | --- | --- | --- | --- |
| Trainable        | params: 1,813,268 |     |     |     |     |     |
| Non-trainable    | params:           | 0   |     |     |     |     |
| 18.5 Python code |                   |     |     |     |     |     |
| # -*- coding:    | utf-8             | -*- |     |     |     |     |
# Commented out IPython magic to ensure Python compatibility.
| # Thêm thư               | viện         |            |          |     |     |     |
| ------------------------ | ------------ | ---------- | -------- | --- | --- | --- |
| import numpy             | as np        |            |          |     |     |     |
| from numpy               | import array |            |          |     |     |     |
| import pandas            | as pd        |            |          |     |     |     |
| import matplotlib.pyplot |              | as plt     |          |     |     |     |
| # %matplotlib            | inline       |            |          |     |     |     |
| import string            |              |            |          |     |     |     |
| import os                |              |            |          |     |     |     |
| from PIL                 | import Image |            |          |     |     |     |
| import glob              |              |            |          |     |     |     |
| from pickle              | import       | dump, load |          |     |     |     |
| from time                | import time  |            |          |     |     |     |
| from keras.preprocessing |              | import     | sequence |     |     |     |
| from keras.models        | import       | Sequential |          |     |     |     |
from keras.layers import LSTM, Embedding, TimeDistributed, Dense, RepeatVector,\
|                                      |                   | Activation,    | Flatten,             | Reshape,         | concatenate, | \   |
| ------------------------------------ | ----------------- | -------------- | -------------------- | ---------------- | ------------ | --- |
|                                      |                   | Dropout,       | BatchNormalization   |                  |              |     |
| from keras.optimizers                |                   | import         | Adam, RMSprop        |                  |              |     |
| from keras.layers.wrappers           |                   | import         | Bidirectional        |                  |              |     |
| from keras.layers.merge              |                   | import         | add                  |                  |              |     |
| from keras.applications.inception_v3 |                   |                | import               | InceptionV3      |              |     |
| from keras.preprocessing             |                   | import         | image                |                  |              |     |
| from keras.models                    | import            | Model          |                      |                  |              |     |
| from keras                           | import Input,     | layers         |                      |                  |              |     |
| from keras                           | import optimizers |                |                      |                  |              |     |
| from keras.applications.inception_v3 |                   |                | import               | preprocess_input |              |     |
| from keras.preprocessing.text        |                   |                | import Tokenizer     |                  |              |     |
| from keras.preprocessing.sequence    |                   |                | import pad_sequences |                  |              |     |
| from keras.utils                     | import            | to_categorical |                      |                  |              |     |

| 248   |      |             |     |     |     | Chương |     | 18. Ứng | dụng thêm | mô tả cho | ảnh |
| ----- | ---- | ----------- | --- | --- | --- | ------ | --- | ------- | --------- | --------- | --- |
| # Đọc | file | các caption |     |     |     |        |     |         |           |           |     |
def load_doc(filename):
|     | # open | the | file | as  | read | only |     |     |     |     |     |
| --- | ------ | --- | ---- | --- | ---- | ---- | --- | --- | --- | --- | --- |
'r')
|     | file    | = open(filename, |          |     |     |     |     |     |     |     |     |
| --- | ------- | ---------------- | -------- | --- | --- | --- | --- | --- | --- | --- | --- |
|     | # read  | all              | text     |     |     |     |     |     |     |     |     |
|     | text    | = file.read()    |          |     |     |     |     |     |     |     |     |
|     | # close |                  | the file |     |     |     |     |     |     |     |     |
file.close()
|          | return | text                                        |     |     |     |     |     |     |     |     |     |
| -------- | ------ | ------------------------------------------- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| filename | =      | "Flickr8k/Flickr8k_text/Flickr8k.token.txt" |     |     |     |     |     |     |     |     |     |
doc = load_doc(filename)
print(doc[:300])
| # Lưu     | caption | dưới      | dạng | key | value:   |     |          |      |         |              |     |
| --------- | ------- | --------- | ---- | --- | -------- | --- | -------- | ---- | ------- | ------------ | --- |
|           |         | ['caption |      | 1', | 'caption | 2', | 'caption | 3',' |         | 4', 'caption | 5'] |
| #id_image | :       |           |      |     |          |     |          |      | caption |              |     |
def load_descriptions(doc):
|     | mapping   |     | = dict() |     |     |     |     |     |     |     |     |
| --- | --------- | --- | -------- | --- | --- | --- | --- | --- | --- | --- | --- |
|     | # process |     | lines    |     |     |     |     |     |     |     |     |
doc.split('\n'):
|     | for | line | in           |                |     |       |       |     |     |     |     |
| --- | --- | ---- | ------------ | -------------- | --- | ----- | ----- | --- | --- | --- | --- |
|     |     |      | # split      | line           | by  | white | space |     |     |     |     |
|     |     |      | tokens       | = line.split() |     |       |       |     |     |     |     |
|     |     |      | if len(line) |                | <   | 2:    |       |     |     |     |     |
continue
# take the first token as the image id, the rest as the description
|     |     |     | image_id, |     | image_desc             |      | = tokens[0], |      | tokens[1:] |     |     |
| --- | --- | --- | --------- | --- | ---------------------- | ---- | ------------ | ---- | ---------- | --- | --- |
|     |     |     | # extract |     | filename               | from | image        | id   |            |     |     |
|     |     |     | image_id  | =   | image_id.split('.')[0] |      |              |      |            |     |     |
|     |     |     | # convert |     | description            |      | tokens       | back | to string  |     |     |
' '.join(image_desc)
|     |     |     | image_desc  |                   | =    |             |        |        |     |     |     |
| --- | --- | --- | ----------- | ----------------- | ---- | ----------- | ------ | ------ | --- | --- | --- |
|     |     |     | # create    | the               | list | if          | needed |        |     |     |     |
|     |     |     | if image_id |                   | not  | in mapping: |        |        |     |     |     |
|     |     |     |             | mapping[image_id] |      |             | =      | list() |     |     |     |
|     |     |     | # store     | description       |      |             |        |        |     |     |     |
mapping[image_id].append(image_desc)
|                | return | mapping                  |     |                    |     |     |     |     |     |     |     |
| -------------- | ------ | ------------------------ | --- | ------------------ | --- | --- | --- | --- | --- | --- | --- |
| descriptions   |        | = load_descriptions(doc) |     |                    |     |     |     |     |     |     |     |
| print('Loaded: |        | %d                       | ' % | len(descriptions)) |     |     |     |     |     |     |     |
descriptions['1000268201_693b08cb0e']
| # Preprocessing |     |     | text |     |     |     |     |     |     |     |     |
| --------------- | --- | --- | ---- | --- | --- | --- | --- | --- | --- | --- | --- |
def clean_descriptions(descriptions):
|     | # prepare |      | translation       |     | table                    | for | removing            | punctuation |     |     |     |
| --- | --------- | ---- | ----------------- | --- | ------------------------ | --- | ------------------- | ----------- | --- | --- | --- |
|     | table     | =    | str.maketrans('', |     |                          | '', | string.punctuation) |             |     |     |     |
|     | for       | key, | desc_list         |     | in descriptions.items(): |     |                     |             |     |     |     |

| 18.5 | Python code |       |                           |                |     |     |     |     | 249 |
| ---- | ----------- | ----- | ------------------------- | -------------- | --- | --- | --- | --- | --- |
|      |             | for i | in range(len(desc_list)): |                |     |     |     |     |     |
|      |             |       | desc                      | = desc_list[i] |     |     |     |     |     |
# tokenize
|     |     |     | desc      | = desc.split()        |          |              |      |                    |     |
| --- | --- | --- | --------- | --------------------- | -------- | ------------ | ---- | ------------------ | --- |
|     |     |     | # convert |                       | to lower | case         |      |                    |     |
|     |     |     | desc      | = [word.lower()       |          | for          | word | in desc]           |     |
|     |     |     | # remove  | punctuation           |          | from         | each | token              |     |
|     |     |     | desc      | = [w.translate(table) |          |              | for  | w in desc]         |     |
|     |     |     | # remove  | hanging               |          | 's' and      | 'a'  |                    |     |
|     |     |     | desc      | = [word               | for      | word in      | desc | if len(word)>1]    |     |
|     |     |     | # remove  | tokens                |          | with numbers |      | in them            |     |
|     |     |     | desc      | = [word               | for      | word in      | desc | if word.isalpha()] |     |
|     |     |     | # store   | as                    | string   |              |      |                    |     |
' '.join(desc)
|         |              |     | desc_list[i] |     | =   |     |     |     |     |
| ------- | ------------ | --- | ------------ | --- | --- | --- | --- | --- | --- |
| # clean | descriptions |     |              |     |     |     |     |     |     |
clean_descriptions(descriptions)
descriptions['1000268201_693b08cb0e']
| # Lưu                               | description | xuống            | file             |                          |            |         |       |     |     |
| ----------------------------------- | ----------- | ---------------- | ---------------- | ------------------------ | ---------- | ------- | ----- | --- | --- |
| def save_descriptions(descriptions, |             |                  |                  |                          | filename): |         |       |     |     |
|                                     | lines       | = list()         |                  |                          |            |         |       |     |     |
|                                     | for key,    | desc_list        |                  | in descriptions.items(): |            |         |       |     |     |
|                                     |             | for desc         | in               | desc_list:               |            |         |       |     |     |
|                                     |             |                  | lines.append(key |                          |            | + ' ' + | desc) |     |     |
|                                     | data =      | '\n'.join(lines) |                  |                          |            |         |       |     |     |
'w')
|     | file = | open(filename, |     |     |     |     |     |     |     |
| --- | ------ | -------------- | --- | --- | --- | --- | --- | --- | --- |
file.write(data)
file.close()
'descriptions.txt')
save_descriptions(descriptions,
| # Lấy | id ảnh tương | ứng | với | dữ liệu | train, | test, | dev |     |     |
| ----- | ------------ | --- | --- | ------- | ------ | ----- | --- | --- | --- |
def load_set(filename):
doc = load_doc(filename)
|     | dataset   | = list() |         |     |     |     |     |     |     |
| --- | --------- | -------- | ------- | --- | --- | --- | --- | --- | --- |
|     | # process | line     | by line |     |     |     |     |     |     |
doc.split('\n'):
|     | for line | in           |       |       |     |     |     |     |     |
| --- | -------- | ------------ | ----- | ----- | --- | --- | --- | --- | --- |
|     |          | # skip       | empty | lines |     |     |     |     |     |
|     |          | if len(line) |       | < 1:  |     |     |     |     |     |
continue
|     |     | # get      | the image | identifier           |     |     |     |     |     |
| --- | --- | ---------- | --------- | -------------------- | --- | --- | --- | --- | --- |
|     |     | identifier |           | = line.split('.')[0] |     |     |     |     |     |
dataset.append(identifier)
|        | return   | set(dataset) |      |     |     |     |     |     |     |
| ------ | -------- | ------------ | ---- | --- | --- | --- | --- | --- | --- |
| # load | training | dataset      | (6K) |     |     |     |     |     |     |
'Flickr8k/Flickr8k_text/Flickr_8k.trainImages.txt'
| filename | =   |     |     |     |     |     |     |     |     |
| -------- | --- | --- | --- | --- | --- | --- | --- | --- | --- |

| 250             |                      |        |               |     |     | Chương | 18. | Ứng dụng | thêm mô | tả cho ảnh |
| --------------- | -------------------- | ------ | ------------- | --- | --- | ------ | --- | -------- | ------- | ---------- |
| train           | = load_set(filename) |        |               |     |     |        |     |          |         |            |
| print('Dataset: |                      | %d'    | % len(train)) |     |     |        |     |          |         |            |
| # Folder        | chứa                 | dữ ảnh |               |     |     |        |     |          |         |            |
'Flickr8k/Flicker8k_Dataset/'
| images | =                |         |        |          |     |     |     |     |     |     |
| ------ | ---------------- | ------- | ------ | -------- | --- | --- | --- | --- | --- | --- |
| # Lấy  | lấy các          | ảnh jpg | trong  | thư      | mục |     |     |     |     |     |
| img =  | glob.glob(images |         | +      | '*.jpg') |     |     |     |     |     |     |
| # File | chứa các         | id      | ảnh để | train    |     |     |     |     |     |     |
train_images_file = 'Flickr8k/Flickr8k_text/Flickr_8k.trainImages.txt'
| # Read | the train | image | names |     | in a | set |     |     |     |     |
| ------ | --------- | ----- | ----- | --- | ---- | --- | --- | --- | --- | --- |
'r').read().strip().split('\n'))
| train_images |     | = set(open(train_images_file, |     |     |     |     |     |     |     |     |
| ------------ | --- | ----------------------------- | --- | --- | --- | --- | --- | --- | --- | --- |
# Create a list of all the training images with their full path names
| train_img | = []    |       |         |     |      |      |       |        |        |     |
| --------- | ------- | ----- | ------- | --- | ---- | ---- | ----- | ------ | ------ | --- |
| for i     | in img: | # img | is list | of  | full | path | names | of all | images |     |
if i[len(images):] in train_images: # Check if the image belongs to training set
|        | train_img.append(i) |     |        | #    | Add | it to | the list | of  | train images |     |
| ------ | ------------------- | --- | ------ | ---- | --- | ----- | -------- | --- | ------------ | --- |
| # File | chứa các            | id  | ảnh để | test |     |       |          |     |              |     |
'Flickr8k/Flickr8k_text/Flickr_8k.testImages.txt'
| test_images_file |     | =   |     |     |     |     |     |     |     |     |
| ---------------- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
# Read the validation image names in a set# Read the test image names in a set
test_images = set(open(test_images_file, 'r').read().strip().split('\n'))
# Create a list of all the test images with their full path names
| test_img | = []    |       |         |     |      |      |       |        |        |     |
| -------- | ------- | ----- | ------- | --- | ---- | ---- | ----- | ------ | ------ | --- |
| for i    | in img: | # img | is list | of  | full | path | names | of all | images |     |
if i[len(images):] in test_images: # Check if the image belongs to test set
|                                       | test_img.append(i) |          |          | #   | Add it | to the    | list | of test | images |     |
| ------------------------------------- | ------------------ | -------- | -------- | --- | ------ | --------- | ---- | ------- | ------ | --- |
| # Thêm                                | 'startseq',        |          | 'endseq' | cho | chuỗi  |           |      |         |        |     |
| def load_clean_descriptions(filename, |                    |          |          |     |        | dataset): |      |         |        |     |
|                                       | # load             | document |          |     |        |           |      |         |        |     |
doc = load_doc(filename)
|     | descriptions |           | = dict()         |              |                        |              |                  |                      |          |           |
| --- | ------------ | --------- | ---------------- | ------------ | ---------------------- | ------------ | ---------------- | -------------------- | -------- | --------- |
|     | for line     | in        | doc.split('\n'): |              |                        |              |                  |                      |          |           |
|     |              | # split   |                  | line         | by white               | space        |                  |                      |          |           |
|     |              | tokens    | =                | line.split() |                        |              |                  |                      |          |           |
|     |              | # split   |                  | id from      | description            |              |                  |                      |          |           |
|     |              | image_id, |                  | image_desc   |                        | = tokens[0], |                  | tokens[1:]           |          |           |
|     |              | # skip    | images           |              | not                    | in the       | set              |                      |          |           |
|     |              | if        | image_id         | in           | dataset:               |              |                  |                      |          |           |
|     |              |           |                  | # create     | list                   |              |                  |                      |          |           |
|     |              |           |                  | if image_id  |                        | not          | in descriptions: |                      |          |           |
|     |              |           |                  |              | descriptions[image_id] |              |                  |                      | = list() |           |
|     |              |           |                  | # wrap       | description            |              | in               | tokens               |          |           |
|     |              |           |                  |              | 'startseq              |              | '                | ' '.join(image_desc) |          | ' endseq' |
|     |              |           |                  | desc         | =                      |              | +                |                      |          | +         |

| 18.5 Python | code |     |         |     |     |     |     |     | 251 |
| ----------- | ---- | --- | ------- | --- | --- | --- | --- | --- | --- |
|             |      |     | # store |     |     |     |     |     |     |
descriptions[image_id].append(desc)
return descriptions
# descriptions
train_descriptions = load_clean_descriptions('descriptions.txt', train)
| print('Descriptions: |             |     | train=%d' | %     | len(train_descriptions)) |     |        |      |     |
| -------------------- | ----------- | --- | --------- | ----- | ------------------------ | --- | ------ | ---- | --- |
| # Load               | ảnh, resize | về  | khích     | thước | mà Inception             |     | v3 yêu | cầu. |     |
def preprocess(image_path):
# Convert all the images to size 299x299 as expected by the inception v3 model
| img       | = image.load_img(image_path, |           |         |       | target_size=(299, |                 |     | 299)) |     |
| --------- | ---------------------------- | --------- | ------- | ----- | ----------------- | --------------- | --- | ----- | --- |
| # Convert | PIL                          | image     | to      | numpy | array             | of 3-dimensions |     |       |     |
| x =       | image.img_to_array(img)      |           |         |       |                   |                 |     |       |     |
| # Add     | one more                     | dimension |         |       |                   |                 |     |       |     |
| x =       | np.expand_dims(x,            |           | axis=0) |       |                   |                 |     |       |     |
# preprocess the images using preprocess_input() from inception module
| x =    | preprocess_input(x) |     |          |     |     |     |     |     |     |
| ------ | ------------------- | --- | -------- | --- | --- | --- | --- | --- | --- |
| return | x                   |     |          |     |     |     |     |     |     |
| # Load | the inception       |     | v3 model |     |     |     |     |     |     |
InceptionV3(weights='imagenet')
model =
| # Tạo model | mới,                 | bỏ layer | cuối   | từ                       | inception |     | v3  |     |     |
| ----------- | -------------------- | -------- | ------ | ------------------------ | --------- | --- | --- | --- | --- |
| model_new   | = Model(model.input, |          |        | model.layers[-2].output) |           |     |     |     |     |
| # Image     | embedding            | thành    | vector | (2048,                   | )         |     |     |     |     |
def encode(image):
| image | = preprocess(image) |     |     | #   | preprocess | the | image |     |     |
| ----- | ------------------- | --- | --- | --- | ---------- | --- | ----- | --- | --- |
fea_vec = model_new.predict(image) # Get the encoding vector for the image
fea_vec = np.reshape(fea_vec, fea_vec.shape[1]) # reshape from (1, 2048) to (2048, )
| return                            | fea_vec       |      |         |       |               |             |     |     |     |
| --------------------------------- | ------------- | ---- | ------- | ----- | ------------- | ----------- | --- | --- | --- |
| # Gọi hàm                         | encode        | với  | các ảnh | trong | training      |             | set |     |     |
| start =                           | time()        |      |         |       |               |             |     |     |     |
| encoding_train                    |               | = {} |         |       |               |             |     |     |     |
| for img                           | in train_img: |      |         |       |               |             |     |     |     |
| encoding_train[img[len(images):]] |               |      |         |       | =             | encode(img) |     |     |     |
| print("Time                       | taken         | in   | seconds | =",   | time()-start) |             |     |     |     |
| # Lưu image                       | embedding     |      | lại     |       |               |             |     |     |     |
with open("Flickr8k/Pickle/encoded_train_images.pkl", "wb") as encoded_pickle:
| dump(encoding_train,             |              |     | encoded_pickle) |     |     |             |     |     |     |
| -------------------------------- | ------------ | --- | --------------- | --- | --- | ----------- | --- | --- | --- |
| # Encode                         | test image   |     |                 |     |     |             |     |     |     |
| start =                          | time()       |     |                 |     |     |             |     |     |     |
| encoding_test                    | =            | {}  |                 |     |     |             |     |     |     |
| for img                          | in test_img: |     |                 |     |     |             |     |     |     |
| encoding_test[img[len(images):]] |              |     |                 |     | =   | encode(img) |     |     |     |

| 252         |     |            |            |          | Chương            | 18. Ứng dụng | thêm mô | tả cho ảnh |
| ----------- | --- | ---------- | ---------- | -------- | ----------------- | ------------ | ------- | ---------- |
| print("Time |     | taken      | in seconds |          | =", time()-start) |              |         |            |
| # Save      | the | bottleneck | test       | features | to disk           |              |         |            |
with open("Flickr8k/Pickle/encoded_test_images.pkl", "wb") as encoded_pickle:
| dump(encoding_test, |     |     |     | encoded_pickle) |     |     |     |     |
| ------------------- | --- | --- | --- | --------------- | --- | --- | --- | --- |
train_features = load(open("Flickr8k/Pickle/encoded_train_images.pkl", "rb"))
| print('Photos: |     | train=%d' |     |     |     |     |     |     |
| -------------- | --- | --------- | --- | --- | --- | --- | --- | --- |
% len(train_features))
| # Tạo              | list | các training                   |      | caption |     |     |     |     |
| ------------------ | ---- | ------------------------------ | ---- | ------- | --- | --- | --- | --- |
| all_train_captions |      |                                | = [] |         |     |     |     |     |
| for key,           | val  | in train_descriptions.items(): |      |         |     |     |     |     |
| for                | cap  | in val:                        |      |         |     |     |     |     |
all_train_captions.append(cap)
len(all_train_captions)
| # Chỉ                | lấy            | các từ xuất         | hiện | trên                 | 10 lần |        |     |     |
| -------------------- | -------------- | ------------------- | ---- | -------------------- | ------ | ------ | --- | --- |
| word_count_threshold |                |                     | =    | 10                   |        |        |     |     |
| word_counts          |                | = {}                |      |                      |        |        |     |     |
| nsents               | = 0            |                     |      |                      |        |        |     |     |
| for sent             | in             | all_train_captions: |      |                      |        |        |     |     |
| nsents               |                | += 1                |      |                      |        |        |     |     |
| for                  | w              | in sent.split('     |      | '):                  |        |        |     |     |
|                      | word_counts[w] |                     |      | = word_counts.get(w, |        | 0) + 1 |     |     |
vocab = [w for w in word_counts if word_counts[w] >= word_count_threshold]
print('preprocessed words %d -> %d' % (len(word_counts), len(vocab)))
| ixtoword | =   | {}  |     |     |     |     |     |     |
| -------- | --- | --- | --- | --- | --- | --- | --- | --- |
| wordtoix | =   | {}  |     |     |     |     |     |     |
ix = 1
| for w        | in vocab: |     |     |     |     |     |     |     |
| ------------ | --------- | --- | --- | --- | --- | --- | --- | --- |
| wordtoix[w]  |           | =   | ix  |     |     |     |     |     |
| ixtoword[ix] |           | =   | w   |     |     |     |     |     |
| ix           | +=        | 1   |     |     |     |     |     |     |
vocab_size = len(ixtoword) + 1 # Thêm 1 cho từ dùng để padding
vocab_size
# convert a dictionary of clean descriptions to a list of descriptions
def to_lines(descriptions):
|     | all_desc | =                   | list()               |     |       |                       |     |     |
| --- | -------- | ------------------- | -------------------- | --- | ----- | --------------------- | --- | --- |
|     | for      | key in              | descriptions.keys(): |     |       |                       |     |     |
|     |          | [all_desc.append(d) |                      |     | for d | in descriptions[key]] |     |     |
|     | return   | all_desc            |                      |     |       |                       |     |     |
# calculate the length of the description with the most words
def max_length(descriptions):

| 18.5               | Python | code                             |                        |          |     |               |           |     | 253 |
| ------------------ | ------ | -------------------------------- | ---------------------- | -------- | --- | ------------- | --------- | --- | --- |
|                    | lines  | =                                | to_lines(descriptions) |          |     |               |           |     |     |
|                    | return | max(len(d.split())               |                        |          |     | for d         | in lines) |     |     |
| # determine        |        | the                              | maximum                | sequence |     | length        |           |     |     |
| max_length         |        | = max_length(train_descriptions) |                        |          |     |               |           |     |     |
| print('Description |        |                                  | Length:                |          | %d' | % max_length) |           |     |     |
# data generator cho việc train theo từng batch model.fit_generator()
def data_generator(descriptions, photos, wordtoix, max_length, num_photos_per_batch):
| X1, | X2, | y = | list(), | list(), |     | list() |     |     |     |
| --- | --- | --- | ------- | ------- | --- | ------ | --- | --- | --- |
n=0
| #     | loop | for ever | over      | images |                          |     |     |     |     |
| ----- | ---- | -------- | --------- | ------ | ------------------------ | --- | --- | --- | --- |
| while | 1:   |          |           |        |                          |     |     |     |     |
|       | for  | key,     | desc_list |        | in descriptions.items(): |     |     |     |     |
n+=1
|     |     | # retrieve |                      | the           | photo    | feature |     |     |     |
| --- | --- | ---------- | -------------------- | ------------- | -------- | ------- | --- | --- | --- |
|     |     | photo      | = photos[key+'.jpg'] |               |          |         |     |     |     |
|     |     | for        | desc                 | in desc_list: |          |         |     |     |     |
|     |     |            | # encode             | the           | sequence |         |     |     |     |
seq = [wordtoix[word] for word in desc.split(' ') if word in wordtoix]
|     |     |     | # split | one         | sequence                  | into       | multiple | X, y pairs            |     |
| --- | --- | --- | ------- | ----------- | ------------------------- | ---------- | -------- | --------------------- | --- |
|     |     |     | for i   | in range(1, |                           | len(seq)): |          |                       |     |
|     |     |     | #       | split       | into                      | input and  | output   | pair                  |     |
|     |     |     | in_seq, |             | out_seq                   | = seq[:i], | seq[i]   |                       |     |
|     |     |     | #       | pad         | input                     | sequence   |          |                       |     |
|     |     |     | in_seq  |             | = pad_sequences([in_seq], |            |          | maxlen=max_length)[0] |     |
|     |     |     | #       | encode      | output                    | sequence   |          |                       |     |
out_seq = to_categorical([out_seq], num_classes=vocab_size)[0]
|     |     |     | #   | store |     |     |     |     |     |
| --- | --- | --- | --- | ----- | --- | --- | --- | --- | --- |
X1.append(photo)
X2.append(in_seq)
y.append(out_seq)
|     |     | # yield                     | the     | batch        | data      |             |           |     |     |
| --- | --- | --------------------------- | ------- | ------------ | --------- | ----------- | --------- | --- | --- |
|     |     | if n==num_photos_per_batch: |         |              |           |             |           |     |     |
|     |     |                             | yield   | [[array(X1), |           | array(X2)], | array(y)] |     |     |
|     |     |                             | X1, X2, | y            | = list(), | list(),     | list()    |     |     |
n=0
| # Load           | Glove | model |      |         |            |     |     |     |     |
| ---------------- | ----- | ----- | ---- | ------- | ---------- | --- | --- | --- | --- |
| glove_dir        | =     | ''    |      |         |            |     |     |     |     |
| embeddings_index |       |       | = {} | # empty | dictionary |     |     |     |     |
'glove.6B.200d.txt'),
| f = open(os.path.join(glove_dir, |     |                        |     |     |         |                  |     | encoding="utf-8") |     |
| -------------------------------- | --- | ---------------------- | --- | --- | ------- | ---------------- | --- | ----------------- | --- |
| for line                         | in  | f:                     |     |     |         |                  |     |                   |     |
| values                           |     | = line.split()         |     |     |         |                  |     |                   |     |
| word                             | =   | values[0]              |     |     |         |                  |     |                   |     |
| coefs                            | =   | np.asarray(values[1:], |     |     |         | dtype='float32') |     |                   |     |
| embeddings_index[word]           |     |                        |     |     | = coefs |                  |     |                   |     |
f.close()

| 254          |     |           | Chương                   | 18. Ứng dụng | thêm mô | tả cho ảnh |
| ------------ | --- | --------- | ------------------------ | ------------ | ------- | ---------- |
| print('Found |     | vectors.' |                          |              |         |            |
|              | %s  | word      | % len(embeddings_index)) |              |         |            |
embeddings_index['the']
| embedding_dim |     | = 200 |     |     |     |     |
| ------------- | --- | ----- | --- | --- | --- | --- |
# Get 200-dim dense vector for each of the 10000 words in out vocabulary
| embedding_matrix |                     | = np.zeros((vocab_size,      |                    | embedding_dim)) |        |       |
| ---------------- | ------------------- | ---------------------------- | ------------------ | --------------- | ------ | ----- |
| for word,        | i in                | wordtoix.items():            |                    |                 |        |       |
| #if              | i < max_words:      |                              |                    |                 |        |       |
| embedding_vector |                     | = embeddings_index.get(word) |                    |                 |        |       |
| if               | embedding_vector    | is                           | not None:          |                 |        |       |
|                  | # Words             | not found                    | in the embedding   | index will      | be all | zeros |
|                  | embedding_matrix[i] |                              | = embedding_vector |                 |        |       |
embedding_matrix.shape
# Tạo model
| inputs1 | = Input(shape=(2048,)) |     |     |     |     |     |
| ------- | ---------------------- | --- | --- | --- | --- | --- |
fe1 = Dropout(0.5)(inputs1)
activation='relu')(fe1)
fe2 = Dense(256,
| inputs2 | = Input(shape=(max_length,)) |     |     |     |     |     |
| ------- | ---------------------------- | --- | --- | --- | --- | --- |
se1 = Embedding(vocab_size, embedding_dim, mask_zero=True)(inputs2)
se2 = Dropout(0.5)(se1)
se3 = LSTM(256)(se2)
| decoder1 | = add([fe2, | se3]) |     |     |     |     |
| -------- | ----------- | ----- | --- | --- | --- | --- |
activation='relu')(decoder1)
| decoder2 | = Dense(256, |     |     |     |     |     |
| -------- | ------------ | --- | --- | --- | --- | --- |
activation='softmax')(decoder2)
| outputs | = Dense(vocab_size,      |     |           |                  |     |     |
| ------- | ------------------------ | --- | --------- | ---------------- | --- | --- |
| model   | = Model(inputs=[inputs1, |     | inputs2], | outputs=outputs) |     |     |
model.summary()
# Layer 2 dùng GLOVE Model nên set weight thẳng và không cần train
model.layers[2].set_weights([embedding_matrix])
| model.layers[2].trainable |     |     | = False |     |     |     |
| ------------------------- | --- | --- | ------- | --- | --- | --- |
model.compile(loss='categorical_crossentropy', optimizer='adam')
| model.optimizer.lr   |                                                 | = 0.0001 |     |     |     |     |
| -------------------- | ----------------------------------------------- | -------- | --- | --- | --- | --- |
| epochs               | = 10                                            |          |     |     |     |     |
| number_pics_per_bath |                                                 | = 6      |     |     |     |     |
| steps                | = len(train_descriptions)//number_pics_per_bath |          |     |     |     |     |
| for i                | in range(epochs):                               |          |     |     |     |     |
generator = data_generator(train_descriptions, train_features, wordtoix, max_length, number_pics_per_bath)
model.fit_generator(generator, epochs=1, steps_per_epoch=steps, verbose=1)
model.save_weights('./model_weights/model_30.h5')

| 18.5   | Python code                     |     |     |     | 255 |
| ------ | ------------------------------- | --- | --- | --- | --- |
| images | = 'Flickr8k/Flicker8k_Dataset/' |     |     |     |     |
with open("Flickr8k/Pickle/encoded_test_images.pkl", "rb") as encoded_pickle:
| encoding_test |     | = load(encoded_pickle) |     |     |     |
| ------------- | --- | ---------------------- | --- | --- | --- |
# Với mỗi ảnh mới khi test, ta sẽ bắt đầu chuỗi với 'startseq' rồi
| # sau | đó cho vào | model để dự | đoán từ tiếp | theo. |     |
| ----- | ---------- | ----------- | ------------ | ----- | --- |
# Ta thêm từ vừa được dự đoán vào chuỗi và tiếp tục cho đến khi gặp 'endseq'
| # là | kết thúc | hoặc cho đến khi | chuỗi dài | 34 từ. |     |
| ---- | -------- | ---------------- | --------- | ------ | --- |
def greedySearch(photo):
'startseq'
| in_text | =                       |     |     |     |     |
| ------- | ----------------------- | --- | --- | --- | --- |
| for     | i in range(max_length): |     |     |     |     |
sequence = [wordtoix[w] for w in in_text.split() if w in wordtoix]
|     | sequence | = pad_sequences([sequence],     |     | maxlen=max_length) |     |
| --- | -------- | ------------------------------- | --- | ------------------ | --- |
|     | yhat =   | model.predict([photo,sequence], |     | verbose=0)         |     |
|     | yhat =   | np.argmax(yhat)                 |     |                    |     |
|     | word =   | ixtoword[yhat]                  |     |                    |     |
' '
|     | in_text | += + word    |     |     |     |
| --- | ------- | ------------ | --- | --- | --- |
|     | if word | == 'endseq': |     |     |     |
break
| final  | = in_text.split() |               |     |     |     |
| ------ | ----------------- | ------------- | --- | --- | --- |
| final  | = final[1:-1]     |               |     |     |     |
| final  | = '               | '.join(final) |     |     |     |
| return | final             |               |     |     |     |
z=5
pic = list(encoding_test.keys())[z]
| image | = encoding_test[pic].reshape((1,2048)) |     |     |     |     |
| ----- | -------------------------------------- | --- | --- | --- | --- |
x=plt.imread(images+pic)
plt.imshow(x)
plt.show()
print(greedySearch(image))
Hình18.13:Cáccaptiondựđoántừmodel

| 256 | Chương | 18. Ứng dụng | thêm mô | tả cho ảnh |
| --- | ------ | ------------ | ------- | ---------- |
Hình18.2:ẢnhtrongFlickr8kdataset

19. Seq2seq và attention
19.1 Giới thiệu
MôhìnhRNNrađờiđểxửlýcácdữliệudạngchuỗi(sequence)nhưtext,video.
Hình19.1:CácdạngbàitoánRNN
BàitoánRNNđượcphânlàmmộtsốdạng:
• One to one: mẫu bài toán cho Neural Network (NN) và Convolutional Neural Network
(CNN),1inputvà1output,vídụvớibàitoánphânloạiảnhMNISTinputlàảnhvàoutput
ảnhđấylàsốnào.
• Onetomany:bàitoáncó1inputnhưngnhiềuoutput,vídụvớibàitoáncaptionchoảnh,
inputlà1ảnhnhưngoutputlànhiềuchữmôtảchoảnhđấy,dướidạngmộtcâu.
• Manytoone:bàitoáncónhiềuinputnhưngchỉcó1output,vídụbàitoánphânloạihành
động trong video, input là nhiều ảnh (frame) tách ra từ video, ouptut là hành động trong
video.
• Manytomany:bàitoáncónhiềuinputvànhiềuoutput,vídụbàitoándịchtừtiếnganhsang
tiếngviệt,inputlà1câugồmnhiềuchữ:"IloveVietnam"vàoutputcũnglà1câugồmnhiều
chữ"TôiyêuViệtNam".Đểýlàđộdàisequencecủainputvàoutputcóthểkhácnhau.

258 Chương 19. Seq2seq và attention
Môhìnhsequencetosequence(seq2seq)sinhrađểgiảiquyếtbàitoánmanytomanyvàrấtthành
côngtrongcácbàitoán:dịch,tómtắtđoạnvăn.Bàinàymìnhsẽcùngtìmhiểuvềmôhìnhseq2seq
vớibàitoándịchtừtiếnganhsangtiếngviệt.
19.2 Mô hình seq2seq
Inputcủamôhìnhseq2seqlàmộtcâutiếnganhvàoutputlàcâudịchtiếngviệttươngứng,độdài
haicâunàycóthểkhácnhau.Vídụ:input:Iloveteaching->output:Tôithíchdạyhọc,input1câu
3từ,output1câu4từ.
Hình19.2:Seq2seqmodel
Môhìnhseq2seqgồm2thànhphầnlàencodervàdecoder.
Hình19.3:Seq2seqmodel
Encodernhậninputlàcâutiếnganhvàoutputracontextvector,còndecodernhậninputlàcontext
vectorvàoutputracâutiếngviệttươngứng.PhầnencodersửdụngmôhìnhRNN(nóilàmôhình
RNNnhưngcóthểlàcácmôhìnhcảitiếnnhưGRU,LSTM)vàcontextvectorđượcdùnglàhidden
statesởnodecuốicùng.PhầndecodercũnglàmộtmôhìnhRNNvớis chínhlàcontextvectorrồi
0
dầndầnsinhracáctừởcâudịch.
Phầndecodernàygiốngvớibàitoánimagecaptioning.Ởbàiimagecaptioningmìnhcũngchoảnh
quapre-trainedmodelđểlấyđượcembeddingvector,sauđóchoembeddingvectorlàms củamô
0
hìnhRNNrồisinhtacaptiontươngứngvớiảnh.
Bài trước mình đã biết model RNN chỉ nhận input dạng vector nên dữ liệu ảnh (từ) sẽ được
encodevềdạngvectortrướckhichovàomodel.

19.2 Mô hình seq2seq 259
Hình19.4:Môhìnhencoder
CáctừtrongcâutiếnganhsẽđượcembeddingthànhvectorvàchovàomôhìnhRNN,hiddenstate
ởnodecuốicùngsẽđượcdùnglàmcontextvector.Vềmặtlýthuyếtthìcontextvectorsẽmangđủ
thôngtincủacâutiếnganhcầndịchvàsẽđượclàminputchodecoder.
Hình19.5:Môhìnhdecoder
2tag<START>và<END>đượcthêmvàocâuoutputđểchỉtừbắtđầuvàkếtthúccủacâudịch.
Môhìnhdecodernhậninputlàcontextvector.Ởnodeđầutiêncontextvectorvàtag<START>sẽ
outputrachữđầutiêntrongcâudịch,rồitiếptụcmôhìnhsinhchữtiếptheochođếnkhigặptag
<END>hoặcđếnmax_lengthcủacâuoutputthìdừnglại.
Vídụcodeseq2seqchobàitoándịchvớimôhìnhLSTMmọingườithamkhảoởđây.
Vấn đề: Mô hình seq2seq encode cả câu tiếng anh thành 1 context vector, rồi dùng context
vector để sinh ra các từ trong câu dịch tưng ứng tiếng việt. Như vậy khi câu dài thì rất khó cho
decoderchỉdùng1contextvectorcóthểsinhrađượccâuoutputchuẩn.Thêmvàođócácmôhình
RNNđềubịmấtítnhiềuthôngtinởcácnodeởxanênbảnthâncontextvectorcũngkhóđểhọc
đượcthôngtinởcáctừởphầnđầucủaencoder.

| 260 |     |     | Chương | 19. Seq2seq | và attention |
| --- | --- | --- | ------ | ----------- | ------------ |
=> Cần có cơ chế để lấy được thông tin các từ ở input cho mỗi từ cần dự đoán ở ouptut thay
vìchỉdựavàocontextvector=>Attentionrađời.
| 19.3 Cơ chế | attention |     |     |     |     |
| ----------- | --------- | --- | --- | --- | --- |
19.3.1 Motivation
Attentiontiếnganhnghĩalàchúý,haytậptrung.Khidịchởmỗitừtiếngviệttacầnchúýđến1vài
từtiếnganhởinput,haynóicáchkháclàcó1vàitừởinputcóảnhhưởnglớnhơnđểdịchtừđấy.
Hình19.6:Dịchtiếnganhsangtiếngviệt,độquantrọngcáctừkhidịch
TathấytừIcótrọngsốảnhhướnglớntớiviệcdịchtừtôi,haytừteachingcóảnhhưởngnhiềutới
việcdịchtừdạyvàtừhọc.
=>Dođókhidịchmỗitừtacầnchúýđếncáctừởcâuinputtiếnganhvàđánhtrọngsốkhácnhau
chocáctừđểdịchchuẩnhơn.
| 19.3.2 Cách hoạt | động |     |     |     |     |
| ---------------- | ---- | --- | --- | --- | --- |
Attentionsẽđịnhnghĩara3thànhphầnquery,key,value.
Hình19.7:Cácthànhphầnattention
Query(q)lấythôngtintừtừtiếptheocầndịch(vídụtừdạy).Mỗitừtrongcâuinputtiếnganhsẽ
chora2thànhphầntươngứnglàkeyvàvalue,từthứikíhiệulàk,v.
i i
Mỗi bộ q, k qua hàm α sẽ cho ra a tương ứng, a chính là độ ảnh hưởng của từ thứ i trong
|     | i   | i   | i   |     |     |
| --- | --- | --- | --- | --- | --- |
inputlêntừcầndựđoán.Sauđócácgiátrịa đượcnormalizetheohàmsoftmaxđượcb.
|     |     | i   |     |     | i   |
| --- | --- | --- | --- | --- | --- |

| 19.3 Cơ chế | attention |     |     | 261 |
| ----------- | --------- | --- | --- | --- |
Hình19.8:Cácthànhphầnattention
N
Cuốicùngcácgiátrịv đượctínhtổnglạitheohệsốb,output= ∑b ∗v,trongđóNlàsốtừtrong
|     | i   | i   | i i |     |
| --- | --- | --- | --- | --- |
i=1
câuinput.Việcnormalizecácgiátrịa
i giúpoutputcùngscalevớicácgiátrịvalue.
Hình19.9:Cácbướctrongattention
Ởphầnencoder,thôngthườngmỗitừởinputthìhiddenstateởmỗinodeđượclấylàmcảgiátrị
keyvàvaluecủatừđấy.Ởphầndecoder,ởnode1gọiinputlàx ,outputy vàhiddenstates ;ở
|     |     |     | 1 1 | 1   |
| --- | --- | --- | --- | --- |
node2gọiinputlàx ,outputy .Querylàhiddenstatecủanodetrướccủanodecầndựđoántừtiếp
2 2
theo(s ).Cácbướcthựchiện:
1
| • Tínhscore:a | =α(q,k) |     |     |     |
| ------------- | ------- | --- | --- | --- |
i i
• Normalizescore:b
i

262 Chương 19. Seq2seq và attention
N
• Tínhoutput:output_attention= ∑b ∗v
i i
i=1
• Sauđókếthợphiddenstateởnodetrướcs ,inputnodehiệntạix vàgiátrịoutput_attention
1 2
đểdựđoántừtiếptheoy .
2
Hình19.10:Mộtsốhàmα hayđượcsửdụng
Nhậnxét:Cơchếattentionkhôngchỉdùngcontextvectormàcònsửdụnghiddenstateởtừngtừ
tronginputvớitrọngsốảnhhưởngtươngứng,nênviệcdựđoántừtiếptheosẽtốthơncũngnhư
khôngsợtìnhtrạngtừởxabịmấtthôngtinởcontextvector.
Ngoài ra các mô hình deep learning hay bị nói là hộp đen (black box) vì mô hình không giải
thíchđược,attentionphầnnàogiúpvisualizeđượckếtquảdựđoán,vídụtừnàoởouptutảnhhưởng
nhiềubởitừnàotronginput.Dođómodelhọcđượcquanhệgiữacáctừtronginputvàoutputđể
đưarakếtquảdựđoán.
Lúc đầu cơ chế attention được dùng trong bài toán seq2seq, về sau do ý tưởng attention quá
hay nên được dùng trong rất nhiều bài toán khác, ví dụ như trong CNN người ta dùng cơ chế
attention để xem pixel nào quan trọng đến việc dự đoán, feature map nào quan trọng hơn trong
CNNlayer,..Giốngnhưresnet,attentioncũnglà1độtphátrongdeeplearning.Mọingườiđểýthì
cácmôhìnhmớihiệntạiđềusửdụngcơchếattention.

VIII
Generative Adversarial
Networks (GAN)
20 Giới thiệu về GAN .................. 265
20.1 ỨngdụngcủaGAN
20.2 GANlàgì?
20.3 CấutrúcmạngGAN
20.4 Code
20.5 Bàitập
21 Deep Convolutional GAN (DCGAN) .. 281
21.1 Cấutrúcmạng
21.2 Tips
21.3 Code
21.4 Bàitập
22 Conditional GAN (cGAN) ........... 291
22.1 Fashion-MNIST
22.2 Cấutrúcmạng
22.3 Code
22.4 Bàitập
Bibliography ....................... 299
Articles
online
Books

|     | 20. | Giới | thiệu | về  | GAN |
| --- | --- | ---- | ----- | --- | --- |
MôhìnhGANđượcgiớithiệubởiIanJ.Goodfellowvàonăm2014vàđãđạtđượcrấtnhiềuthành
cônglớntrongDeepLearningnóiriêngvàAInóichung.YannLeCun,VPandChiefAIScientist,
Facebook,từngmôtảvềGAN:"Themostinterestingideainthelast10yearsinMachineLearning".
ĐểmọingườithấyđượccácứngdụngcủaGAN,phầndướitôisẽtrìnhbàymộtvàiứngdụngđiển
hìnhcủaGAN.
| 20.1   | Ứng dụng | của         | GAN |          |       |
| ------ | -------- | ----------- | --- | -------- | ----- |
| 20.1.1 | Generate | Photographs |     | of Human | Faces |
VídụvềảnhmặtngườidoGANsinhratừ2014đến2017.Mọingườicóthểthấychấtlượngảnh
sinhratốtlênđángkểtheothờigian.
Hình20.1:ẢnhmặtGANsinhraquacácnăm,MaliciousUseofArtificialIntelligence:Forecasting,
Prevention,andMitigation,2018.
HìnhdướilàảnhsinhrabởiGANnăm2018,phảiđểýrấtchitiếtthìmớicóthểphânbiệtđượcảnh
mặtđấylàsinhrahayảnhthật.

266 Chương 20. Giới thiệu về GAN
Hình20.2:StyleGAN
20.1.2 Image editing
ChắcmọingườivẫnnhớtớiFaceApplàmmưalàmgiótrongthờigianvừaqua.Nólàmộtứngdụng
củaGANđểsửacácthuộctínhcủakhuônmặtnhưmàutóc,da,giớitính,cảmxúchayđộtuổi.
Hình20.3:StarGAN
Hình20.4:Age-cGAN

| 20.1 Ứng        | dụng của | GAN        | 267 |
| --------------- | -------- | ---------- | --- |
| 20.1.3 Generate | Anime    | characters |     |
ViệcthuêcáchọasĩthiếtkếcácnhânvậtanimerấtđắtđỏthếnênGANđượcsửdụngđểtựđộng
sinhracácnhânvậtanime.
Hình20.5:Ảnhanimesinhra,nguồn
| 20.1.4 Generate | Realistic | Photographs |     |
| --------------- | --------- | ----------- | --- |
Năm2018,AndrewBrockchorapaperbigGANvớicókhảnăngsinhracácảnhtựnhiênrấtkhó
phânbiệtvớiảnhchụpthường.
Hình20.6: ExampleofRealisticSyntheticPhotographsGeneratedwithBigGANTakenfromLarge
ScaleGANTrainingforHighFidelityNaturalImageSynthesis,2018.

| 268                   |             |     | Chương | 20. Giới thiệu | về GAN |
| --------------------- | ----------- | --- | ------ | -------------- | ------ |
| 20.1.5 Image-to-Image | Translation |     |        |                |        |
VídụđiểnhìnhcủamôhìnhimagetoimagetranslationlàPix2pix.Inputlà1ảnhvàoutputlà1
ảnhtươngứng,vídụinputlàảnhkhôngmàu,outputlàảnhmàu.Mọingườicóthểvàođâythử,
inputlàbảnphác(draft)conmèo,outputlàảnhconmèohayinputlàcáckhốiblock,outputlàảnh
ngôinhà.
Hình20.7: Vídụảnhdraftsangảnhmàu,takenfromImage-to-ImageTranslationwithConditional
AdversarialNetworks,2016.
| 20.1.6 Unsupervised | Image-to-image | translation |     |     |     |
| ------------------- | -------------- | ----------- | --- | --- | --- |
Bàitoántrên(Image-to-imagetranslation)làsupervisedtứclàtacócácdữliệuthànhcặp(input,
output)nhưbảnphácthảocủacáicặpvàảnhmàucủanó.Tuynhiênkhimuốnchuyểndữliệutừ
domainnàysangdomainkhác(từngựathườngsangngựavằn)thìtakhôngcósẵncáccặpdữliệu
đểtrain,đógọilàbàitoánunsupervised.

20.1 Ứng dụng của GAN 269
Hình20.8:CycleGAN
20.1.7 Super-resolution
GANcóthểdùngđểtăngchấtlượngcủaảnhtừđộphângiảithấplênđộphângiảicaovớikếtquả
rấttốt.
Hình20.9:SRGAN
20.1.8 Text to image
GANcóthểhọcsinhraảnhvớiinputlàmộtcâu.

| 270 |     |     | Chương | 20. Giới thiệu | về GAN |
| --- | --- | --- | ------ | -------------- | ------ |
Hình20.10:StackGAN
| 20.1.9 Generate | new human | pose |     |     |     |
| --------------- | --------- | ---- | --- | --- | --- |
Vớiảnhngườiđứngvàdángđứngmới,GANcóthểsinhrangườivớidángđứngmới.
Hình20.11:PoseGuidedPersonImageGeneration
| 20.1.10 Music | generation |     |     |     |     |
| ------------- | ---------- | --- | --- | --- | --- |
Ngoàicácứngdụngvớiảnh,GANcóthểápdụngđểsinhranhữngbảnnhạc.
Hình20.12:MidiNet
| 20.2 GAN là | gì? |     |     |     |     |
| ----------- | --- | --- | --- | --- | --- |
GANthuộcnhómgenerativemodel.Generativelàtínhtừnghĩalàkhảnăngsinhra,modelnghĩalà
môhình.Vậyhiểuđơngiảngenerativemodelnghĩalàmôhìnhcókhảnăngsinhradữliệu.Haynói
cáchkhác,GANlàmôhìnhcókhảnăngsinhradữliệumới.Vídụnhưnhữngảnhmặtngườiởtrên

20.3 Cấu trúc mạng GAN 271
bạnthấylàdoGANsinhra,khôngphảimặtngườithật.Dữliệusinhranhìnnhưthậtnhưngkhông
phảithật.
GAN viết tắt cho Generative Adversarial Networks. Generative giống như ở trên, Network có
nghĩalàmạng(môhình),cònAdversariallàđốinghịch.TêngọinhưvậylàdoGANđượccấuthành
từ2mạnggọilàGeneratorvàDiscriminator,luônđốinghịchđầuvớinhautrongquátrìnhtrain
mạngGAN.Chitiếtsẽđượctrìnhbàyởphầndưới.
TómlạiGANlàmạngđểsinhdữliệumớigiốngvớidữliệutrongdatasetcósẵnvàcó2mạngtrong
GANlàGeneratorvàDiscriminator.
20.3 Cấu trúc mạng GAN
GANcấutạogồm2mạnglàGeneratorvàDiscriminator.TrongkhiGeneratorsinhracácdữliệu
giốngnhưthậtthìDiscriminatorcốgắngphânbiệtđâulàdữliệuđượcsinhratừGeneratorvàđâu
làdữliệuthậtcó.
Hình20.13:MinhhọacácmạngtrongGAN,nguồn
.
VídụbàitoángiờlàdùngGANđểgenerateratiềngiảmàcóthểdùngđểchitiêuđược.Dữliệucó
làtiềnthật.
GeneratorgiốngnhưngườilàmtiềngiảcònDiscriminatorgiốngnhưcảnhsát.Ngườilàmtiềngiả
sẽcốgắnglàmratiềngiảmàcảnhsátcũngkhôngphânbiệtđược.Còncảnhsátsẽphânbiệtđâulà
tiềnthậtvàđâulàtiềngiả.Mụctiêucuốicùnglàngườilàmtiềngiảsẽlàmratiềnmàcảnhsátcũng
khôngphânbiệtđượcđâulàthậtvàđâulàgiảvàthếlàmangtiềnđitiêuđược.
Trong quá trình train GAN thì cảnh sát có 2 việc: 1 là học cách phân biệt tiền nào là thật,
tiềnnàolàgiả,2lànóichothằnglàmtiềngiảbiếtlàtiềnnólàmravẫnchưaquamắtđượcvàcần
cảithiệnhơn.Dầndầnthìthằnglàmtiềngiảsẽlàmtiềngiốngtiềnthậthơnvàcảnhsátcũngthành
thạoviệcphânbiệttiềngiảvàtiềnthật.VàmongđợilàtiềngiảtừGANsẽđánhlừađượccảnhsát.

272 Chương 20. Giới thiệu về GAN
Ý tưởng của GAN bắt nguồn từ zero-sum non-cooperative game, hiểu đơn giản như trò chơi
đốikháng2người(cờvua,cờtướng),nếumộtngườithắngthìngườicònlạisẽthua.Ởmỗilượt
thì cả 2 đều muốn maximize cơ hội thắng của tôi và minimize cơ hội thắng của đối phương.
DiscriminatorvàGeneratortrongmạngGANgiốngnhư2đốithủtrongtròchơi.Tronglýthuyếttrò
chơithìGANmodelconvergekhicảGeneratorvàDiscriminatorđạttớitrạngtháiNashequilibrium,
tứclà2ngườichơiđạttrạngtháicânbằngvàđitiếpcácbướckhônglàmtăngcơhộithắng."A
strategyprofileisaNashequilibriumifnoplayercandobetterbyunilaterallychanginghisorher
strategy",nguồn.
Bàitoán:DùngmạngGANsinhracácchữsốviếttaygiốngvớidữliệutrongMNISTdataset.
20.3.1 Generator
Generatorlàmạngsinhradữliệu,tứclàsinhracácchữsốgiốngvớidữliệutrongMNISTdataset.
Generatorcóinputlànoise(randomvector)làoutputlàchữsố.
Tại sao input là noise? Vì các chữ số khi viết ra không hoàn toàn giống nhau. Ví dụ số 0 ở
hàngđầutiêncórấtnhiềubiếndạngnhưngvẫnlàsố0.ThếnêninputcủaGeneratorlànoiseđểkhi
tathayđổinoisengẫunhiênthìGeneratorcóthểsinhramộtbiếndạngkháccủachữviếttay.Noise
choGeneratorthườngđượcsinhratừnormaldistributionhoặcuniformdistribution.
Hình20.14:MNISTdataset,nguồn
.
InputcủaGeneratorlànoisevector100chiều.
Sauđấymôhìnhneuralnetworkđượcápdụngvớisốnodetronghiddenlayerlầnlượtlà256,512,
1024.

| 20.3 Cấu | trúc mạng | GAN | 273 |
| -------- | --------- | --- | --- |
Hình20.15:Môhìnhgenerator
.
Outputlayercósốchiềulà784,vìoutputđầuralàảnhgiốngvớidữliệuMNIST,ảnhxámkích
thước28*28(784pixel).
Outputlàvectorkíchthước784*1sẽđượcreshapevề28*28đúngđịnhdạngcủadữliệuMNIST.
Hình20.16:Vídụvềreshape,nguồn
.
| # Mô hình | Generator |     |     |
| --------- | --------- | --- | --- |
g = Sequential()
g.add(Dense(256, input_dim=z_dim, activation=LeakyReLU(alpha=0.2)))
| g.add(Dense(512,  |     | activation=LeakyReLU(alpha=0.2))) |     |
| ----------------- | --- | --------------------------------- | --- |
| g.add(Dense(1024, |     | activation=LeakyReLU(alpha=0.2))) |     |
# Vì dữ liệu ảnh MNIST đã chuẩn hóa về [0, 1] nên hàm G khi sinh ảnh ra cũng cần sinh ra ảnh có pixel value trong khoảng [0, 1] => hàm sigmoid được chọn
activation='sigmoid'))
g.add(Dense(784,

274 Chương 20. Giới thiệu về GAN
g.compile(loss='binary_crossentropy', optimizer=adam, metrics=['accuracy'])
20.3.2 Discriminator
Discriminatorlàmạngđểphânbiệtxemdữliệulàthật(dữliệutừdataset)haygiả(dữliệusinhra
từGenerator).TrongbàitoánnàythìdiscriminatordùngđểphânbiệtchữsốtừbộMNISTvàdữ
liệusinhratừGenerator.Discriminatorcóinputlàảnhbiểudiễnbằng784chiều,outputlàảnhthật
hayảnhgiả.
Đâylàbàitoánbinaryclassification,giốngvớilogisticregression.
Hình20.17:Vídụvềreshape,nguồn
.
InputcủaDiscriminatorlàảnhkíchthước784chiều.
Sauđấymôhìnhneuralnetworkđượcápdụngvớisốnodetronghiddenlayerlầnlượtlà1024,512,
256.MôhìnhđốixứnglạivớiGenerator.
Outputlà1nodethểhiệnxácsuấtảnhinputlàảnhthật,hàmsigmoidđượcsửdụng.
# Mô hình Discriminator
d = Sequential()

20.3 Cấu trúc mạng GAN 275
d.add(Dense(1024, input_dim=784, activation=LeakyReLU(alpha=0.2)))
d.add(Dropout(0.3))
d.add(Dense(512, activation=LeakyReLU(alpha=0.2)))
d.add(Dropout(0.3))
d.add(Dense(256, activation=LeakyReLU(alpha=0.2)))
d.add(Dropout(0.3))
# Hàm sigmoid cho bài toán binary classification
d.add(Dense(1, activation='sigmoid'))
20.3.3 Loss function
Kíhiệuzlànoiseđầuvàocủagenerator,xlàdữliệuthậttừbộdataset.
Kí hiệu mạng Generator là G, mạng Discriminator là D. G(z) là ảnh được sinh ta từ Genera-
tor.D(x)làgiátrịdựđoáncủaDiscriminatorxemảnhxlàthậthaykhông,D(G(z))làgiátrịdự
đoánxemảnhsinhratừGeneratorlàảnhthậthaykhông.
Vì ta có 2 mạng Generator và Discriminator với mục tiêu khác nhau, nên cần thiết kế 2 loss
functionchomỗimạng.
Discriminator thì cố gắng phân biệt đâu là ảnh thật và đâu là ảnh giả. Vì là bài toán binary
classificationnênlossfunctiondùnggiốngvớibinarycross-entropylosscủabàisigmoid.
d.compile(loss='binary_crossentropy', optimizer=adam, metrics=['accuracy'])
Giátrịoutputcủamodelquahàmsigmoidnênsẽtrong(0,1)nênDiscriminatorsẽđượctrainđể
inputảnhởdatasetthìoutputgần1,còninputlàảnhsinhratừGeneratorthìoutputgần0,hayD(x)
->1cònD(G(z))->0.
Hình20.18:Nguồn
.
HaynóicáchkháclàlossfunctionmuốnmaximizeD(x)vàminimizeD(G(z)).Tacóminimize
D(G(z)) tương đương với maximize (1 - D(G(z))). Do đó loss function của Discriminator trong
papergốcđượcviếtlạithành.

| 276 |     |     |     | Chương | 20. Giới thiệu | về GAN |
| --- | --- | --- | --- | ------ | -------------- | ------ |
Hình20.19:LossDiscriminator,nguồn.
Elàkìvọng,hiểuđơngiảnlàlấytrungbìnhcủatấtcảdữliệu,haymaximizeD(x)vớixlàdữliệu
trongtraningset.
Generator sẽ học để đánh lừa Discriminator rằng số nó sinh ra là số thật, hay D(G(z)) -> 1.
HaylossfunctionmuốnmaximizeD(G(z)),tươngđươngvớiminimize(1-D(G(z)))
Hình20.20:LossGenerator,nguồn.
DođótacóthểviếtgộplạilosscủamôhìnhGAN:
Hình20.21:LossGAN,nguồn.
TừhàmlosscủaGANcóthểthấylàviệctrainGeneratorvàDiscriminatorđốinghịchnhau,trong
khiDcốgắngmaximizelossVthìGcốgắngminimizeV.QuátrìnhtrainGANkếtthúckhimodel
GANđạtđếntrạngtháicânbằngcủa2models,gọilàNashequilibrium.
20.4 Code
KhitrainDiscriminator,talấyBATCH_SIZE(128)ảnhthậttừdatasetvớilabellà1(thựcrađãthử
vàđể0.9thìkếtquảtốthơn).Thêmvàođólà128noisevector(sinhratừnormaldistribution)sau
đóchonoisevectorquaGeneratorđểtạoảnhfake,ảnhfakenàycólabellà0.Sauđó128ảnhthật+
128ảnhfakeđượcdùngđểtrainDiscriminator.
| # Lấy | ngẫu nhiên các | ảnh từ MNIST | dataset (ảnh | thật) |     |     |
| ----- | -------------- | ------------ | ------------ | ----- | --- | --- |
image_batch = X_train[np.random.randint(0, X_train.shape[0], size=BATCH_SIZE)]
| # Sinh                           | ra noise ngẫu         | nhiên            |                    |         |     |     |
| -------------------------------- | --------------------- | ---------------- | ------------------ | ------- | --- | --- |
| noise                            | = np.random.normal(0, | 1,               | size=(BATCH_SIZE,  | z_dim)) |     |     |
| # Dùng                           | Generator sinh        | ra ảnh từ        | noise              |         |     |     |
| generated_images                 | =                     | g.predict(noise) |                    |         |     |     |
| X = np.concatenate((image_batch, |                       |                  | generated_images)) |         |     |     |
# Tạo label
y = np.zeros(2*BATCH_SIZE)
y[:BATCH_SIZE] = 0.9 # gán label bằng 1 cho những ảnh từ MNIST dataset và 0 cho ảnh sinh ra bởi Generator
| # Train     | discriminator         |     |     |     |     |     |
| ----------- | --------------------- | --- | --- | --- | --- | --- |
| d.trainable | = True                |     |     |     |     |     |
| d_loss      | = d.train_on_batch(X, | y)  |     |     |     |     |

20.4 Code 277
KhitrainGeneratortacũngsinhra128ảnhfaketừnoisevector,nhưngtagánlabelchoảnhgiảlà1
vìtamuốnnóhọcđểđánhlừađượcDiscriminator.KhitrainGeneratorthìtakhôngcậpnhậtcáchệ
sốcủaDiscriminator,vìmỗimạngcómụctiêuriêng.
| # Train | generator             |     |                      |     |         |
| ------- | --------------------- | --- | -------------------- | --- | ------- |
| noise   | = np.random.normal(0, |     | 1, size=(BATCH_SIZE, |     | z_dim)) |
# Khi train Generator gán label bằng 1 cho những ảnh sinh ra bởi Generator -> cố gắng lừa Discriminator.
y2 = np.ones(BATCH_SIZE)
# Khi train Generator thì không cập nhật hệ số của Discriminator.
| d.trainable | = False                     |     |     |     |     |
| ----------- | --------------------------- | --- | --- | --- | --- |
| g_loss      | = gan.train_on_batch(noise, |     |     | y2) |     |
CodeGANsinhracácchữsốgiốngvớidữliệutrongbộMNISTdataset
| # Thêm              | thư viện |                 |             |       |     |
| ------------------- | -------- | --------------- | ----------- | ----- | --- |
| from keras.datasets |          | import          | mnist       |       |     |
| from keras.utils    |          | import np_utils |             |       |     |
| from keras.models   |          | import          | Sequential, | Model |     |
from keras.layers import Input, Dense, Dropout, Activation, Flatten
| from keras.layers.advanced_activations |                   |               |         | import              | LeakyReLU |
| -------------------------------------- | ----------------- | ------------- | ------- | ------------------- | --------- |
| from keras.optimizers                  |                   | import        | Adam,   | RMSprop             |           |
| import                                 | numpy as          | np            |         |                     |           |
| import                                 | matplotlib.pyplot |               | as plt  |                     |           |
| import                                 | random            |               |         |                     |           |
| from tqdm                              | import            | tqdm_notebook |         |                     |           |
| # Lấy                                  | dữ liệu từ        | bộ MNIST      |         |                     |           |
| (X_train,                              | Y_train),         | (X_test,      | Y_test) | = mnist.load_data() |           |
# Tiền xử lý dữ liệu, reshape từ ảnh xám 28*28 thành vector 784 chiều và đưa dữ liệu từ scale [0, 255] về [0, 1]
| X_train | = X_train.reshape(60000,        |     |      | 784) |     |
| ------- | ------------------------------- | --- | ---- | ---- | --- |
| X_test  | = X_test.reshape(10000,         |     | 784) |      |     |
| X_train | = X_train.astype('float32')/255 |     |      |      |     |
X_test.astype('float32')/255
| X_test     | =     |        |     |     |     |
| ---------- | ----- | ------ | --- | --- | --- |
| # Số chiều | noise | vector |     |     |     |
| z_dim      | = 100 |        |     |     |     |
# Optimizer
| adam =    | Adam(lr=0.0002, | beta_1=0.5) |     |     |     |
| --------- | --------------- | ----------- | --- | --- | --- |
| # Mô hình | Generator       |             |     |     |     |
g = Sequential()
g.add(Dense(256, input_dim=z_dim, activation=LeakyReLU(alpha=0.2)))
| g.add(Dense(512,  |     | activation=LeakyReLU(alpha=0.2))) |     |     |     |
| ----------------- | --- | --------------------------------- | --- | --- | --- |
| g.add(Dense(1024, |     | activation=LeakyReLU(alpha=0.2))) |     |     |     |
# Vì dữ liệu ảnh MNIST đã chuẩn hóa về [0, 1] nên hàm G khi sinh ảnh ra cũng cần sinh ra ảnh có pixel value trong khoảng [0, 1] => hàm sigmoid được chọn
activation='sigmoid'))
g.add(Dense(784,
g.compile(loss='binary_crossentropy', optimizer=adam, metrics=['accuracy'])
| # Mô hình | Discriminator |     |     |     |     |
| --------- | ------------- | --- | --- | --- | --- |

| 278 |     |     |     |     |     |     | Chương | 20. Giới thiệu | về GAN |
| --- | --- | --- | --- | --- | --- | --- | ------ | -------------- | ------ |
d = Sequential()
d.add(Dense(1024, input_dim=784, activation=LeakyReLU(alpha=0.2)))
d.add(Dropout(0.3))
| d.add(Dense(512, |     |     | activation=LeakyReLU(alpha=0.2))) |     |     |     |     |     |     |
| ---------------- | --- | --- | --------------------------------- | --- | --- | --- | --- | --- | --- |
d.add(Dropout(0.3))
| d.add(Dense(256, |     |     | activation=LeakyReLU(alpha=0.2))) |     |     |     |     |     |     |
| ---------------- | --- | --- | --------------------------------- | --- | --- | --- | --- | --- | --- |
d.add(Dropout(0.3))
| # Hàm          | sigmoid | cho                    | bài toán | binary | classification |     |     |     |     |
| -------------- | ------- | ---------------------- | -------- | ------ | -------------- | --- | --- | --- | --- |
| d.add(Dense(1, |         | activation='sigmoid')) |          |        |                |     |     |     |     |
d.compile(loss='binary_crossentropy', optimizer=adam, metrics=['accuracy'])
| d.trainable |                       | = False |         |     |     |     |     |     |     |
| ----------- | --------------------- | ------- | ------- | --- | --- | --- | --- | --- | --- |
| inputs      | = Input(shape=(z_dim, |         |         |     | ))  |     |     |     |     |
| hidden      | = g(inputs)           |         |         |     |     |     |     |     |     |
| output      | = d(hidden)           |         |         |     |     |     |     |     |     |
| gan =       | Model(inputs,         |         | output) |     |     |     |     |     |     |
gan.compile(loss='binary_crossentropy', optimizer=adam, metrics=['accuracy'])
| # Hàm | vẽ loss | function |     |     |     |     |     |     |     |
| ----- | ------- | -------- | --- | --- | --- | --- | --- | --- | --- |
def plot_loss(losses):
| d_loss |     | = [v[0] | for v | in losses["D"]] |     |     |     |     |     |
| ------ | --- | ------- | ----- | --------------- | --- | --- | --- | --- | --- |
| g_loss |     | = [v[0] | for v | in losses["G"]] |     |     |     |     |     |
plt.figure(figsize=(10,8))
| plt.plot(d_loss, |     |     | label="Discriminator |     |     | loss") |     |     |     |
| ---------------- | --- | --- | -------------------- | --- | --- | ------ | --- | --- | --- |
| plt.plot(g_loss, |     |     | label="Generator     |     |     | loss") |     |     |     |
plt.xlabel('Epochs')
plt.ylabel('Loss')
plt.legend()
plt.show()
| # Hàm                       | vẽ sample |                     | từ Generator                     |         |     |                   |         |         |     |
| --------------------------- | --------- | ------------------- | -------------------------------- | ------- | --- | ----------------- | ------- | ------- | --- |
| def plot_generated(n_ex=10, |           |                     |                                  | dim=(1, |     | 10), figsize=(12, |         | 2)):    |     |
| noise                       | =         | np.random.normal(0, |                                  |         | 1,  | size=(n_ex,       | z_dim)) |         |     |
| generated_images            |           |                     | = g.predict(noise)               |         |     |                   |         |         |     |
| generated_images            |           |                     | = generated_images.reshape(n_ex, |         |     |                   |         | 28, 28) |     |
plt.figure(figsize=figsize)
| for | i in                | range(generated_images.shape[0]): |     |         |     |                          |     |     |                |
| --- | ------------------- | --------------------------------- | --- | ------- | --- | ------------------------ | --- | --- | -------------- |
|     | plt.subplot(dim[0], |                                   |     | dim[1], |     | i+1)                     |     |     |                |
|     |                     |                                   |     |         |     | interpolation='nearest', |     |     | cmap='gray_r') |
plt.imshow(generated_images[i],
plt.axis('off')
plt.tight_layout()
plt.show()
# Lưu giá trị loss và accuracy của Discriminator và Generator
| losses | = {"D":[], |     | "G":[]} |     |     |     |     |     |     |
| ------ | ---------- | --- | ------- | --- | --- | --- | --- | --- | --- |

| 20.5                | Bài tập |        |                        |            |                  |       |               |     | 279 |
| ------------------- | ------- | ------ | ---------------------- | ---------- | ---------------- | ----- | ------------- | --- | --- |
| def train(epochs=1, |         |        |                        | plt_frq=1, | BATCH_SIZE=128): |       |               |     |     |
| #                   | Tính    | số lần | chạy                   | trong      | mỗi              | epoch |               |     |     |
| batchCount          |         |        | = int(X_train.shape[0] |            |                  |       | / BATCH_SIZE) |     |     |
print('Epochs:',
epochs)
| print('Batch |     |     | size:', |     |     |     |     |     |     |
| ------------ | --- | --- | ------- | --- | --- | --- | --- | --- | --- |
BATCH_SIZE)
| print('Batches |     |                           | per                | epoch:',  | batchCount) |             |            |              |       |
| -------------- | --- | ------------------------- | ------------------ | --------- | ----------- | ----------- | ---------- | ------------ | ----- |
| for            | e   | in tqdm_notebook(range(1, |                    |           |             | epochs+1)): |            |              |       |
|                | if  | e ==                      | 1 or               | e%plt_frq | ==          | 0:          |            |              |       |
|                |     | print('-'*15,             |                    |           | 'Epoch      | %d' %       | e, '-'*15) |              |       |
|                | for | _ in                      | range(batchCount): |           |             |             |            |              |       |
|                |     | # Lấy                     | ngẫu               | nhiên     | các         | ảnh từ      | MNIST      | dataset (ảnh | thật) |
image_batch = X_train[np.random.randint(0, X_train.shape[0], size=BATCH_SIZE)]
|     |     | # Sinh           | ra                           | noise               | ngẫu               | nhiên  |     |                    |         |
| --- | --- | ---------------- | ---------------------------- | ------------------- | ------------------ | ------ | --- | ------------------ | ------- |
|     |     | noise            | =                            | np.random.normal(0, |                    |        | 1,  | size=(BATCH_SIZE,  | z_dim)) |
|     |     | # Dùng           | Generator                    |                     | sinh               | ra ảnh | từ  | noise              |         |
|     |     | generated_images |                              |                     | = g.predict(noise) |        |     |                    |         |
|     |     | X =              | np.concatenate((image_batch, |                     |                    |        |     | generated_images)) |         |
|     |     | # Tạo            | label                        |                     |                    |        |     |                    |         |
|     |     | y =              | np.zeros(2*BATCH_SIZE)       |                     |                    |        |     |                    |         |
y[:BATCH_SIZE] = 0.9 # gán label bằng 0.9 cho những ảnh từ MNIST dataset và 0 cho ảnh sinh ra bởi Generator
|     |     | # Train     |     | discriminator       |      |     |     |                   |         |
| --- | --- | ----------- | --- | ------------------- | ---- | --- | --- | ----------------- | ------- |
|     |     | d.trainable |     | =                   | True |     |     |                   |         |
|     |     | d_loss      | =   | d.train_on_batch(X, |      |     | y)  |                   |         |
|     |     | # Train     |     | generator           |      |     |     |                   |         |
|     |     | noise       | =   | np.random.normal(0, |      |     | 1,  | size=(BATCH_SIZE, | z_dim)) |
# Khi train Generator gán label bằng 1 cho những ảnh sinh ra bởi Generator -> cố gắng lừa Discriminator.
|     |     | y2  | = np.ones(BATCH_SIZE) |     |     |     |     |     |     |
| --- | --- | --- | --------------------- | --- | --- | --- | --- | --- | --- |
# Khi train Generator thì không cập nhật hệ số của Discriminator.
|     |     | d.trainable |          | =                         | False |     |     |     |     |
| --- | --- | ----------- | -------- | ------------------------- | ----- | --- | --- | --- | --- |
|     |     | g_loss      | =        | gan.train_on_batch(noise, |       |     |     | y2) |     |
|     | #   | Lưu loss    | function |                           |       |     |     |     |     |
losses["D"].append(d_loss)
losses["G"].append(g_loss)
|     | #   | Vẽ các | số   | được sinh | ra  | để kiểm | tra | kết quả |     |
| --- | --- | ------ | ---- | --------- | --- | ------- | --- | ------- | --- |
|     | if  | e ==   | 1 or | e%plt_frq | ==  | 0:      |     |         |     |
plot_generated()
plot_loss(losses)
| # Train           | GAN | model |             |     |                 |     |     |     |     |
| ----------------- | --- | ----- | ----------- | --- | --------------- | --- | --- | --- | --- |
| train(epochs=200, |     |       | plt_frq=20, |     | BATCH_SIZE=128) |     |     |     |     |
20.5 Bài tập
1. TìmcácmạngGANcóthểsinhraảnhmặtngườitốtnhấthiệnnay.

| 280 | Chương | 20. Giới thiệu | về GAN |
| --- | ------ | -------------- | ------ |
2. DùngmạngGANsinhracácảnhtrongbộdữliệucifar-10
3. Tìmhiểuvềvariationalautoencoder(VAE),mộtmôhìnhsinhkhácgiốngnhưGAN.

21. Deep Convolutional GAN (DCGAN)
Bài trước tôi đã giới thiệu về GAN, cấu trúc mạng GAN và hướng dẫn dùng GAN để sinh các
sốtrongbộdữliệuMNIST.TuynhiênmôhìnhcủaGeneratorvàDiscriminatorđềudùngNeural
Network.TrongkhiởbàiCNNtôiđãbiếtCNNxửlýdữliệuảnhtốthơnvàhiệuquảhơnrấtnhiều
sovớiNeuralNetworktruyềnthống.VậynênbàinàytôisẽhướngdẫnápdụngCNNvàomôhình
GANbàitrước,môhìnhđấygọilàDeepConvolutionalGAN(DCGAN).
Bàitoán:DùngmạngGANsinhracácảnhgiốngvớidữliệutrongCIFAR-10dataset.
CIFAR-10datasetbaogồm60000ảnhmàukíchthước32x32thuộc10thểloạikhácnhau.Mỗithể
loạicó6000ảnh.Vídụảnhcifar10ởhình21.1
21.1 Cấu trúc mạng
Nhắclạibàitrước1chútthìGANgồm2mạnglàgeneratorvàdiscriminator.Trongkhidiscriminator
đượctrainđểphânbiệt ảnhthật(trongdataset)và ảnhfake(dogeneratorsinhra), thìgenerator
đượctrainđểđánhlừadiscriminator.Ởbàitrướcthìcảgeneratorvàdiscriminatorđềuđượcxây
bằng mạng neural network thông thường với các fully connected layer, bài này thì generator và
discriminator được xây dựng bằng mô hình CNN với 2 layers chính là convolutional layer và
transposedconvolutionallayer.
21.1.1 Generator
MạngGeneratornhằmmụcđíchsinhảnhfake,inputlànoisevectorkíchthước128vàoutputvà
ảnhfakecùngkíchthướcảnhthật(32*32*3)

282 Chương 21. Deep Convolutional GAN (DCGAN)
Hình21.1:Dữliệucifar-10
Hình21.2:MôhìnhgeneratorcủaDCGAN
Cáclayertrongmạng
• Dense(fully-connected)layer:128*1->2048*1
• Flattenchuyểntừvectorvềdạngtensor3d,2048*1->2*2*512
• Transposedconvolutionstride=2,kernel=256,2*2*512->4*4*256
• Transposedconvolutionstride=2,kernel=128,4*4*256->8*8*128
• Transposedconvolutionstride=2,kernel=64,8*8*128->16*16*64
• Transposedconvolutionstride=2,kernel=3,16*16*64->32*32*3
Đầutiênthìinputnoise(128)đượcdùngfull-connectedlayerchuyểnthành2048(=2*2*512).
Số2048đượcchọnđểreshapevềdạngtensor3d(2*2*512).Sauđótransposedconvolutionvới
stride=2đượcdùngđểtăngkíchthướctensorlêndần4*4->8*8->16*16->32*32.Chotớikhi
kíchthướctensor32*32(bằngđúngwidth,heightcủaảnhtrongCIFAR-10dataset)thìtadùng3
kernelđểrađúngshapecủaảnh.
Mọi người để ý thấy là khi width, height tăng thì depth sẽ giảm, cũng giống như trong mạng

21.1 Cấu trúc mạng 283
CNNbìnhthườngwidth,heightgiảmthìdepthsẽtăng.
Transposedconvolution
Transposedconvolutionhaydeconvolutioncóthểcoilàphéptoánngượccủaconvolution.Nếunhư
convolutionvớistride>1giúplàmgiảmkíchthướccủaảnhthìtransposedconvolutionvớistride>
1sẽlàmtăngkíchthướcảnh.Vídụstride=2vàpadding=’SAME’sẽgiúpgấpđôiwidth,height
kíchthướccủaảnh.
Transposed convolution có 2 kiểu định nghĩa Kiểu 1 Kiểu 1 được định nghĩa đơn giản hơn
lấytừsáchDiveintodeeplearning.Ýtưởngđơngiảnlàtransposedconvolutionlàphéptínhngược
củaconvolution.
Hình21.3:Convolutions=1,p=0
Nếunhưởphéptínhconvolutionthì1vùngkíchthước2*2đượcnhânelement-wisevớikernelvà
tínhtổngviếtraởoutputthìởphéptínhtransposedconvolutionmỗiphầntửởinputsẽđượcnhân
vớikernelvàmatrậnkếtquảcùngkíchthướcvớikernelđượcviếtvàooutput.Nếucácphầntửở
outputviếtđèlênnhauthìtasẽcộngdồnvào.
Hình21.4:Transposedconvolutionvớis=1,p=0
Stridetrongtransposedconvolutionđượcđịnhnghĩalàsốbướcnhảykhiviếtkếtquảramatrận
output

284 Chương 21. Deep Convolutional GAN (DCGAN)
Hình21.5:Transposedconvolutionvớis=2,p=0
Vớipaddingthìtatínhtoánbìnhthườngnhưvớip=0sauđókếtquảtasẽbỏphàngvàcộtở4cạnh
(trên,dưới,trái,phải)
Hình21.6:Transposedconvolutions=2,p=1
Kiểu2Kiểuđịnhnghĩathứ2thìphứctạphơnnhưnglạicóvẻchuẩnvàhaygặphơn,nguồn.
Ý nghĩa của stride và padding ở đây là khi ta thực hiện phép tính convolution trên output sẽ
đượckíchthướcgiốnginput.
Hình21.7:Cácbướcthựchiệntransposedconvolution
Mọingườiđểýlàbướctínhzđểchèn0vàogiữahaytínhlạipaddingp’đểthêmvàomụcđíchcuối
cùngchỉlàđểconvolutiontrênoutputvớis,psẽđượcinput.

21.2 Tips 285
z = s - 1 = 0 hàng / cột chèn vào giữa, p’ = k - p - 1 = 2 padding input. Màu xanh dương là
input,xanhlácâyđậmlàoutput.
Ta thấy phép tính convolution với input 4*4 , kernel size 3*3 , s = 1, p = 0 thì output kích
thước2*2.Ngượclạiphéptínhtransposedconvolution:inputlà2*2,kernelsizelà3*3,s=1,p=
0thìoutputsẽcókíchthước4*4.
z = s - 1 = 1 hàng / cột chèn vào giữa, p’ = k - p - 1 = 1 padding input. Màu xanh dương là
input,xanhlácâyđậmlàoutput.Nếumọingườichecklạithìphéptínhconvolutionvớiinput5*5,
kernelsize3*3,s=2,p=1sẽđượcoutputkíchthước3*3.
21.1.2 Discriminator
MạngDiscriminatornhằmmụcđíchphânbiệtảnhthậttừdatasetvàảnhfakedoGeneratorsinhra,
inputlàảnhkíchthước(32*32*3),outputlàảnhthậthayfake(binaryclassification)
Hình21.8:MôhìnhdiscriminatorcủaDCGAN
Môhìnhdiscriminatorđốixứnglạivớimôhìnhgenerator.Ảnhinputđượcđiquaconvolutionvới
stride=2đểgiảmkíchthướcảnhtừ32*32->16*16->8*8->4*4->2*2.Khigiảmkíchthướcthì
depthtăngdần.Cuốicùngthìtensorshape2*2*512đượcreshapevềvector2048vàdùng1lớp
fullyconnectedchuyểntừ2048dvề1d.
LossfunctionđượcsửdụnggiốngnhưbàitrướcvềGAN.
21.2 Tips
ĐâylàmộtsốtipsđểbuildmodelvàtrainDCGAN
• DùngReLUtronggeneratortrừoutputlayer
• Outputlayertronggeneratordùngtanh(-1,1)vàscaleảnhinputvề(-1,1)sẽchokếtquảtốt
hơndùngsigmoidvàscaleảnhvề(0,1)hoặcđểnguyênảnh.
• SửdụngLeakyReLUtrongdiscriminator
• Thaythếmaxpoolingbằngconvolutionvớistride=2
• Sửdụngtransposedconvolutionđểupsampling
• Sửdụngbatchnormtừoutputlayertronggeneratorvàinputlayertrongdiscriminator

| 286 |     |     | Chương | 21. Deep Convolutional | GAN (DCGAN) |
| --- | --- | --- | ------ | ---------------------- | ----------- |
21.3 Code
Ảnh CIFAR-10 được scale về (-1, 1) để cùng scale với ảnh sinh ra bởi generator khi dùng tanh
activation.
def get_data():
| (X_train, | y_train),                    | (X_test, | y_test) | = cifar10.load_data() |     |
| --------- | ---------------------------- | -------- | ------- | --------------------- | --- |
| X_train   | = X_train.astype(np.float32) |          |         |                       |     |
| X_test    | = X_test.astype(np.float32)  |          |         |                       |     |
| X_train   | = 2*(X_train/255)-1          |          |         |                       |     |
| X_test    | = 2*(X_train/255)-1          |          |         |                       |     |
| return    | X_train, X_test              |          |         |                       |     |
Ởnhữngepochđầutiênthìgeneratorchỉsinhranoise.
Hình21.9:Ảnhsinhrabởigeneratorsau10epochs
Tuynhiênsau150epochthìmạngđãhọcđượcthuộctínhcủaảnhtrongdữliệuCIFAR-10vàcó
thểsinhrađượchìnhconchim,ôtô.
Hình21.10:Ảnhsinhrabởigeneratorsau150epochs

21.3 Code 287
| from tqdm import | tqdm_notebook |     |     |     |     |
| ---------------- | ------------- | --- | --- | --- | --- |
import matplotlib
| import matplotlib.pylab         |        | as plt             |                  |                    |       |
| ------------------------------- | ------ | ------------------ | ---------------- | ------------------ | ----- |
| from math import                | ceil   |                    |                  |                    |       |
| import numpy as                 | np     |                    |                  |                    |       |
| from keras.models               | import | Sequential,        | Model            |                    |       |
| from keras.layers               | import | Input,             | ReLU, LeakyReLU, |                    | Dense |
| from keras.layers.core          |        | import Activation, |                  | Reshape            |       |
| from keras.layers.normalization |        |                    | import           | BatchNormalization |       |
from keras.layers.convolutional import Conv2D, Conv2DTranspose
| from keras.layers.core    |        | import Flatten |              |        |     |
| ------------------------- | ------ | -------------- | ------------ | ------ | --- |
| from keras.optimizers     | import | SGD,           | Adam         |        |     |
| from keras.datasets       | import | cifar10        |              |        |     |
| from keras.initializers   |        | import         | RandomNormal |        |     |
| def build_generator(z_dim |        | = 128,         | n_filter     | = 64): |     |
init = RandomNormal(stddev=0.02)
G = Sequential()
G.add(Dense(2*2*n_filter*8, input_shape=(z_dim,), use_bias=True, kernel_initializer=init))
# 2*2*512
G.add(Reshape((2,2,n_filter*8)))
G.add(BatchNormalization())
G.add(LeakyReLU(0.2))
# 4*4*256
padding='same',
G.add(Conv2DTranspose(n_filter*4, kernel_size=(5,5), strides=2, use_bias=True, kernel_initializer=init))
G.add(BatchNormalization())
G.add(LeakyReLU(0.2))
# 8*8*128
G.add(Conv2DTranspose(n_filter*2, kernel_size=(5,5), strides=2, padding='same', use_bias=True, kernel_initializer=init))
G.add(BatchNormalization())
G.add(LeakyReLU(0.2))
# 16*16*64
padding='same',
G.add(Conv2DTranspose(n_filter, kernel_size=(5,5), strides=2, use_bias=True, kernel_initializer=init))
G.add(BatchNormalization())
G.add(LeakyReLU(0.2))
# 32*32*3
G.add(Conv2DTranspose(3, kernel_size=(5,5), strides=2, padding='same', use_bias=True, kernel_initializer=init))
G.add(BatchNormalization())
G.add(Activation('tanh'))
| print('Build | Generator') |     |     |     |     |
| ------------ | ----------- | --- | --- | --- | --- |
print(G.summary())

| 288                                            |                           |     | Chương | 21. Deep Convolutional | GAN (DCGAN) |
| ---------------------------------------------- | ------------------------- | --- | ------ | ---------------------- | ----------- |
| return                                         | G                         |     |        |                        |             |
| def build_discriminator(input_shape=(32,32,3), |                           |     |        | n_filter=64):          |             |
| init =                                         | RandomNormal(stddev=0.02) |     |        |                        |             |
| D = Sequential()                               |                           |     |        |                        |             |
# 16*16*64
padding='same',
D.add(Conv2D(n_filter, input_shape=input_shape, kernel_size=(5,5), strides=2, use_bias=True, kernel_initializer=init))
D.add(LeakyReLU(0.2))
# 8*8*64
padding='same',
D.add(Conv2D(n_filter*2, kernel_size=(5,5), strides=2, use_bias=True, kernel_initializer=init))
D.add(BatchNormalization())
D.add(LeakyReLU(0.2))
# 4*4*64
D.add(Conv2D(n_filter*4, kernel_size=(5,5), strides=2, padding='same', use_bias=True, kernel_initializer=init))
D.add(BatchNormalization())
D.add(LeakyReLU(0.2))
# 2*2*64
padding='same',
D.add(Conv2D(n_filter*8, kernel_size=(5,5), strides=2, use_bias=True, kernel_initializer=init))
D.add(BatchNormalization())
D.add(LeakyReLU(0.2))
D.add(Flatten())
| D.add(Dense(1, | kernel_initializer=init)) |     |     |     |     |
| -------------- | ------------------------- | --- | --- | --- | --- |
D.add(Activation('sigmoid'))
| print('Build | discriminator') |     |     |     |     |
| ------------ | --------------- | --- | --- | --- | --- |
print(D.summary())
| return | D   |     |     |     |     |
| ------ | --- | --- | --- | --- | --- |
def get_data():
| (X_train,               | y_train),                    | (X_test,   | y_test) | = cifar10.load_data() |     |
| ----------------------- | ---------------------------- | ---------- | ------- | --------------------- | --- |
| X_train                 | = X_train.astype(np.float32) |            |         |                       |     |
| X_test                  | = X_test.astype(np.float32)  |            |         |                       |     |
| X_train                 | = 2*(X_train/255)-1          |            |         |                       |     |
| X_test                  | = 2*(X_train/255)-1          |            |         |                       |     |
| return                  | X_train, X_test              |            |         |                       |     |
| def plot_images(images, |                              | filename): |         |                       |     |

21.3 Code 289
| h,                       | w, c = | images.shape[1:]                 |      |         |              |            |     |       |     |
| ------------------------ | ------ | -------------------------------- | ---- | ------- | ------------ | ---------- | --- | ----- | --- |
| grid_size                |        | = ceil(np.sqrt(images.shape[0])) |      |         |              |            |     |       |     |
| images                   | =      | (images                          | + 1) | / 2.    | * 255.       |            |     |       |     |
| images                   | =      | images.astype(np.uint8)          |      |         |              |            |     |       |     |
| images                   | =      | (images.reshape(grid_size,       |      |         |              | grid_size, |     | h, w, | c)  |
|                          |        | .transpose(0,                    |      | 2,      | 1, 3,        | 4)         |     |       |     |
|                          |        | .reshape(grid_size*h,            |      |         | grid_size*w, |            |     | c))   |     |
| #plt.figure(figsize=(16, |        |                                  |      | 16))    |              |            |     |       |     |
| plt.imsave(filename,     |        |                                  |      | images) |              |            |     |       |     |
plt.imshow(images)
plt.show()
| def plot_losses(losses_d, |      |                   |     | losses_g, | filename):     |     |     |     |     |
| ------------------------- | ---- | ----------------- | --- | --------- | -------------- | --- | --- | --- | --- |
| fig,                      | axes | = plt.subplots(1, |     |           | 2, figsize=(8, |     | 2)) |     |     |
axes[0].plot(losses_d)
axes[1].plot(losses_g)
axes[0].set_title("losses_d")
axes[1].set_title("losses_g")
plt.tight_layout()
plt.savefig(filename)
#plt.close()
def train(n_filter=64, z_dim=100, lr_d=2e-4, lr_g=2e-4, epochs=300, batch_size=128,
|             | epoch_per_checkpoint=1, |                    |     |     | n_checkpoint_images=36, |     |     |     | verbose=10): |
| ----------- | ----------------------- | ------------------ | --- | --- | ----------------------- | --- | --- | --- | ------------ |
| X_train,_   |                         | = get_data()       |     |     |                         |     |     |     |              |
| image_shape |                         | = X_train[0].shape |     |     |                         |     |     |     |              |
print('Image shape {}, min val {}, max val {}'.format(image_shape, np.min(X_train[0]), np.max(X_train[0])))
'real_image.png')
plot_images(X_train[:n_checkpoint_images],
| # Build | model                            |               |     |     |           |           |     |     |     |
| ------- | -------------------------------- | ------------- | --- | --- | --------- | --------- | --- | --- | --- |
| G =     | build_generator(z_dim,           |               |     |     | n_filter) |           |     |     |     |
| D =     | build_discriminator(image_shape, |               |     |     |           | n_filter) |     |     |     |
| # Loss  | for                              | discriminator |     |     |           |           |     |     |     |
loss='binary_crossentropy', metrics=['binary_accuracy'])
| D.compile(Adam(lr=lr_d, |     |     |     | beta_1=0.5), |     |     |     |     |     |
| ----------------------- | --- | --- | --- | ------------ | --- | --- | --- | --- | --- |
# D(G(X))
| D.trainable |                       | = False         |     |                  |     |     |     |     |     |
| ----------- | --------------------- | --------------- | --- | ---------------- | --- | --- | --- | --- | --- |
| z =         | Input(shape=(z_dim,)) |                 |     |                  |     |     |     |     |     |
| D_of_G      | =                     | Model(inputs=z, |     | outputs=D(G(z))) |     |     |     |     |     |
| # Loss      | for                   | generator       |     |                  |     |     |     |     |     |
D_of_G.compile(Adam(lr=lr_d, beta_1=0.5), loss='binary_crossentropy', metrics=['binary_accuracy'])
| # Labels    |     | for computing                 |     | the    | losses |     |     |     |     |
| ----------- | --- | ----------------------------- | --- | ------ | ------ | --- | --- | --- | --- |
| real_labels |     | = np.ones(shape=(batch_size,  |     |        |        |     | 1)) |     |     |
| fake_labels |     | = np.zeros(shape=(batch_size, |     |        |        |     | 1)) |     |     |
| losses_d,   |     | losses_g                      | =   | [], [] |        |     |     |     |     |

| 290   |            |              | Chương |            | 21. Deep | Convolutional | GAN (DCGAN) |
| ----- | ---------- | ------------ | ------ | ---------- | -------- | ------------- | ----------- |
| # fix | a z vector | for training |        | evaluation |          |               |             |
z_fixed = np.random.uniform(-1, 1, size=(n_checkpoint_images, z_dim))
| for e | in tqdm_notebook(range(1, |     |     | epochs+1)): |     |     |     |
| ----- | ------------------------- | --- | --- | ----------- | --- | --- | --- |
n_steps = X_train.shape[0]//batch_size
for i in range(n_steps):
|     | # Train     | discriminator                            |     |     |     |     |     |
| --- | ----------- | ---------------------------------------- | --- | --- | --- | --- | --- |
|     | D.trainable | = True                                   |     |     |     |     |     |
|     | real_images | = X_train[i*batch_size:(i+1)*batch_size] |     |     |     |     |     |
loss_d_real = D.train_on_batch(x=real_images, y=real_labels)[0]
|     | z = np.random.uniform(-1, |                         |     | 1,  | size=(batch_size, |     | z_dim)) |
| --- | ------------------------- | ----------------------- | --- | --- | ----------------- | --- | ------- |
|     | fake_images               | = G.predict_on_batch(z) |     |     |                   |     |         |
loss_d_fake = D.train_on_batch(x=fake_images, y=fake_labels)[0]
|     | loss_d      | = loss_d_real                |     | + loss_d_fake |     |                   |     |
| --- | ----------- | ---------------------------- | --- | ------------- | --- | ----------------- | --- |
|     | # Train     | generator                    |     |               |     |                   |     |
|     | D.trainable | = False                      |     |               |     |                   |     |
|     | loss_g      | = D_of_G.train_on_batch(x=z, |     |               |     | y=real_labels)[0] |     |
losses_d.append(loss_d)
losses_g.append(loss_g)
|     | if i ==            | 0 and e%verbose |                      | ==     | 0:  |          |     |
| --- | ------------------ | --------------- | -------------------- | ------ | --- | -------- | --- |
|     | print('Epoch       |                 | {}'.format(e))       |        |     |          |     |
|     | fake_images        |                 | = G.predict(z_fixed) |        |     |          |     |
|     | #print("\tPlotting |                 |                      | images | and | losses") |     |
plot_images(fake_images, "Images1/fake_images_e_{}.png".format(e))
|     | #plot_losses(losses_d, |     |     |     | losses_g, | "losses.png") |     |
| --- | ---------------------- | --- | --- | --- | --------- | ------------- | --- |
train()
21.4 Bài tập
1. DùngmạngGANsinhraảnhmặtngườitrongbộdữliệuCelebA
2. TìmhiểucáchđánhgiámạngGAN?Làmsaođểđánhgiáđượcảnhsinhrachấtlươngcótốt
không?ảnhsinhracóđadạngkhông?.

| 22. Conditional | GAN | (cGAN) |
| --------------- | --- | ------ |
BàitrướctôigiớithiệuvềDCGAN,dùngdeepconvolutionalnetworktrongmôhìnhGAN.Tuy
nhiênkhitatrainGANxongrồidùnggeneratorđểsinhảnhmớigiốngtrongdatasettôikhôngkiểm
soátđượclàảnhsinhragiốngcategorynàotrongdataset.VídụnhưdùngGANđểsinhcácchữsố
trongbộMNIST,thìkhitrainxongvàdùnggeneratorsinhảnhthìtôikhôngbiếtđượcảnhsinhra
sẽlàsốmấy(0->9).Bàitoánhômnaymuốnkiểmsoátđượcgeneratorsinhraảnhtheo1category
nhấtđịnh.Vídụcóthểchỉđịnhgeneratorsinhrasố1chẳnghạn.MôhìnhđấygọilàConditional
GAN(cGAN).
22.1 Fashion-MNIST
DữliệuFashion-MNISTvềquầnáo,giàydépgồm60000ảnhtrainingvà10000ảnhtest.Ảnhxám
kínhthước28*28thuộc10lớpkhácnhau.
0 T-shirt/top
1 Trouser
2 Pullover
|     | 3   | Dress |
| --- | --- | ----- |
|     | 4   | Coat  |
5 Sandal
|     | 6   | Shirt |
| --- | --- | ----- |
7 Sneaker
|     | 8   | Bag |
| --- | --- | --- |
9 Ankleboot
BàitoánhômnaysẽdùngcGANđểsinhradữliệutrongtừngthểloạiởdữliệuFashion-MNIST
nhưsinhracácảnháoShirt.VídụdữliệuFashion-MNISTởhình22.1

292 Chương 22. Conditional GAN (cGAN)
Hình22.1:ẢnhdữliệuFashion-MNIST
22.2 Cấu trúc mạng
22.2.1 Generator
ỞbàitrướcthìGeneratorsinhảnhfaketừnoisevector.Cáihaycủarandomvectorlàcóthểsample
đượcnhiềugiátrịkhácnhau,thànhrakhitrainxongmạngGANthìcóthểsinhđượcnhiềuảnhfake
khácnhau.Tuynhiênlạikhôngthểkiểmsoátxemảnhsinhrathuộcthểloạinào(áo,giày,dép,...).
Bêncạnhnoisevectorz,tôisẽthêmvàoy,1sốtừ(0-9),mỗithểloạitrongdữliệuFashion-MNIST
sẽđượcencodevề1số.tôimongmuốnlàzvớisốynàothìsẽchoradữliệutươngứngthểloạiđấy.
Hình22.2:MôhìnhGeneratorcGAN
Input z là noise vector như bài trước, sau đấy được qua dense layer về kích thước 7*7*128 rồi

22.2 Cấu trúc mạng 293
reshapevềdạng3Dtensorkíchthước7x7x128(y1)
Input y là 1 số được đi qua embedding layer của keras, layer này giống như 1 dictionary map
mỗisốthànhmộtvector50*1,sauđóđượcquadensevớioutput49nodecuốicùngđượcreshape
về3Dtensorkíchthước7x7x1(y2)
Sau đó y1 và y2 được xếp chồng lên nhau thành tensor 3d kích thước 7*7*129, tiếp đi qua
transposedconvolutionđểtăngkíchthướclên14*14và28*28,cuốicùngchoraoutput28*28*1.
22.2.2 Discriminator
Discriminatormụcđíchphânbiệtảnthậttrongdatasetvàảnhfakesinhrabởigenerator.
Tương tự như ở trong generator bên cạnh ảnh, tôi sẽ thêm vào y, 1 số từ (0 - 9) tương ứng
vớithểloạitrongdữliệuFashion-MNIST.
Hình22.3:MôhìnhDiscriminatorcGAN
Inputylà1sốđượcđiquaembeddinglayercủakeras,layernàygiốngnhư1dictionarymapmỗisố
thànhmộtvector50*1,sauđóđượcquadensevớioutput28*28nodecuốicùngđượcreshapevề
3Dtensorkíchthước28x28x1(y1)
Sauđóy1vàảnhinputđượcxếpchồnglênnhauthànhtensor3dkíchthước28*28*2,sauđótensor
điquaconvolutionvớistride=2đểgiảmkíchthướcảnhtừ28*28->14*14->7*7.Khigiảmkích
thướcthìdepthtăngdần.Cuốicùngthìtensorshape2*2*512đượcreshapevềvector2048vàdùng
1lớpfullyconnectedchuyểntừ2048dvề1d.

294 Chương 22. Conditional GAN (cGAN)
22.2.3 Loss function
Hình22.4:LossfunctioncGAN
22.3 Code
SaukhitrainxongthìtôicóthểsinhraảnhtheotừngthểloạitrongFashion-MNIST.
Hình22.5:ẢnhsinhrabởicGAN
from numpy import expand_dims
from numpy import zeros
from numpy import ones
from numpy.random import randn
from numpy.random import randint
from keras.datasets.fashion_mnist import load_data
from keras.optimizers import Adam
from keras.models import Model
from keras.layers import Input

22.3 Code 295
| from keras.layers                            | import              | Dense           |            |               |                |            |
| -------------------------------------------- | ------------------- | --------------- | ---------- | ------------- | -------------- | ---------- |
| from keras.layers                            | import              | Reshape         |            |               |                |            |
| from keras.layers                            | import              | Flatten         |            |               |                |            |
| from keras.layers                            | import              | Conv2D          |            |               |                |            |
| from keras.layers                            | import              | Conv2DTranspose |            |               |                |            |
| from keras.layers                            | import              | LeakyReLU       |            |               |                |            |
| from keras.layers                            | import              | Dropout         |            |               |                |            |
| from keras.layers                            | import              | Embedding       |            |               |                |            |
| from keras.layers                            | import              | Concatenate     |            |               |                |            |
| def define_discriminator(in_shape=(28,28,1), |                     |                 |            |               | n_classes=10): |            |
| # label                                      | input               |                 |            |               |                |            |
| in_label                                     | = Input(shape=(1,)) |                 |            |               |                |            |
| # embedding                                  | for                 | categorical     |            | input         |                |            |
| li = Embedding(n_classes,                    |                     |                 |            | 50)(in_label) |                |            |
| # scale                                      | up to               | image           | dimensions | with          | linear         | activation |
| n_nodes                                      | = in_shape[0]       |                 | *          | in_shape[1]   |                |            |
li = Dense(n_nodes)(li)
| # reshape                  | to                         | additional |         | channel      |      |         |
| -------------------------- | -------------------------- | ---------- | ------- | ------------ | ---- | ------- |
| li = Reshape((in_shape[0], |                            |            |         | in_shape[1], |      | 1))(li) |
| # image                    | input                      |            |         |              |      |         |
| in_image                   | = Input(shape=in_shape)    |            |         |              |      |         |
| # concat                   | label                      | as a       | channel |              |      |         |
| merge                      | = Concatenate()([in_image, |            |         |              | li]) |         |
# downsample
| fe = Conv2D(64, |     | (3,3), | strides=(2,2), |     | padding='same')(merge) |     |
| --------------- | --- | ------ | -------------- | --- | ---------------------- | --- |
fe = LeakyReLU(alpha=0.2)(fe)
# downsample
padding='same')(fe)
| fe = Conv2D(128, |     | (3,3), |     | strides=(2,2), |     |     |
| ---------------- | --- | ------ | --- | -------------- | --- | --- |
fe = LeakyReLU(alpha=0.2)(fe)
| # flatten | feature | maps |     |     |     |     |
| --------- | ------- | ---- | --- | --- | --- | --- |
fe = Flatten()(fe)
# dropout
fe = Dropout(0.4)(fe)
# output
activation='sigmoid')(fe)
| out_layer | = Dense(1,         |     |             |            |            |     |
| --------- | ------------------ | --- | ----------- | ---------- | ---------- | --- |
| # define  | model              |     |             |            |            |     |
| model     | = Model([in_image, |     |             | in_label], | out_layer) |     |
| # compile | model              |     |             |            |            |     |
| opt =     | Adam(lr=0.0002,    |     | beta_1=0.5) |            |            |     |
model.compile(loss='binary_crossentropy', optimizer=opt, metrics=['accuracy'])
| return                           | model               |             |     |                |     |     |
| -------------------------------- | ------------------- | ----------- | --- | -------------- | --- | --- |
| def define_generator(latent_dim, |                     |             |     | n_classes=10): |     |     |
| # label                          | input               |             |     |                |     |     |
| in_label                         | = Input(shape=(1,)) |             |     |                |     |     |
| # embedding                      | for                 | categorical |     | input          |     |     |
| li = Embedding(n_classes,        |                     |             |     | 50)(in_label)  |     |     |
| # linear                         | multiplication      |             |     |                |     |     |

| 296 |         |     |     |     |     | Chương |     | 22. Conditional | GAN (cGAN) |
| --- | ------- | --- | --- | --- | --- | ------ | --- | --------------- | ---------- |
|     | n_nodes | = 7 | * 7 |     |     |        |     |                 |            |
li = Dense(n_nodes)(li)
|     | # reshape        | to                           | additional |            | channel |     |     |     |     |
| --- | ---------------- | ---------------------------- | ---------- | ---------- | ------- | --- | --- | --- | --- |
|     | li = Reshape((7, |                              |            | 7, 1))(li) |         |     |     |     |     |
|     | # image          | generator                    |            | input      |         |     |     |     |     |
|     | in_lat           | = Input(shape=(latent_dim,)) |            |            |         |     |     |     |     |
|     | # foundation     |                              | for        | 7x7 image  |         |     |     |     |     |
|     | n_nodes          | = 128                        | * 7        | * 7        |         |     |     |     |     |
gen = Dense(n_nodes)(in_lat)
gen = LeakyReLU(alpha=0.2)(gen)
|     | gen =      | Reshape((7,           |          | 7, 128))(gen) |       |     |     |     |     |
| --- | ---------- | --------------------- | -------- | ------------- | ----- | --- | --- | --- | --- |
|     | # merge    | image                 | gen      | and label     | input |     |     |     |     |
|     | merge      | = Concatenate()([gen, |          |               | li])  |     |     |     |     |
|     | # upsample |                       | to 14x14 |               |       |     |     |     |     |
padding='same')(merge)
|     | gen = | Conv2DTranspose(64, |     |     | (4,4), |     | strides=(2,2), |     |     |
| --- | ----- | ------------------- | --- | --- | ------ | --- | -------------- | --- | --- |
gen = LeakyReLU(alpha=0.2)(gen)
|     | # upsample |     | to 28x28 |     |     |     |     |     |     |
| --- | ---------- | --- | -------- | --- | --- | --- | --- | --- | --- |
padding='same')(gen)
|     | gen = | Conv2DTranspose(32, |     |     | (4,4), |     | strides=(2,2), |     |     |
| --- | ----- | ------------------- | --- | --- | ------ | --- | -------------- | --- | --- |
gen = LeakyReLU(alpha=0.2)(gen)
# output
|                         |                   |                  |                  |                   |               | activation='tanh', |            | padding='same')(gen) |     |
| ----------------------- | ----------------- | ---------------- | ---------------- | ----------------- | ------------- | ------------------ | ---------- | -------------------- | --- |
|                         | out_layer         | =                | Conv2D(1,        | (7,7),            |               |                    |            |                      |     |
|                         | # define          | model            |                  |                   |               |                    |            |                      |     |
|                         | model             | = Model([in_lat, |                  |                   | in_label],    |                    | out_layer) |                      |     |
|                         | return            | model            |                  |                   |               |                    |            |                      |     |
| def define_gan(g_model, |                   |                  | d_model):        |                   |               |                    |            |                      |     |
|                         | # make            | weights          | in               | the discriminator |               |                    | not        | trainable            |     |
|                         | d_model.trainable |                  |                  | = False           |               |                    |            |                      |     |
|                         | # get             | noise            | and label        | inputs            |               | from               | generator  | model                |     |
|                         | gen_noise,        |                  | gen_label        | =                 | g_model.input |                    |            |                      |     |
|                         | # get             | image            | output           | from              | the generator |                    | model      |                      |     |
|                         | gen_output        |                  | = g_model.output |                   |               |                    |            |                      |     |
# connect image output and label input from generator as inputs to discriminator
|     | gan_output |     | = d_model([gen_output, |     |     |     | gen_label]) |     |     |
| --- | ---------- | --- | ---------------------- | --- | --- | --- | ----------- | --- | --- |
# define gan model as taking noise and label and outputting a classification
|     | model     | = Model([gen_noise, |     |             | gen_label], |     | gan_output) |     |     |
| --- | --------- | ------------------- | --- | ----------- | ----------- | --- | ----------- | --- | --- |
|     | # compile | model               |     |             |             |     |             |     |     |
|     | opt =     | Adam(lr=0.0002,     |     | beta_1=0.5) |             |     |             |     |     |
model.compile(loss='binary_crossentropy',
optimizer=opt)
|     | return | model |     |     |     |     |     |     |     |
| --- | ------ | ----- | --- | --- | --- | --- | --- | --- | --- |
def load_real_samples():
|     | # load                  | dataset  |          |        |               |     |     |     |     |
| --- | ----------------------- | -------- | -------- | ------ | ------------- | --- | --- | --- | --- |
|     | (trainX,                | trainy), |          | (_, _) | = load_data() |     |     |     |     |
|     | # expand                | to       | 3d, e.g. | add    | channels      |     |     |     |     |
|     | X = expand_dims(trainX, |          |          |        | axis=-1)      |     |     |     |     |
|     | # convert               | from     | ints     | to     | floats        |     |     |     |     |
X = X.astype('float32')
|     | # scale | from | [0,255] | to  | [-1,1] |     |     |     |     |
| --- | ------- | ---- | ------- | --- | ------ | --- | --- | --- | --- |

| 22.3                               | Code                 |            |               |                  |            |             |            |     |     | 297 |
| ---------------------------------- | -------------------- | ---------- | ------------- | ---------------- | ---------- | ----------- | ---------- | --- | --- | --- |
|                                    | X = (X               | - 127.5)   |               | / 127.5          |            |             |            |     |     |     |
|                                    | return               | [X,        | trainy]       |                  |            |             |            |     |     |     |
| def generate_real_samples(dataset, |                      |            |               |                  |            | n_samples): |            |     |     |     |
|                                    | # split              | into       | images        |                  | and labels |             |            |     |     |     |
|                                    | images,              | labels     |               | = dataset        |            |             |            |     |     |     |
|                                    | # choose             | random     |               | instances        |            |             |            |     |     |     |
|                                    | ix =                 | randint(0, |               | images.shape[0], |            |             | n_samples) |     |     |     |
|                                    | # select             | images     |               | and              | labels     |             |            |     |     |     |
|                                    | X, labels            |            | = images[ix], |                  | labels[ix] |             |            |     |     |     |
|                                    | # generate           |            | class         | labels           |            |             |            |     |     |     |
|                                    | y = ones((n_samples, |            |               |                  | 1))        |             |            |     |     |     |
|                                    | return               | [X,        | labels],      |                  | y          |             |            |     |     |     |
def generate_latent_points(latent_dim, n_samples, n_classes=10):
|                                      | # generate |              | points                     | in      | the latent | space        |             |             |     |     |
| ------------------------------------ | ---------- | ------------ | -------------------------- | ------- | ---------- | ------------ | ----------- | ----------- | --- | --- |
|                                      | x_input    | =            | randn(latent_dim           |         |            | * n_samples) |             |             |     |     |
|                                      | # reshape  |              | into                       | a batch | of         | inputs       | for the     | network     |     |     |
|                                      | z_input    | =            | x_input.reshape(n_samples, |         |            |              | latent_dim) |             |     |     |
|                                      | # generate |              | labels                     |         |            |              |             |             |     |     |
|                                      | labels     | = randint(0, |                            |         | n_classes, | n_samples)   |             |             |     |     |
|                                      | return     | [z_input,    |                            | labels] |            |              |             |             |     |     |
| def generate_fake_samples(generator, |            |              |                            |         |            | latent_dim,  |             | n_samples): |     |     |
|                                      | # generate |              | points                     | in      | latent     | space        |             |             |     |     |
z_input, labels_input = generate_latent_points(latent_dim, n_samples)
|     | # predict             |                               | outputs |                |     |     |                |     |     |     |
| --- | --------------------- | ----------------------------- | ------- | -------------- | --- | --- | -------------- | --- | --- | --- |
|     | images                | = generator.predict([z_input, |         |                |     |     | labels_input]) |     |     |     |
|     | # create              | class                         |         | labels         |     |     |                |     |     |     |
|     | y = zeros((n_samples, |                               |         |                | 1)) |     |                |     |     |     |
|     | return                | [images,                      |         | labels_input], |     | y   |                |     |     |     |
def train(g_model, d_model, gan_model, dataset, latent_dim, n_epochs=100, n_batch=128):
|     | bat_per_epo |                     | = int(dataset[0].shape[0] |                     |          |          |              | / n_batch) |         |     |
| --- | ----------- | ------------------- | ------------------------- | ------------------- | -------- | -------- | ------------ | ---------- | ------- | --- |
|     | half_batch  |                     | = int(n_batch             |                     | /        | 2)       |              |            |         |     |
|     | # manually  |                     | enumerate                 |                     | epochs   |          |              |            |         |     |
|     | for i       | in range(n_epochs): |                           |                     |          |          |              |            |         |     |
|     |             | #                   | enumerate                 |                     | batches  | over     | the training |            | set     |     |
|     |             | for                 | j in                      | range(bat_per_epo): |          |          |              |            |         |     |
|     |             |                     |                           | # get               | randomly | selected |              | 'real'     | samples |     |
[X_real, labels_real], y_real = generate_real_samples(dataset, half_batch)
|     |     |     |     | # update | discriminator |     |     | model | weights |     |
| --- | --- | --- | --- | -------- | ------------- | --- | --- | ----- | ------- | --- |
d_loss1, _ = d_model.train_on_batch([X_real, labels_real], y_real)
|     |     |     |     | # generate |     | 'fake' | examples |     |     |     |
| --- | --- | --- | --- | ---------- | --- | ------ | -------- | --- | --- | --- |
[X_fake, labels], y_fake = generate_fake_samples(g_model, latent_dim, half_batch)
|     |     |     |     | # update | discriminator |     |     | model | weights |     |
| --- | --- | --- | --- | -------- | ------------- | --- | --- | ----- | ------- | --- |
d_loss2, _ = d_model.train_on_batch([X_fake, labels], y_fake)
|     |     |     |     | # prepare |     | points | in latent |     | space as input | for the generator |
| --- | --- | --- | --- | --------- | --- | ------ | --------- | --- | -------------- | ----------------- |
[z_input, labels_input] = generate_latent_points(latent_dim, n_batch)

| 298 |     |     |       |        |                | Chương    |        | 22. Conditional |                 | GAN     | (cGAN) |       |
| --- | --- | --- | ----- | ------ | -------------- | --------- | ------ | --------------- | --------------- | ------- | ------ | ----- |
|     |     |     | #     | create | inverted       |           | labels | for             | the fake        | samples |        |       |
|     |     |     | y_gan | =      | ones((n_batch, |           |        | 1))             |                 |         |        |       |
|     |     |     | #     | update | the            | generator |        | via the         | discriminator's |         |        | error |
g_loss = gan_model.train_on_batch([z_input, labels_input], y_gan)
|     |        |     | #           | summarize | loss   |      | on this      | batch   |          |         |          |          |
| --- | ------ | --- | ----------- | --------- | ------ | ---- | ------------ | ------- | -------- | ------- | -------- | -------- |
|     |        |     | print('>%d, |           | %d/%d, |      | d1=%.3f,     | d2=%.3f |          | g=%.3f' | %        |          |
|     |        |     |             |           | (i+1,  | j+1, | bat_per_epo, |         | d_loss1, |         | d_loss2, | g_loss)) |
|     | # save | the | generator   | model     |        |      |              |         |          |         |          |          |
g_model.save('cgan_generator.h5')
| # size         | of the                         | latent              | space      |     |          |     |             |     |     |     |     |     |
| -------------- | ------------------------------ | ------------------- | ---------- | --- | -------- | --- | ----------- | --- | --- | --- | --- | --- |
| latent_dim     | =                              | 100                 |            |     |          |     |             |     |     |     |     |     |
| # create       | the                            | discriminator       |            |     |          |     |             |     |     |     |     |     |
| d_model        | = define_discriminator()       |                     |            |     |          |     |             |     |     |     |     |     |
| # create       | the                            | generator           |            |     |          |     |             |     |     |     |     |     |
| g_model        | = define_generator(latent_dim) |                     |            |     |          |     |             |     |     |     |     |     |
| # create       | the                            | gan                 |            |     |          |     |             |     |     |     |     |     |
| gan_model      | =                              | define_gan(g_model, |            |     | d_model) |     |             |     |     |     |     |     |
| # load         | image                          | data                |            |     |          |     |             |     |     |     |     |     |
| dataset        | = load_real_samples()          |                     |            |     |          |     |             |     |     |     |     |     |
| # train        | model                          |                     |            |     |          |     |             |     |     |     |     |     |
| train(g_model, |                                | d_model,            | gan_model, |     | dataset, |     | latent_dim) |     |     |     |     |     |
22.4 Bài tập
1. Sinhradữliệuởtừnglớptrongbộcifar-10.

Bibliography
Articles
[7] Ross Girshick. “Fast r-cnn”. In: (Apr. 2015). DOI: 10.1109/ICCV.2015.169 (cited on
page196).
[8] RossGirshicketal.“RichFeatureHierarchiesforAccurateObjectDetectionandSemantic
Segmentation”. In: Proceedings of the IEEE Computer Society Conference on Computer
Vision and Pattern Recognition (Nov. 2013). DOI: 10.1109/CVPR.2014.81 (cited on
page195).
[15] Alireza Norouzi et al. “Medical Image Segmentation Methods, Algorithms, and Appli-
cations”. In: IETE Technical Review 31 (June 2014), pages 199–213. DOI: 10.1080/
02564602.2014.906861(citedonpage218).
[16] Alexey Novikov et al. “Fully Convolutional Architectures for Multi-Class Segmentation
inChestRadiographs”.In:IEEETransactionsonMedicalImaging37(Mar.2018). DOI:
10.1109/TMI.2018.2806086(citedonpage219).
[18] Shaoqing Ren et al. “Faster R-CNN: Towards Real-Time Object Detection with Region
ProposalNetworks”.In:IEEETransactionsonPatternAnalysisandMachineIntelligence39
(June2015).DOI:10.1109/TPAMI.2016.2577031(citedonpage199).
[26] NitishSrivastavaetal.“Dropout:ASimpleWaytoPreventNeuralNetworksfromOverfit-
ting”.In:JournalofMachineLearningResearch15(June2014),pages1929–1958(citedon
page183).
Websites
[1] Abriefsurveyoftensors. URL:https://www.slideshare.net/BertonEarnshaw/a-
brief-survey-of-tensors(citedonpage113).
[2] AGentleIntroductiontoTransferLearningforDeepLearning.URL:https://machinelearningmastery.
com/transfer-learning-for-deep-learning/(citedonpage162).

300 Chương 22. Conditional GAN (cGAN)
[3] Convolutional Neural Networks (CNNs / ConvNets). URL: https://www.qubole.com/
blog/deep-learning-the-latest-trend-in-ai-and-ml(citedonpage3).
[4] ConvolutionalNeuralNetworks(CNNs/ConvNets). URL:http://cs231n.github.io/
convolutional-networks/(citedonpages130,217).
[5] DeepLearningFrameworkPowerScores2018. URL:https://towardsdatascience.
com/deep-learning-framework-power-scores-2018-23607ddf297a (cited on
page140).
[6] End to End Learning for Self-Driving Cars. URL: https://images.nvidia.com/
content/tegra/automotive/images/2016/solutions/pdf/end-to-end-dl-
using-px.pdf(citedonpage154).
[9] HowLSTMnetworkssolvetheproblemofvanishinggradients. URL:https://medium.
com/datadriveninvestor/how-do-lstm-networks-solve-the-problem-of-
vanishing-gradients-a6784971a577(citedonpage235).
[10] ImageCaptioninginDeepLearning.URL:https://towardsdatascience.com/image-
captioning-in-deep-learning-9cd23fb4d8d2(citedonpages228,237).
[11] IntersectionoverUnion(IoU)forobjectdetection.URL:https://www.pyimagesearch.
com/2016/11/07/intersection-over-union-iou-for-object-detection/(cited
onpages201,202).
[12] Kernel(imageprocessing).URL:https://en.wikipedia.org/wiki/Kernel_(image_
processing)(citedonpage120).
[13] Machine Learning. URL: https://www.coursera.org/learn/machine-learning
(citedonpages54,164,179,180).
[14] NeuronsandNerves. URL:https://askabiologist.asu.edu/neuron-anatomy(cited
onpage84).
[17] R-CNN,FastR-CNN,FasterR-CNN,YOLO—ObjectDetectionAlgorithms. URL:https:
//towardsdatascience.com/r-cnn-fast-r-cnn-faster-r-cnn-yolo-object-
detection-algorithms-36d53571365e(citedonpage198).
[19] RGBcolormodel. URL:https://en.wikipedia.org/wiki/RGB_color_model(cited
onpage109).
[22] RUN FASTER RCNN USING TENSORFLOW DETECTION API. URL: https://data-
sci.info/2017/06/27/run-faster-rcnn-tensorflow-detection-api/(citedon
page194).
[23] SelectiveSearchforObjectDetection(C++/Python).URL:https://www.learnopencv.
com/selective-search-for-object-detection-cpp-python/(citedonpage195).
[24] Semi-supervisedlearningwithGenerativeAdversarialNetworks(GANs).URL:https://
towardsdatascience.com/semi-supervised-learning-with-gans-9f3cb128c5e
(citedonpage173).
[25] SimpleRNNvsGRUvsLSTM:-DifferenceliesinMoreFlexiblecontrol. URL:https://
medium.com/@saurabh.rathor092/simple-rnn-vs-gru-vs-lstm-difference-
lies-in-more-flexible-control-5f33e07b1e57(citedonpage234).
[27] UnderstandingSemanticSegmentationwithUNET.URL:https://towardsdatascience.
com/understanding-semantic-segmentation-with-unet-6be4f42d4b47 (cited
onpage218).
[28] Xácsuất. URL:https://en.wikipedia.org/wiki/Probability(citedonpage66).

22.4 Bài tập 301
Books
[21] AdrianRosebrock.DeepLearningforComputerVision(citedonpages163,166,167,175,
200).