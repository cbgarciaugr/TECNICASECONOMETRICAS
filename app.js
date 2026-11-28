(function(){
  // botones de copiar
  document.querySelectorAll('div.sourceCode, pre.codigo').forEach(function(box){
    var pre = box.tagName==='PRE' ? box : box.querySelector('pre');
    if(!pre) return;
    var b = document.createElement('button'); b.className='copiar'; b.textContent='Copiar'; b.type='button';
    b.addEventListener('click', function(){
      var t = pre.innerText.replace(/\n$/,'');
      var done = function(){ b.textContent='¡Copiado!'; b.classList.add('ok'); setTimeout(function(){b.textContent='Copiar';b.classList.remove('ok');},1500); };
      if(navigator.clipboard && window.isSecureContext){ navigator.clipboard.writeText(t).then(done, fallback); } else fallback();
      function fallback(){ var ta=document.createElement('textarea'); ta.value=t; document.body.appendChild(ta); ta.select();
        try{document.execCommand('copy');done();}catch(e){} document.body.removeChild(ta); }
    });
    box.style.position='relative'; box.appendChild(b);
  });
  // menú móvil
  var nav=document.getElementById('nav'), btn=document.getElementById('menu-btn');
  btn.addEventListener('click', function(){ nav.classList.toggle('show'); });
  nav.addEventListener('click', function(e){ if(e.target.tagName==='A') nav.classList.remove('show'); });
  // scroll-spy
  var docs=[].slice.call(document.querySelectorAll('section.doc[id]'));
  var navDocs={}; document.querySelectorAll('.nav-doc').forEach(function(d){navDocs[d.dataset.doc]=d;});
  var links=[].slice.call(document.querySelectorAll('nav a'));
  function spy(){
    var y=window.scrollY+120, cur=null;
    docs.forEach(function(s){ if(s.offsetTop<=y) cur=s; });
    Object.keys(navDocs).forEach(function(k){ navDocs[k].classList.toggle('open', cur && cur.id===k); });
    var hs=cur?[].slice.call(cur.querySelectorAll('h2[id]')):[], curh=null;
    hs.forEach(function(h){ if(h.getBoundingClientRect().top+window.scrollY<=y) curh=h; });
    links.forEach(function(a){ a.classList.remove('active'); });
    var id = curh ? curh.id : (cur?cur.id:null);
    if(id){ var a=document.querySelector('nav a[href="#'+id+'"]'); if(a) a.classList.add('active'); }
  }
  window.addEventListener('scroll', spy, {passive:true}); spy();
})();
