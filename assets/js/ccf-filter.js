(function(){
  try {
    function applyFilter(ccf, year){
      var items = document.querySelectorAll('[data-ccf], [data-year]');
      items.forEach(function(it){
        var show = true;
        var itemCcf = (it.getAttribute('data-ccf') || '').toString();
        var itemYear = (it.getAttribute('data-year') || '').toString();
        if(ccf){
          var cls = 'ccf-' + ccf.toLowerCase();
          if(!(it.classList && it.classList.contains(cls)) && itemCcf.toLowerCase() !== ccf.toLowerCase()) show = false;
        }
        if(year){
          if(itemYear !== year) show = false;
        }
        it.style.display = show ? '' : 'none';
      });
    }

    function attachOnce(){
      var ccfSel = document.getElementById('ccf-filter-select');
      var yearSel = document.getElementById('year-filter-select');
      if(!ccfSel && !yearSel) return false;
      if(window.__ccfFilterAttached__) return true;
      window.__ccfFilterAttached__ = true;

      window.__ccfChangeHandler__ = function(){
        try{
          var c = ccfSel ? ccfSel.value : '';
          var y = yearSel ? yearSel.value : '';
          console.log('[ccf-filter] change ->', {ccf:c, year:y});
          // update the URL without reloading and apply the filter
          var parts = [];
          if(c) parts.push('ccf=' + encodeURIComponent(c));
          if(y) parts.push('year=' + encodeURIComponent(y));
          var url = window.location.pathname + (parts.length ? ('?' + parts.join('&')) : '');
          try{ history.replaceState(null, '', url); }catch(e){}
          applyFilter(c, y);
        }catch(e){ console.error('[ccf-filter] change handler error', e); }
      };

      if(ccfSel) ccfSel.addEventListener('change', window.__ccfChangeHandler__);
      if(yearSel) yearSel.addEventListener('change', window.__ccfChangeHandler__);

      // init from query
      var params = new URLSearchParams(window.location.search);
      var initCcf = params.get('ccf') || '';
      var initYear = params.get('year') || '';

      var items = document.querySelectorAll('[data-ccf][data-year]');
      console.log('[ccf-filter] items found', items.length);
      for(var i=0;i<Math.min(items.length,10);i++){
        console.log('[ccf-filter] item', i, items[i].getAttribute('data-ccf'), items[i].getAttribute('data-year'), 'class="'+items[i].className+'"');
      }

      if(initCcf) {
        console.log('[ccf-filter] init ccf ->', initCcf);
        if(ccfSel) ccfSel.value = initCcf;
      }
      if(initYear) {
        console.log('[ccf-filter] init year ->', initYear);
        if(yearSel) yearSel.value = initYear;
      }

      if(initCcf || initYear){
        applyFilter(initCcf, initYear);
      } else {
        console.log('[ccf-filter] init -> (none)');
      }
      return true;
    }

    if(!attachOnce()){
      window.addEventListener('load', function(){ attachOnce(); });
      document.addEventListener('DOMContentLoaded', function(){ attachOnce(); });
      var tries = 0; var t = setInterval(function(){ if(attachOnce()||++tries>50) clearInterval(t); }, 200);
    }
  } catch(err) { console.error('[ccf-filter] startup error', err); }
})();
