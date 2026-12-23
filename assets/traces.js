// Circuit lines, on every page: a glowing pulse runs along each trace into its end dot.
// Every other trace runs in reverse so pulses move left-to-right and right-to-left.
document.querySelectorAll('.traces path').forEach((p,i)=>{
  const L=p.getTotalLength(), seg=110, rev=i%2===1;
  const spark=p.cloneNode(); spark.setAttribute('class','spark');
  spark.style.strokeDasharray=seg+' '+(L+seg*2);
  spark.style.setProperty('--start',(rev?-(L+seg):seg)+'px');
  spark.style.setProperty('--end',(rev?seg:-(L+seg))+'px');
  spark.style.setProperty('--delay',(i*0.7)+'s');
  p.after(spark);
  const dot=spark.nextElementSibling;
  if(dot&&dot.tagName==='circle'){ dot.classList.add('lit'); dot.style.setProperty('--delay',(i*0.7 + (rev?-2.2:0))+'s'); }
});
