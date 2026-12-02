"""Apply fixed orthogonal routes after D2 renders the aligned overview grid."""
from pathlib import Path
import re
p=Path(__file__).with_name('detection-overview.svg')
s=p.read_text()
routes=[(426,125,788,180,710),(426,185,788,410,740),(426,360,788,470,710),(426,564,788,530,680),(1234,210,1596,320,1500),(1234,500,1596,380,1480)]
i=iter(routes)
def route(m):
 x,y,ex,ey,b=next(i)
 return re.sub(r' mask="[^\"]+"', "", m[0].replace(m[1],f'M {x} {y} H {b} V {ey} H {ex}'))
s=re.sub(r'<path d="([^"]+)"[^>]*class="connection"[^>]*/?>',route,s)
labels=['RTSP · pulled on demand','MQTT · detections + status','Kismet remote capture','MQTT · sensor + panel state','RTSP / WebRTC','REST API · events + health']
for label,(_,y,_,_,_) in zip(labels,routes):
 pattern=r'<text\b[^>]*>'+re.escape(label)+r'</text>'
 def move(m):
  t=re.sub(r'y="[^"]+"',f'y="{y-12}"',m[0],count=1)
  return t.replace('#676C7E','#555555')
 s=re.sub(pattern,move,s)
p.write_text(s)
