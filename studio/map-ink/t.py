exec(open('kit_n.py').read())
MK.clear(); MK.update(rd=lambda:(lambda o:day(glass(o,base('road',0.,skyl('day',.60,9))),o,(1.03,1.02,.98),(1500,-200,1000),(1.,.95,.8),.22))(lay('road')),
 rn=lambda:(lambda o:ambient(base('road',0.),o,base('road',0.),amb=(.50,.44,.80),sky=(.80,.46,.74)))(lay('road')), jn=lambda:(lambda o:ambient(base('roadj',0.),o,base('roadj',0.),amb=(.50,.44,.80),sky=(.80,.46,.74)))(lay('roadj')))
cv2.imwrite('chk/pl.jpg',np.vstack([cv2.resize(PLT(n),(1056,594),interpolation=cv2.INTER_AREA)[...,::-1] for n in MK]))
