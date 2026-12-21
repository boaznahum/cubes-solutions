exec(open('pic5.py').read().split("OR,BL,GR=")[0])
OR,BL,GR='#f08236','#2f7fd0','#2fa35f'
st=M.run("y' Rw' Fw' r2 Fw Rw y Dw", S, M.BARS, check=True)
w,h=300,290
f=F.Fig(w,h,"Blue in front, yellow on top, after Dw: the green long tile lies across row 4 of the red face, next to the blue face; the blue long tile lies across row 4 of the blue face, left half. Now R' turns.")
f.text(w/2,24,"After Dw (blue in front)",17,True)
draw(f, st, 'R', w/2, [([(2,-1,2),(2,-1,1)],(1,0,0),GR), ([(-2,-1,2),(-1,-1,2)],(0,0,1),BL)])
f.text(w/2,h-14,"now R' turns",14,cls='muted')
f.save('afterDw.svg')
