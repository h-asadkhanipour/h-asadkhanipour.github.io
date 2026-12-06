(function () {
  var box = document.getElementById('repos');
  if (!box) return;
  var fa = document.documentElement.lang === 'fa';
  var text = fa
    ? { empty: 'هنوز مخزن عمومی‌ای وجود ندارد.', error: 'بارگذاری مخازن ممکن نشد.', updated: 'آخرین به‌روزرسانی: ' }
    : { empty: 'No public repositories yet.', error: 'Could not load repositories.', updated: 'Updated ' };
  var locale = fa ? 'fa-IR' : 'en-US';

  fetch('/repos.json')
    .then(function (r) {
      if (!r.ok) throw new Error(r.status);
      return r.json();
    })
    .then(function (repos) {
      if (!repos.length) {
        box.textContent = text.empty;
        return;
      }
      var ul = document.createElement('ul');
      repos.forEach(function (repo) {
        var li = document.createElement('li');
        var a = document.createElement('a');
        a.href = repo.url;
        a.textContent = repo.name;
        li.appendChild(a);
        if (repo.description) {
          var p = document.createElement('p');
          p.textContent = repo.description;
          li.appendChild(p);
        }
        var meta = document.createElement('small');
        var parts = [];
        if (repo.primaryLanguage && repo.primaryLanguage.name) parts.push(repo.primaryLanguage.name);
        parts.push(text.updated + new Date(repo.pushedAt).toLocaleDateString(locale));
        meta.textContent = parts.join(' · ');
        li.appendChild(meta);
        ul.appendChild(li);
      });
      box.appendChild(ul);
    })
    .catch(function () {
      box.textContent = text.error;
    });
})();
