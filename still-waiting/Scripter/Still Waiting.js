// Still Waiting | Cartyx
// Logic Pro > Software Instrument > MIDI FX > Scripter > Open Script Editor.
// Paste this entire file, Run Script, then press Play. No source region needed.
// Select one voice per instrument, or use Full score with a multitimbral GM synth.
// 3/4, D minor. Grid selects either 34 bars at 60 BPM or 68 bars at 120 BPM.
// Notes are [start, end, pitch, velocity]. C4 = MIDI 60. Times use a 60 BPM grid.
var NeedsTimingInfo = true;
var PluginParameters = [
    {name:"Part", type:"menu", valueStrings:["Full score (GM channels 1-7)",
        "Low Cello","Concert Harp","Solo Cello","English Horn",
        "Muted Strings","Violins","French Horns"], defaultValue:1},
    {name:"Grid", type:"menu", valueStrings:["60 BPM / 34 bars","120 BPM / 68 bars"], defaultValue:0},
    {name:"Low cello level", type:"lin", minValue:0, maxValue:127,
        numberOfSteps:127, defaultValue:100, unit:"%"},
    {name:"Repeat", type:"checkbox", defaultValue:1}
];
var lengthBeats = 102;
var parts = [
    { name: "Low Cello", program: 42, volume: 100, pan: 68, room: 42,
      notes: [
        [0,6.12,"D2",63],[6.12,10.08,"D2",48],[10.08,12.04,"A2",40],[12.04,16.05,"D2",55],
        [16.05,18.04,"F2",45],[18.04,22.12,"D2",55],[22.12,24.08,"Bb2",44],[24.08,28.12,"D2",56],
        [28.12,30.02,"A2",48],[30.02,34.13,"D2",54],[34.13,36.12,"G2",49],[36.12,38.02,"A2",45],
        [38.02,40.49,"D2",52],[40.49,42.06,"Bb2",47],[42.06,45.03,"D2",55],[45.03,48,"A2",46],
        [48,52.16,"D2",59],[52.16,54.15,"Bb2",57],[54.15,58.16,"F2",60],[58.16,60.2,"Bb2",57],
        [60.2,62.23,"F2",55],[62.23,64.14,"C2",42],[64.14,66.13,"G2",59],[66.13,68.17,"F2",62],
        [68.17,69.53,"E2",56],[69.53,72.22,"D2",66],[72.22,75.13,"A2",59],[75.13,78.04,"A2",41],
        [78.04,82.2,"D2",55],[82.2,84.1,"F2",43],[84.1,87.82,"D2",50],[87.82,91.08,"G2",52],
        [91.08,93.63,"D2",51],[93.63,96.13,"Bb2",46],[96.13,99,"A2",44],[99,102,"D2",48]
      ],
      expression: [
        [0,51],[0.6,73],[3.4,102],[4.8,88],[6,65],[9.5,72],[11.9,55],
        [14.2,76],[17.8,59],[20,71],[22.45,60],[25,77],[28.9,60],[32,72],
        [35,61],[39,73],[42.9,68],[46,59],[48,65],[52.1,87],[55.2,94],
        [59,82],[61.45,84],[63.65,40],[65.5,81],[67.75,97],[69.2,88],[71.4,103],
        [74,80],[76.5,49],[78,53],[81,78],[84,65],[87.3,62],[89.5,74],
        [92.7,61],[95.4,78],[98,56],[100.5,62],[102,50]
      ],
      bends: [

      ]
    },
    { name: "Concert Harp", program: 46, volume: 102, pan: 48, room: 58,
      notes: [
        [0.12,2.39,"E4",69],[1.14,3.6,"A3",73],[4.13,5.98,"D3",60],[12.12,14.39,"E4",66],
        [13.14,15.6,"A3",70],[16.13,17.98,"D3",57],[18.12,20.39,"E4",62],[19.14,21.6,"A3",66],
        [22.13,23.98,"D3",53],[25.14,27.6,"A3",61],[28.13,29.98,"D3",48],[30.12,32.39,"E4",64],
        [31.14,33.6,"A3",68],[34.13,35.98,"D3",55],[36.12,38.39,"E4",60],[37.14,39.6,"A3",64],
        [40.13,41.98,"D3",51],[42.12,44.39,"E4",55],[43.14,45.6,"A3",59],[46.13,47.98,"D3",46],
        [48.12,50.39,"E4",61],[49.14,51.6,"A3",65],[52.13,53.98,"D3",52],[55.14,57.6,"A3",51],
        [61.14,63.6,"A3",55],[67.14,69.6,"A3",49],[73.14,75.6,"A3",58],[78.12,80.39,"D4",45],
        [79.14,81.6,"A3",49],[82.13,83.98,"D3",36],[84.12,86.39,"D4",43],[85.14,87.6,"A3",47],
        [88.13,89.98,"D3",34],[90.12,92.39,"D4",43],[91.14,93.6,"A3",47],[96.12,98.39,"D4",42],
        [97.14,99.6,"A3",46],[10.115,11.96,"D3",57],[54.08,56.67,"C4",43],[60.09,62.86,"C4",48],
        [64.16,66.22,"G3",39],[66.18,68.2,"C4",44],[70.14,72.15,"D4",46],[72.24,74.35,"E4",40]
      ],
      expression: [
        [0,110]
      ],
      bends: [

      ]
    },
    { name: "Solo Cello", program: 42, volume: 107, pan: 60, room: 55,
      notes: [
        [5.22,5.83,"A3",65],[5.8,6.13,"Bb3",71],[6.11,6.66,"A3",62],[6.64,7.31,"F3",69],
        [7.28,9.52,"G3",78],[26.91,27.9,"G3",36],[28.48,29.51,"F3",54],[29.55,30.09,"F3",55],
        [31.2,32.02,"D3",39],[32.03,32.86,"F3",51],[32.83,33.39,"G3",54],[33.34,34.57,"A3",53],
        [34.56,34.97,"Bb3",59],[34.94,35.75,"C4",61],[35.71,36.18,"Bb3",50],[36.16,37.27,"A3",50],
        [37.8,39.22,"D4",46],[39.2,40.6,"E4",54],[40.57,41.15,"F4",59],[41.12,42.12,"G4",63],
        [42.12,43.94,"D4",58],[44.27,44.96,"F4",42],[44.96,46.11,"D4",45],[79.13,79.91,"D3",56],
        [79.88,80.25,"E3",64],[80.21,80.49,"F3",69],[80.46,81.23,"E3",62],[81.2,83.36,"F3",63],
        [87.6,87.99,"G3",53],[87.95,88.53,"A3",57],[88.49,89.88,"Bb3",66],[89.85,90.48,"A3",59],
        [90.46,92.24,"G3",62],[93.67,94.28,"F3",55],[94.24,95.72,"G3",66],[95.69,96.1,"F3",59],
        [96.08,98.96,"A3",62]
      ],
      expression: [
        [0,48],[5.16,65],[5.64,113],[6.2,93],[6.83,110],[7.39,121],[8.33,94],
        [9.6,31],[26.8,38],[28.89,88],[30.1,47],[32,57],[33.81,78],[35.41,95],
        [37.31,57],[39.72,78],[41.58,99],[43.83,52],[45.05,76],[46.22,36],[79,47],
        [79.83,82],[80.21,117],[81,95],[81.8,89],[83.45,24],[87.58,52],[88.42,90],
        [89.46,107],[90.71,87],[92.3,32],[93.62,46],[94.32,98],[95.8,105],[96.81,80],
        [97.5,74],[99.2,21],[102,23]
      ],
      bends: [
        [[5.2,-530],[5.45,0],[5.7,220],[5.8,0],[6.2,80],[6.5,0]],
        [[7.3,-380],[7.55,20],[9.6,0]],
        [[79.84,0],[80.15,500],[80.22,-160],[80.4,0],[81.18,180],[81.26,0]],
        [[87.65,-470],[87.93,0],[88.38,375],[88.52,0],[89.85,-140],[90.1,0]],
        [[95.95,0],[96.1,-550],[96.33,0],[99,0]]
      ]
    },
    { name: "English Horn", program: 69, volume: 97, pan: 74, room: 54,
      notes: [
        [19.12,20.57,"A4",63],[20.55,21.17,"Bb4",68],[21.15,21.72,"A4",61],[21.67,22.27,"G4",65],
        [22.24,22.76,"F4",58],[22.73,23.19,"E4",45],[23.17,23.8,"F4",65],[23.78,24.22,"E4",51],
        [24.18,26.98,"D4",61],[31.1,32.07,"A4",65],[32.05,32.62,"Bb4",69],[32.59,33.16,"C5",63],
        [33.14,34.2,"A4",58],[34.17,35.29,"G4",67],[35.25,36.13,"C5",49],[36.12,37.3,"E4",42],
        [38.18,39.2,"D4",55],[39.18,40.7,"E4",56],[40.66,41.23,"F4",62],[41.21,42.03,"G4",66],
        [42,43.93,"D4",61],[43.89,44.38,"E4",55],[44.37,45.41,"F4",49]
      ],
      expression: [
        [0,48],[19.09,52],[19.55,89],[20.84,108],[21.53,94],[22.36,108],[22.97,68],
        [23.38,107],[24.21,72],[25.59,94],[27.04,28],[31,62],[31.65,108],[32.8,96],
        [33.74,78],[34.79,98],[35.58,73],[37.5,35],[38.11,61],[38.71,86],[39.46,83],
        [40.96,103],[41.55,110],[42.29,80],[43.9,90],[45.52,29],[102,30]
      ],
      bends: [

      ]
    },
    { name: "Muted Strings", program: 48, volume: 81, pan: 70, room: 59,
      notes: [
        [0,5.98,"D3",35],[0.18,5.28,"A3",30],[4.14,9.02,"D4",34],[6.19,6.7,"E4",52],
        [6.69,8.42,"F4",54],[7.33,9.52,"A3",43],[9.23,13.82,"D3",31],[10.06,13.16,"D4",29],
        [12.1,17.94,"A3",32],[15.93,20.55,"D3",34],[18.3,21.85,"D4",34],[19.2,23.7,"A3",38],
        [22.25,26.7,"D3",35],[24.17,28.28,"D4",44],[25.02,27.08,"A3",32],[28.1,32.9,"D3",36],
        [30.19,33.7,"A3",37],[34.04,38.1,"D3",38],[36,39.85,"A3",36],[38.12,42.03,"D3",33],
        [40.55,42.29,"Bb3",38],[42.14,46.39,"D4",41],[43.3,46.02,"A3",37],[46.11,52.19,"D3",47],
        [48.07,52.22,"A3",51],[52.18,54.15,"Bb3",52],[54.12,58.13,"C4",55],[54.15,57.9,"A3",51],
        [58.12,60.17,"D4",57],[58.14,60.14,"Bb3",50],[60.15,62.92,"C4",53],[60.38,63.1,"A3",50],
        [64.12,66.24,"Bb3",55],[64.19,66.3,"G3",47],[66.17,68.23,"C4",62],[66.25,68.1,"A3",50],
        [68.21,69.53,"G3",51],[69.5,72.21,"D4",58],[69.55,72.18,"A3",56],[72.22,75.26,"C#4",57],
        [72.22,78.1,"A3",47],[78,82.16,"D4",34],[79.18,85.07,"A3",34],[82.23,88.13,"D3",34],
        [84.11,87.26,"D4",32],[85.23,90.1,"A3",32],[88.17,94.16,"D3",33],[90.15,94.24,"D4",31],
        [94.24,96.06,"G3",32],[96.09,102,"D3",35],[97.19,102,"A3",27]
      ],
      expression: [
        [0,49],[4.5,72],[5.65,56],[7,93],[9.5,39],[13,56],[16.68,48],
        [19.55,68],[22,47],[25,66],[28,41],[31,62],[36.34,55],[40.77,68],
        [43.26,75],[46,40],[48.02,50],[50.5,84],[53.06,95],[55.61,79],[57.21,89],
        [59.19,101],[61.69,83],[63.44,22],[64.12,42],[65.14,92],[67.18,100],[69.23,89],
        [71.32,107],[72.15,74],[73.9,63],[76.68,27],[78.12,39],[80.7,59],[84.22,41],
        [88.22,56],[92.25,48],[96,50],[100.44,39],[102,45]
      ],
      bends: [

      ]
    },
    { name: "Violins", program: 48, volume: 85, pan: 46, room: 53,
      notes: [
        [48.11,51.78,"A4",45],[49.2,54.12,"F4",60],[51.72,53.19,"Bb4",57],[53.17,54.22,"A4",52],
        [54.12,58.21,"F4",58],[54.23,57.54,"A4",52],[57.52,58.22,"C5",45],[58.19,59.38,"Bb4",60],
        [58.22,63.01,"F4",60],[59.34,60.18,"D5",47],[60.16,62.87,"A4",55],[64.12,65.21,"F4",50],
        [64.17,65.95,"G4",54],[65.18,66.28,"E4",60],[65.26,66.19,"Bb4",58],[66.16,68.23,"A4",55],
        [66.25,68.2,"F4",60],[68.18,69.55,"G4",55],[68.19,69.59,"E4",62],[69.51,72.24,"F4",68],
        [69.61,70.35,"A4",53],[70.32,71.04,"Bb4",52],[71.01,72.2,"A4",58],[72.21,75.02,"E4",52]
      ],
      expression: [
        [0,35],[48.1,39],[49.54,69],[52.42,94],[54.11,71],[55.94,83],[58.23,82],
        [59.44,98],[61.68,88],[63.15,30],[64.06,44],[65.24,88],[66.57,103],[68.86,86],
        [70.93,111],[71.91,100],[72.5,69],[75,29],[102,29]
      ],
      bends: [

      ]
    },
    { name: "French Horns", program: 60, volume: 82, pan: 80, room: 61,
      notes: [
        [48.06,49.33,"E4",39],[49.26,52.14,"D4",51],[52.12,54.13,"F4",46],[54.11,58.18,"C4",46],
        [58.17,60.1,"D4",51],[60.14,62.89,"C4",46],[64.15,66.17,"D4",51],[66.15,68.19,"F4",54],
        [68.16,69.58,"E4",48],[69.55,72.16,"D4",61],[72.15,75.31,"C#4",58],[72.18,75.28,"E4",43]
      ],
      expression: [
        [0,37],[48,39],[50.42,75],[52.54,83],[54.42,66],[57,79],[59.71,84],
        [61.63,68],[63.05,18],[64.13,39],[65.78,84],[67.22,90],[68.47,79],[70.94,98],
        [72.74,86],[75.5,18],[102,18]
      ],
      bends: [

      ]
    }
];

function pitchOf(name) {
    var step = {C:0, "C#":1, D:2, E:4, F:5, G:7, A:9, Bb:10, B:11};
    return step[name.slice(0,-1)] + 12 * (1 + Number(name.slice(-1)));
}

// Prepare the timeline once. Release a repeated pitch before bowing it again.
var score = [], held = {}, cursor = 0, expected = null, phase = null;
var lastPart = -1, lastGrid = -1, lastLevel = -1, eps = 0.0000001;
function add(at, part, kind, value, velocity) {
    score.push({at:at, part:part, kind:kind, value:value, velocity:velocity});
}
function curve(index, kind, points, resolution) {
    var previous;
    for (var j=0; j<points.length; j++) {
        var a=points[j], b=points[j+1] || a;
        var steps=Math.max(1, Math.ceil((b[0]-a[0])*resolution));
        for (var k=0; k<steps; k++) {
            var f=k/steps, val=Math.round(a[1]+(b[1]-a[1])*f);
            if (val !== previous) add(a[0]+(b[0]-a[0])*f,index,kind,val);
            previous=val;
        }
    }
}
parts.forEach(function(p,i) {
    p.notes.forEach(function(n) {
        var pitch=pitchOf(n[2]);
        add(n[0],i,3,pitch,n[3]);
        add(n[1],i,0,pitch);
    });
    curve(i,1,p.expression,12);
    p.bends.forEach(function(c) {curve(i,2,c,40);});
});
score.sort(function(a,b) {return a.at-b.at || a.kind-b.kind;});

function send(e,ch,delay) {
    e.channel=ch;
    if (delay > eps) e.sendAfterBeats(delay);
    else e.send();
}
function cc(ch,number,value,delay) {
    var e=new ControlChange();
    e.number=number;
    e.value=Math.min(127,Math.max(0,Math.round(value)));
    send(e,ch,delay);
}
function bend(ch,value,delay) {
    var e=new PitchBend();
    e.value=value;
    send(e,ch,delay);
}
function release(key,delay) {
    var note=held[key];
    if (!note) return;
    var off=new NoteOff(note);
    off.velocity=0;
    send(off,note.channel,delay);
    delete held[key];
}
function silence(delay) {
    Object.keys(held).forEach(function(key) {release(key,delay);});
    if (lastPart===0 || lastPart===3) bend(lastPart===0 ? 3 : 1,0,delay);
}
function Reset() {
    silence(0);
    expected=phase=null;
    lastPart=-1;
    lastLevel=-1;
}
function HandleMIDI(event) {
    // The generator owns its output. Ignore incoming notes to avoid doubling.
}
function applies(i) {return lastPart===0 || lastPart===i+1;}
function channel(i) {return lastPart===0 ? i+1 : 1;}
function fire(e,delay) {
    if (!applies(e.part)) return;
    var ch=channel(e.part), key=ch*128+e.value;
    if (e.kind===0) release(key,delay);
    else if (e.kind===1) cc(ch,11,e.value,delay);
    else if (e.kind===2) bend(ch,e.value,delay);
    else {
        var n=new NoteOn();
        n.pitch=e.value;
        n.velocity=e.velocity;
        send(n,ch,delay);
        held[key]=n;
    }
}
function celloLevel(delay) {
    if (applies(0)) cc(channel(0),7,parts[0].volume*lastLevel/100,delay);
}
function configure(delay) {
    if (lastPart===0) {
        parts.forEach(function(p,i) {
            var pg=new ProgramChange();
            pg.number=p.program;
            send(pg,i+1,delay);
            if (i!==0) cc(i+1,7,p.volume,delay);
            cc(i+1,10,p.pan,delay);
            cc(i+1,91,p.room,delay);
        });
    } else if (lastPart!==1) {
        cc(1,7,100,delay);
    }
    celloLevel(delay);
}
// Restore controllers and held notes when starting in the middle or jumping.
function seek(pos,delay) {
    var live={}, state={};
    cursor=0;
    while (cursor<score.length && score[cursor].at < pos-eps) {
        var e=score[cursor++], key=e.part+":"+e.value;
        if (!applies(e.part)) continue;
        if (e.kind===0) delete live[key];
        else if (e.kind===3) live[key]=e;
        else state[e.part+":"+e.kind]=e;
    }
    Object.keys(state).forEach(function(k){fire(state[k],delay);});
    Object.keys(live).forEach(function(k){fire(live[k],delay);});
}
function span(beat,duration,delay,repeat) {
    var scale=1+lastGrid;
    while (duration>eps) {
        var pos=(beat-1)/scale;
        if (pos < -eps) {
            var skip=Math.min(duration,1-beat);
            beat+=skip; duration-=skip; delay+=skip;
            continue;
        }
        if (!repeat && pos>=lengthBeats-eps) {
            if (phase!==null) silence(delay);
            phase=null;
            return;
        }
        pos=Math.max(0,pos);
        if (repeat) pos-=Math.floor((pos+eps)/lengthBeats)*lengthBeats;
        pos=Math.max(0,pos);
        if (phase===null || Math.abs(phase-pos)>eps) {
            if (phase!==null) silence(delay);
            seek(pos,delay);
        }
        var amount=Math.min(duration,(lengthBeats-pos)*scale);
        phase=pos+amount/scale;
        while (cursor<score.length && score[cursor].at<phase-eps) {
            var e=score[cursor++];
            fire(e,delay+Math.max(0,(e.at-pos)*scale));
        }
        if (phase>=lengthBeats-eps) {
            silence(delay+amount);
            phase=null;
        }
        beat+=amount; duration-=amount; delay+=amount;
    }
}
function ProcessMIDI() {
    var info=GetTimingInfo();
    if (!info.playing) {
        if (expected!==null) Reset();
        return;
    }
    var part=GetParameter(0), grid=GetParameter(1), level=GetParameter(2);
    var beat=info.blockStartBeat, duration=info.blockLength;
    if (expected===null || Math.abs(expected-beat)>0.0001 ||
        part!==lastPart || grid!==lastGrid) {
        silence(0);
        phase=null;
        lastPart=part; lastGrid=grid; lastLevel=level;
        configure(0);
    } else if (level!==lastLevel) {
        lastLevel=level;
        celloLevel(0);
    }
    var repeat=GetParameter(3)>0, delay=0;
    // A Logic process block may straddle the right cycle locator.
    var left=info.leftCycleBeat, right=info.rightCycleBeat;
    if (info.cycling && right>left && beat<right && beat+duration>=right-eps) {
        var before=right-beat;
        span(beat,before,0,repeat);
        delay=before; duration-=before;
        if (phase!==null) silence(delay);
        phase=null;
        beat=left;
    }
    span(beat,duration,delay,repeat);
    expected=beat+duration;
}
