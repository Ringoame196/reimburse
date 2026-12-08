'use strict';

function renderNavbar() {
  const container = document.getElementById('navbar-container');
  if (!container) return;

  const path = window.location.pathname;
  const isForm = path.startsWith('/form');
  const isView = path.startsWith('/view');
  const isLog = path.startsWith('/log');
  const isManage = path.startsWith('/manage');

  container.innerHTML = `
    <nav class="navbar navbar-expand bg-white border-bottom mb-4">
      <div class="container" style="max-width: 820px;">
        <span class="navbar-brand fw-bold mb-0">精算</span>
        <div class="navbar-nav gap-2">
          <a class="nav-link${isForm ? ' active fw-semibold' : ''}" href="/form">登録フォーム</a>
          <a class="nav-link${isView ? ' active fw-semibold' : ''}" href="/view">精算一覧</a>
          <a class="nav-link${isLog ? ' active fw-semibold' : ''}" href="/log">ログ</a>
          <a class="nav-link${isManage ? ' active fw-semibold' : ''}" href="/manage">管理画面</a>
        </div>
      </div>
    </nav>
  `;
}

document.addEventListener('DOMContentLoaded', renderNavbar);