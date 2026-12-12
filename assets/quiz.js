/* 课程测验通用处理器：所有 .quiz 共用这一份，页面不再内联。
   标记约定：正确选项 data-ok="1"；每个选项 data-why="一句话解释"。 */
(function () {
  document.addEventListener('click', function (e) {
    var btn = e.target && e.target.closest ? e.target.closest('button.opt') : null;
    if (!btn) return;
    var quiz = btn.closest('.quiz');
    if (!quiz || quiz.dataset.done === '1') return;

    var ok = btn.dataset.ok === '1';
    var right = quiz.querySelector('.opt[data-ok="1"]');

    quiz.querySelectorAll('.opt').forEach(function (x) {
      x.disabled = true;
      if (x.dataset.ok === '1') x.classList.add('right');
    });
    if (!ok) btn.classList.add('wrong');

    var verdict = quiz.querySelector('.verdict');
    if (!verdict) return;
    if (ok) {
      verdict.textContent = '✓ 答对了。' + (btn.dataset.why || '');
    } else {
      verdict.textContent = '✗ 正确答案是「' + (right ? right.textContent : '') + '」。' + (right ? (right.dataset.why || '') : '');
    }
    verdict.className = 'verdict ' + (ok ? 'ok' : 'bad');
    quiz.dataset.done = '1';
  });
})();
