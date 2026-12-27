/* =========================================
   UNIFIED SCRIPT - Theme System + All Features
   ========================================= */

// Global variable for next lesson ID
let pendingNextLessonId = null;
const lessonFetchCache = new Map();
let activeSwitchToken = 0;

function enhanceLessonElement(lessonEl) {
    if (!lessonEl || lessonEl.dataset.enhanced === 'true') return;
    lessonEl.dataset.enhanced = 'true';

    // Wrap videos & ensure YouTube iframes carry strict-origin-when-cross-origin
    lessonEl.querySelectorAll('.video-container').forEach(div => {
        div.querySelectorAll('iframe').forEach(iframe => {
            if (!iframe.getAttribute('referrerpolicy')) {
                iframe.setAttribute('referrerpolicy', 'strict-origin-when-cross-origin');
            }
        });
        if (!div.closest('.video-wrapper')) {
            const wrapper = document.createElement('div');
            wrapper.className = 'video-wrapper';
            div.parentNode.insertBefore(wrapper, div);
            wrapper.appendChild(div);
        }
    });

    // Style conjugation grids
    lessonEl.querySelectorAll('.conjugation-grid > div').forEach(div => {
        div.classList.add('conjugation-item');
    });

    // Attach subheading anchors & flashcard TTS buttons (idempotent)
    if (typeof attachSubheadingAnchors === 'function') attachSubheadingAnchors();
    if (typeof attachFlashcardAudioButtons === 'function') attachFlashcardAudioButtons();
}

async function ensureLessonLoaded(lessonId) {
    const existing = document.getElementById(lessonId);
    if (existing) {
        enhanceLessonElement(existing);
        return existing;
    }

    if (!lessonFetchCache.has(lessonId)) {
        const activeLang = (typeof getActiveLang === 'function')
            ? getActiveLang()
            : (document.body.getAttribute('data-lang') || 'uk');
        const url = `/${activeLang}/api/lesson/${encodeURIComponent(lessonId)}/`;
        const promise = fetch(url, { headers: { 'X-Requested-With': 'XMLHttpRequest' } })
            .then(resp => {
                if (!resp.ok) throw new Error(`HTTP ${resp.status}`);
                return resp.json();
            })
            .then(data => {
                const container = document.querySelector('.lesson-scroll-area');
                if (!container || !data.html) return null;
                const already = document.getElementById(lessonId);
                if (already) return already;
                const temp = document.createElement('div');
                temp.innerHTML = data.html.trim();
                const newEl = temp.firstElementChild;
                if (newEl) {
                    newEl.classList.remove('active');
                    container.appendChild(newEl);
                    enhanceLessonElement(newEl);
                }
                return newEl;
            })
            .catch(err => {
                lessonFetchCache.delete(lessonId);
                console.warn('Lazy lesson load failed:', lessonId, err);
                return null;
            });
        lessonFetchCache.set(lessonId, promise);
    }

    return lessonFetchCache.get(lessonId);
}

function prefetchAdjacentLesson(currentLessonId) {
    const navItems = Array.from(document.querySelectorAll('.nav-item[data-lesson-id]'));
    const idx = navItems.findIndex(item => item.getAttribute('data-lesson-id') === currentLessonId);
    if (idx >= 0 && idx + 1 < navItems.length) {
        const nextId = navItems[idx + 1].getAttribute('data-lesson-id');
        if (nextId && !document.getElementById(nextId) && !lessonFetchCache.has(nextId)) {
            const runPrefetch = () => ensureLessonLoaded(nextId);
            if (typeof requestIdleCallback === 'function') {
                requestIdleCallback(runPrefetch, { timeout: 1500 });
            } else {
                setTimeout(runPrefetch, 600);
            }
        }
    }
}

// ========================================
// THEME SYSTEM
// ========================================

function toggleTheme() {
    const root = document.documentElement;
    const body = document.body;
    const themeToggle = document.getElementById('themeToggle');
    const isDark = root.getAttribute('data-theme') === 'dark';
    const newTheme = isDark ? 'light' : 'dark';
    
    root.setAttribute('data-theme', newTheme);
    body.setAttribute('data-theme', newTheme);
    if (themeToggle) themeToggle.checked = !isDark;
    localStorage.setItem('preferredTheme', newTheme);
}

function applyStoredTheme() {
    const savedTheme = localStorage.getItem('preferredTheme') || 'light';
    document.documentElement.setAttribute('data-theme', savedTheme);
    document.body.setAttribute('data-theme', savedTheme);
    
    const themeToggle = document.getElementById('themeToggle');
    if (themeToggle) {
        themeToggle.checked = savedTheme === 'dark';
    }
}

function applyStoredLang() {
    const bodyLang = document.body.getAttribute('data-lang');
    const savedLang = localStorage.getItem('preferredLang');
    
    // Server-side (bodyLang) is the primary source of truth on load
    const finalLang = bodyLang || 'uk';
    
    document.documentElement.setAttribute('data-lang', finalLang);
    document.body.setAttribute('data-lang', finalLang);
    localStorage.setItem('preferredLang', finalLang);
    
    document.querySelectorAll('.option-btn[data-lang]').forEach(btn => {
        btn.classList.toggle('active', btn.dataset.lang === finalLang);
    });
    
    updateSearchPlaceholders(finalLang);
}

function updateSearchPlaceholders(lang) {
    const placeholders = {
        'ru': 'Поиск...',
        'uk': 'Пошук...',
        'en': 'Search...',
        'fr': 'Rechercher...'
    };
    
    const text = placeholders[lang] || placeholders['ru'];
    document.querySelectorAll('.search-input').forEach(input => {
        input.placeholder = text;
    });
}

// ========================================
// INITIALIZATION
// ========================================

document.addEventListener('DOMContentLoaded', () => {
    // Apply saved theme and language FIRST
    applyStoredTheme();
    applyStoredLang();
    
    // 1. Wrap videos & ensure YouTube iframes carry strict-origin-when-cross-origin (prevents Error 153)
    document.querySelectorAll('.video-container').forEach(div => {
        div.querySelectorAll('iframe').forEach(iframe => {
            if (!iframe.getAttribute('referrerpolicy')) {
                iframe.setAttribute('referrerpolicy', 'strict-origin-when-cross-origin');
            }
        });
        if (!div.closest('.video-wrapper')) {
            const wrapper = document.createElement('div');
            wrapper.className = 'video-wrapper';
            div.parentNode.insertBefore(wrapper, div);
            wrapper.appendChild(div);
        }
    });
    
    // 2. Style conjugation grids
    document.querySelectorAll('.conjugation-grid > div').forEach(div => {
        div.classList.add('conjugation-item');
    });
    
    // 3. Setup event listeners
    document.getElementById('sidebarOverlay')?.addEventListener('click', closeSidebar);
    
    // Search handlers
    document.querySelectorAll('.search-input').forEach(input => {
        input.addEventListener('input', (e) => handleSearch(e.target.value.trim()));
    });
    
    // 4. Progress tracking & Header Gamification Stats
    if ('serviceWorker' in navigator) {
        navigator.serviceWorker.register('/sw.js').catch(() => {});
    }
    initSidebarTopicsState();
    loadHeaderStats();
    loadProgress();
    syncInitialProgressWithServer();
    attachFlashcardAudioButtons();
    document.querySelectorAll('.progress-indicator').forEach(indicator => {
        indicator.addEventListener('click', (e) => {
            e.stopPropagation();
            toggleProgress(indicator.closest('.nav-item'));
        });
    });
    
    // 5. Keyboard shortcuts
    document.addEventListener('keydown', handleKeydown);
    
    // 6. Handle window resize
    window.addEventListener('resize', () => {
        if (window.innerWidth > 900) {
            closeSidebar();
        }
    });

    // 7. Attach # anchor links to lesson subheadings & resolve initial URL hash, server-selected topic/lesson, or last lesson
    attachSubheadingAnchors();
    const serverInitialTopic = document.body.getAttribute('data-initial-topic');
    const serverInitialLesson = document.body.getAttribute('data-initial-lesson');
    if (window.location.hash && handleHashRoute(window.location.hash, { pushHistory: false })) {
        // Handled by URL hash
    } else if (serverInitialTopic) {
        handleHashRoute(`#${serverInitialTopic}`, { pushHistory: false, keepPathname: true });
    } else if (serverInitialLesson && document.getElementById(serverInitialLesson)) {
        switchLesson(serverInitialLesson, null, { updateHash: false });
    } else {
        loadLastLesson();
    }
    window.addEventListener('hashchange', () => {
        handleHashRoute(window.location.hash, { pushHistory: false });
    });
    window.addEventListener('popstate', () => {
        handlePopStateRoute();
    });

    // 8. Update Nav Buttons
    updateNavButtonsState();
    
    // 9. Theme & Festive Snowfall switcher listeners
    const themeToggle = document.getElementById('themeToggle');
    if (themeToggle) {
        themeToggle.addEventListener('change', () => {
            toggleTheme();
        });
    }
    initFestiveSnowfall();
    
    // 10. Language selection
    document.querySelectorAll('.option-btn[data-lang]').forEach(btn => {
        btn.addEventListener('click', () => {
            const lang = btn.dataset.lang;
            document.documentElement.setAttribute('data-lang', lang);
            document.body.setAttribute('data-lang', lang);
            
            btn.parentElement.querySelectorAll('.option-btn').forEach(b => b.classList.remove('active'));
            btn.classList.add('active');
            localStorage.setItem('preferredLang', lang);
            
            updateSearchPlaceholders(lang);
        });
    });
});

// ========================================
function saveSidebarTopicsState() {
    try {
        const expanded = Array.from(document.querySelectorAll('.topic-group:not(.collapsed)'))
            .map(g => g.dataset.topicSlug)
            .filter(Boolean);
        localStorage.setItem('expandedTopics', JSON.stringify(expanded));
    } catch (_) {}
}

function initSidebarTopicsState() {
    const groups = Array.from(document.querySelectorAll('.topic-group'));
    if (!groups.length) return;

    let saved = null;
    try {
        const raw = localStorage.getItem('expandedTopics');
        if (raw) saved = JSON.parse(raw);
    } catch (_) {}

    if (Array.isArray(saved)) {
        const savedSet = new Set(saved);
        groups.forEach(g => {
            const isOpen = savedSet.has(g.dataset.topicSlug);
            g.classList.toggle('collapsed', !isOpen);
            g.querySelector('.topic-header')?.setAttribute('aria-expanded', String(isOpen));
        });
    } else {
        // New users: only the first topic is expanded; all others start collapsed
        groups.forEach((g, idx) => {
            const isOpen = idx === 0;
            g.classList.toggle('collapsed', !isOpen);
            g.querySelector('.topic-header')?.setAttribute('aria-expanded', String(isOpen));
        });
    }

    // Always ensure the active lesson's topic is expanded (e.g. direct lesson link)
    const activeParent = document.querySelector('.nav-item.active')?.closest('.topic-group');
    if (activeParent) {
        activeParent.classList.remove('collapsed');
        activeParent.querySelector('.topic-header')?.setAttribute('aria-expanded', 'true');
    }
}

function syncSidebarTopicsToProgress() {
    // Only auto-adjust if user has not manually customized topic collapse state
    try {
        if (localStorage.getItem('expandedTopics')) return;
    } catch (_) {}

    const groups = Array.from(document.querySelectorAll('.topic-group'));
    if (!groups.length) return;

    // Find the first topic that still has at least one uncompleted lesson (where user left off)
    let targetGroup = groups.find(g => {
        const items = Array.from(g.querySelectorAll('.nav-item'));
        return items.length > 0 && items.some(item => !item.classList.contains('completed'));
    });
    if (!targetGroup) {
        targetGroup = groups[groups.length - 1];
    }

    groups.forEach(g => {
        const isOpen = g === targetGroup;
        g.classList.toggle('collapsed', !isOpen);
        g.querySelector('.topic-header')?.setAttribute('aria-expanded', String(isOpen));
    });

    const activeParent = document.querySelector('.nav-item.active')?.closest('.topic-group');
    if (activeParent) {
        activeParent.classList.remove('collapsed');
        activeParent.querySelector('.topic-header')?.setAttribute('aria-expanded', 'true');
    }
}

function toggleTopic(header) {
    const topicGroup = header.closest('.topic-group');
    if (!topicGroup) return;
    const isCollapsed = topicGroup.classList.toggle('collapsed');
    header.setAttribute('aria-expanded', !isCollapsed);
    saveSidebarTopicsState();
}

function switchLesson(lessonId, element, options = {}) {
    const { updateHash = true, customHash = null, skipScrollTop = false } = options;
    const prevActive = document.querySelector('.lesson-view.active');

    // 1. Update Navigation Active State
    document.querySelectorAll('.nav-item').forEach(el => el.classList.remove('active'));
    
    let navItem = element;
    if (!navItem) {
        navItem = document.querySelector(`.nav-item[data-lesson-id="${lessonId}"]`);
    }

    if (navItem) {
        navItem.classList.add('active');
        const parentTopic = navItem.closest('.topic-group');
        if (parentTopic && parentTopic.classList.contains('collapsed')) {
            parentTopic.classList.remove('collapsed');
            parentTopic.querySelector('.topic-header')?.setAttribute('aria-expanded', 'true');
        }
        navItem.scrollIntoView({ behavior: 'smooth', block: 'nearest' });
    }

    // 2. Handle Content Transition (lazy-load lesson if not yet in DOM)
    const switchToken = ++activeSwitchToken;
    const activateTarget = (target) => {
        if (switchToken !== activeSwitchToken) return;

        document.querySelectorAll('.lesson-view').forEach(el => {
            el.classList.remove('active');
            el.style.display = ''; // Clear inline display
            el.style.opacity = '';
            el.style.transform = '';
        });

        if (target) {
            // Reset quiz visibility if switching lessons
            const quizContainer = target.querySelector('.quiz-container');
            const lessonBody = target.querySelectorAll('.lesson-body');
            const lessonTitles = target.querySelectorAll('.lesson-title');
            const navButtons = target.querySelector('.lesson-footer-nav');
            const quizQuestions = target.querySelector('.quiz-questions');
            const quizResults = target.querySelector('.quiz-results');

            if (quizContainer) quizContainer.style.display = 'none';
            if (quizQuestions) quizQuestions.style.display = 'block';
            if (quizResults) quizResults.style.display = 'none';
            lessonBody.forEach(el => el.style.display = '');
            lessonTitles.forEach(el => el.style.display = '');
            if (navButtons) navButtons.style.display = '';

            // 1. Jump cleanly to top of new lesson (unless scrolling to a subheading anchor)
            if (!skipScrollTop) {
                window.scrollTo(0, 0);
            }

            // 2. Clean opacity reveal without persistent 3D/2D transform layer on tall container
            target.style.display = 'block';
            target.style.opacity = '0';

            requestAnimationFrame(() => {
                target.classList.add('active');
                target.style.opacity = '';
                cachedProgressBar = target.querySelector('.reading-progress-bar');
                scheduleReadingProgressUpdate();
            });

            // 3. Prefetch the next lesson in background for instant navigation
            prefetchAdjacentLesson(lessonId);
        }
    };

    const existingTarget = document.getElementById(lessonId);
    if (existingTarget) {
        enhanceLessonElement(existingTarget);
        activateTarget(existingTarget);
    } else {
        const scrollArea = document.querySelector('.lesson-scroll-area');
        if (scrollArea) scrollArea.style.opacity = '0.6';
        ensureLessonLoaded(lessonId).then(loadedTarget => {
            if (scrollArea) scrollArea.style.opacity = '';
            activateTarget(loadedTarget);
        });
    }

    // 3. Stop videos only in the previously active lesson when switching away
    if (prevActive && prevActive.id !== lessonId) {
        prevActive.querySelectorAll('iframe').forEach(iframe => {
            const src = iframe.getAttribute('src');
            if (src) {
                iframe.setAttribute('referrerpolicy', 'strict-origin-when-cross-origin');
                iframe.setAttribute('src', src);
            }
        });
    }

    // 4. Save current lesson & update URL + language switch target
    saveLastLesson(lessonId);
    const nextInput = document.getElementById('langSwitchNextInput');
    if (nextInput && lessonId) {
        nextInput.value = customHash && !customHash.includes('-s')
            ? `/sections/${customHash}/`
            : `/lessons/${lessonId}/`;
    }
    if (updateHash && lessonId) {
        const activeLang = getActiveLang();
        let nextUrl;
        if (customHash && customHash.includes('-s')) {
            nextUrl = `/${activeLang}/lessons/${lessonId}/#${customHash}`;
        } else if (customHash) {
            nextUrl = `/${activeLang}/sections/${customHash}/`;
        } else {
            nextUrl = `/${activeLang}/lessons/${lessonId}/`;
        }
        if (`${window.location.pathname}${window.location.hash}` !== nextUrl) {
            history.pushState(null, '', nextUrl);
        }
    }

    // 5. Close mobile sidebar
    closeSidebar();

    // 6. Update Buttons
    setTimeout(updateNavButtonsState, 50);
}

function toggleSidebar() {
    const sidebar = document.getElementById('sidebar');
    const overlay = document.getElementById('sidebarOverlay');
    const hamburger = document.getElementById('hamburger');
    
    if (!sidebar) {
        if (typeof toggleUserMenu === 'function') {
            toggleUserMenu();
        } else {
            window.location.href = '/';
        }
        return;
    }

    const isOpening = !sidebar.classList.contains('active');
    
    sidebar.classList.toggle('active');
    if (overlay) overlay.classList.toggle('active');
    
    if (hamburger) {
        if (isOpening) {
            hamburger.classList.remove('is-closed');
            hamburger.classList.add('is-open');
            document.body.style.overflow = 'hidden';
        } else {
            hamburger.classList.remove('is-open');
            hamburger.classList.add('is-closed');
            document.body.style.overflow = '';
        }
    }
}

function closeSidebar() {
    const sidebar = document.getElementById('sidebar');
    const overlay = document.getElementById('sidebarOverlay');
    const hamburger = document.getElementById('hamburger');
    
    if (sidebar && sidebar.classList.contains('active')) {
        sidebar.classList.remove('active');
        if (overlay) overlay.classList.remove('active');
        if (hamburger) {
            hamburger.classList.remove('is-open');
            hamburger.classList.add('is-closed');
        }
        document.body.style.overflow = '';
    }
}

// ========================================
// SEARCH FUNCTIONALITY
// ========================================

function escapeRegExp(string) {
    return string.replace(/[.*+?^${}()|[\]\\]/g, '\\$&');
}

function clearHighlights() {
    document.querySelectorAll('mark').forEach(mark => {
        mark.replaceWith(document.createTextNode(mark.textContent));
    });
    document.querySelector('.main-content')?.normalize();
}

function highlightText(root, regex) {
    if (!root) return;
    
    const walker = document.createTreeWalker(root, NodeFilter.SHOW_TEXT, null, false);
    const textNodes = [];
    
    while (walker.nextNode()) {
        textNodes.push(walker.currentNode);
    }

    textNodes.forEach(node => {
        if (!node.nodeValue.trim()) return;
        if (['MARK', 'SCRIPT', 'STYLE'].includes(node.parentNode.tagName)) return;
        if (node.parentNode.classList?.contains('heading-hash-link') || node.parentNode.classList?.contains('subheading-hash-link')) return;

        const globalRegex = new RegExp(regex.source, regex.flags + 'g');
        
        if (globalRegex.test(node.nodeValue)) {
            globalRegex.lastIndex = 0;
            const fragment = document.createDocumentFragment();
            let lastIdx = 0;
            let match;
            
            while ((match = globalRegex.exec(node.nodeValue)) !== null) {
                const fullMatch = match[0];
                const prefix = match[1] || '';
                const target = match[2] || fullMatch;
                const matchIndex = match.index;

                fragment.appendChild(document.createTextNode(
                    node.nodeValue.substring(lastIdx, matchIndex)
                ));
                
                if (prefix) {
                    fragment.appendChild(document.createTextNode(prefix));
                }
                
                const mark = document.createElement('mark');
                mark.textContent = target;
                fragment.appendChild(mark);
                
                lastIdx = matchIndex + fullMatch.length;
            }
            
            fragment.appendChild(document.createTextNode(
                node.nodeValue.substring(lastIdx)
            ));
            
            node.parentNode.replaceChild(fragment, node);
        }
    });
}

let searchDebounceTimer = null;
let lastSearchQuery = '';

function applySearchFilter(query, serverMatchSet = null) {
    const escapedQuery = escapeRegExp(query);
    const searchRegex = new RegExp(
        '(^|[^a-zA-Z0-9\\u0400-\\u04FF_])(' + escapedQuery + ')',
        'i'
    );

    document.querySelectorAll('.nav-item').forEach(item => {
        const lessonId = item.getAttribute('data-lesson-id');
        const titleText = item.textContent;
        const contentEl = document.getElementById(lessonId);
        const contentText = contentEl ? contentEl.textContent : '';

        const matchTitle = searchRegex.test(titleText);
        const matchContent = searchRegex.test(contentText);
        const matchServer = serverMatchSet ? serverMatchSet.has(lessonId) : false;

        if (matchTitle || matchContent || matchServer) {
            item.style.display = 'flex';
            if (matchContent && contentEl) {
                highlightText(contentEl, searchRegex);
            }
        } else {
            item.style.display = 'none';
        }
    });

    document.querySelectorAll('.topic-group').forEach(group => {
        const hasVisible = Array.from(group.querySelectorAll('.nav-item'))
            .some(el => el.style.display !== 'none');
        group.style.display = hasVisible ? '' : 'none';
        if (hasVisible && group.classList.contains('collapsed')) {
            group.classList.remove('collapsed');
            group.querySelector('.topic-header')?.setAttribute('aria-expanded', 'true');
        }
    });
    updateNavButtonsState();
}

function handleSearch(query) {
    clearHighlights();
    lastSearchQuery = query;
    if (searchDebounceTimer) clearTimeout(searchDebounceTimer);

    if (!query) {
        document.querySelectorAll('.nav-item').forEach(item => {
            item.style.display = 'flex';
        });
        document.querySelectorAll('.topic-group').forEach(group => {
            group.style.display = '';
        });
        updateNavButtonsState();
        return;
    }

    // Immediate client-side filter on sidebar titles & loaded lessons
    applySearchFilter(query, null);

    // Debounced full-text server search across all 90 lazy-loaded lessons
    if (query.length >= 2) {
        searchDebounceTimer = setTimeout(() => {
            const activeLang = (typeof getActiveLang === 'function')
                ? getActiveLang()
                : (document.body.getAttribute('data-lang') || 'uk');
            fetch(`/${activeLang}/api/search/?q=${encodeURIComponent(query)}`)
                .then(r => (r.ok ? r.json() : null))
                .then(data => {
                    if (!data || lastSearchQuery !== query) return;
                    applySearchFilter(query, new Set(data.matches || []));
                })
                .catch(() => {});
        }, 220);
    }
}

// ========================================
// PROGRESS TRACKING & SERVER SYNC
// ========================================

function getCsrfToken() {
    const input = document.querySelector('[name=csrfmiddlewaretoken]');
    if (input && input.value) return input.value;
    const match = document.cookie.match(/(?:^|;\s*)csrftoken=([^;]+)/);
    return match ? decodeURIComponent(match[1]) : '';
}

function isUserAuthenticated() {
    return document.body.getAttribute('data-authenticated') === 'true';
}

async function postProgressApi(payload) {
    if (!isUserAuthenticated()) return null;
    try {
        const resp = await fetch('/auth/api/progress/', {
            method: 'POST',
            headers: {
                'Content-Type': 'application/json',
                'X-CSRFToken': getCsrfToken(),
            },
            body: JSON.stringify(payload),
        });
        if (!resp.ok) return null;
        const data = await resp.json();
        if (data && data.authenticated) {
            applyServerProgressState(data);
        }
        return data;
    } catch (_) {
        return null;
    }
}

let serverCompletedMap = {};

function clearCachedAccountProgress() {
    try {
        localStorage.removeItem('lessonProgress');
        localStorage.removeItem('lessonRewarded');
        localStorage.removeItem('userXP');
        localStorage.removeItem('userStreak');
        localStorage.removeItem('lastActivityDate');
        localStorage.removeItem('completedLessons');
    } catch (_) {}
}

function applyServerProgressState(data) {
    serverCompletedMap = {};
    (data.completed_lessons || []).forEach(lid => {
        serverCompletedMap[lid] = true;
    });
    loadProgress();
    if ((data.completed_lessons || []).length > 0) {
        syncSidebarTopicsToProgress();
    }
    renderHeaderStats(data.streak, data.xp);
}

function syncInitialProgressWithServer() {
    if (!isUserAuthenticated()) return;
    postProgressApi({
        action: 'sync',
        completed_lessons: [],
        local_xp: 0,
    });
}

function updateSidebarTopicProgress() {
    const authed = isUserAuthenticated();
    document.querySelectorAll('.topic-group').forEach(group => {
        const items = group.querySelectorAll('.nav-item');
        const total = items.length;
        const done = authed ? group.querySelectorAll('.nav-item.completed').length : 0;
        const badge = group.querySelector('.topic-badge');
        const fill = group.querySelector('.topic-mini-fill');
        if (badge) {
            badge.textContent = authed && done > 0 ? `${done}/${total}` : String(total);
            badge.classList.toggle('is-complete', authed && total > 0 && done === total);
        }
        if (fill) {
            fill.style.width = total > 0 ? `${Math.round((done / total) * 100)}%` : '0%';
        }
    });
}

function loadProgress() {
    if (!isUserAuthenticated()) {
        // Guests never inherit cached progress from a previously logged-in account
        clearCachedAccountProgress();
        serverCompletedMap = {};
        document.querySelectorAll('.nav-item').forEach(item => {
            item.classList.remove('completed');
            item.querySelector('.progress-indicator')?.setAttribute('aria-checked', 'false');
        });
        updateSidebarTopicProgress();
        return;
    }

    document.querySelectorAll('.nav-item').forEach(item => {
        const lessonId = item.getAttribute('data-lesson-id');
        const indicator = item.querySelector('.progress-indicator');
        const isDone = Boolean(serverCompletedMap[lessonId]);
        
        item.classList.toggle('completed', isDone);
        indicator?.setAttribute('aria-checked', isDone ? 'true' : 'false');
    });
    updateSidebarTopicProgress();
}

function markLessonCompleted(lessonId) {
    if (!lessonId || !isUserAuthenticated()) return;
    serverCompletedMap[lessonId] = true;

    const navItem = document.querySelector(`.nav-item[data-lesson-id="${CSS.escape(lessonId)}"]`);
    if (navItem) {
        navItem.classList.add('completed');
        navItem.querySelector('.progress-indicator')?.setAttribute('aria-checked', 'true');
    }
    updateSidebarTopicProgress();
}

function bumpGuestDailyStreak() {
    return 0;
}

function toggleProgress(navItem) {
    if (!navItem) return;
    if (!isUserAuthenticated()) return;
    const lessonId = navItem.getAttribute('data-lesson-id');
    const indicator = navItem.querySelector('.progress-indicator');
    
    navItem.classList.toggle('completed');
    const isCompleted = navItem.classList.contains('completed');
    indicator?.setAttribute('aria-checked', isCompleted ? 'true' : 'false');
    
    if (isCompleted) {
        serverCompletedMap[lessonId] = true;
    } else {
        delete serverCompletedMap[lessonId];
    }
    updateSidebarTopicProgress();
    
    postProgressApi({
        action: 'toggle',
        lesson_id: lessonId,
        completed: isCompleted,
    });
}

// ========================================
// KEYBOARD NAVIGATION
// ========================================

function navigateLesson(direction) {
    const activeItem = document.querySelector('.nav-item.active');
    if (!activeItem) return;

    let targetItem = direction === 'next' 
        ? activeItem.nextElementSibling 
        : activeItem.previousElementSibling;

    while (targetItem && targetItem.classList.contains('nav-item')) {
        if (targetItem.style.display !== 'none') {
            targetItem.click();
            targetItem.scrollIntoView({ behavior: 'smooth', block: 'center' });
            return;
        }
        targetItem = direction === 'next'
            ? targetItem.nextElementSibling
            : targetItem.previousElementSibling;
    }
}

function handleKeydown(e) {
    if ((e.metaKey || e.ctrlKey) && e.key.toLowerCase() === 'k') {
        e.preventDefault();
        const searchInput = document.querySelector('.search-input');
        if (searchInput) {
            searchInput.focus();
            searchInput.select();
        }
        return;
    }

    if (['INPUT', 'TEXTAREA'].includes(e.target.tagName)) {
        if (e.key === 'Escape') e.target.blur();
        return;
    }

    switch (e.key) {
        case '/':
            e.preventDefault();
            document.querySelector('.search-input')?.focus();
            break;
        case 'Escape':
            closeSidebar();
            break;
        case 'ArrowRight':
            navigateLesson('next');
            break;
        case 'ArrowLeft':
            navigateLesson('prev');
            break;
    }
}

// ========================================
// LAST VIEWED LESSON
// ========================================

function saveLastLesson(lessonId) {
    localStorage.setItem('lastViewedLesson', lessonId);
}

function loadLastLesson() {
    const lastLessonId = localStorage.getItem('lastViewedLesson');
    
    if (lastLessonId) {
        const lessonElement = document.querySelector(`[data-lesson-id="${lastLessonId}"]`);
        if (lessonElement) {
            switchLesson(lastLessonId, lessonElement, { updateHash: false });
            return;
        }
    }
    
    const firstLesson = document.querySelector('.nav-item');
    if (firstLesson) {
        const firstLessonId = firstLesson.getAttribute('data-lesson-id');
        switchLesson(firstLessonId, firstLesson, { updateHash: false });
    }
}

// ========================================
// MULTILINGUAL SECTION & LESSON LINK ROUTING + SHARE TOAST
// ========================================

function getActiveLang() {
    return (document.body.getAttribute('data-lang') || 'uk').split('-')[0].toLowerCase();
}

function buildMultilangRelativeUrl(kind, slug, langCode) {
    const clean = (slug || '').replace(/^#/, '');
    if (kind === 'section') {
        return langCode === 'auto' ? `/sections/${clean}/` : `/${langCode}/sections/${clean}/`;
    }
    if (kind === 'sub') {
        const subMatch = clean.match(/^(.+)-s(\d+)$/i);
        const lessonSlug = subMatch ? subMatch[1] : clean;
        return langCode === 'auto'
            ? `/lessons/${lessonSlug}/#${clean}`
            : `/${langCode}/lessons/${lessonSlug}/#${clean}`;
    }
    return langCode === 'auto' ? `/lessons/${clean}/` : `/${langCode}/lessons/${clean}/`;
}

function attachSubheadingAnchors() {
    const activeLang = getActiveLang();
    document.querySelectorAll('.lesson-view').forEach(lessonView => {
        const lessonId = lessonView.id;
        if (!lessonId) return;

        lessonView.querySelectorAll('.lesson-body').forEach(body => {
            body.querySelectorAll('h2, h3').forEach((heading, idx) => {
                if (heading.querySelector('.subheading-hash-link')) return;
                const subHash = `${lessonId}-s${idx + 1}`;
                heading.setAttribute('data-section-hash', subHash);

                const anchor = document.createElement('a');
                anchor.href = `/${activeLang}/lessons/${lessonId}/#${subHash}`;
                anchor.className = 'subheading-hash-link';
                anchor.title = `#${subHash}`;
                anchor.setAttribute('aria-label', `Link to section ${subHash}`);
                anchor.textContent = '#';
                anchor.addEventListener('click', (e) => copyHashLink(e, subHash, 'sub'));
                heading.appendChild(anchor);
            });
        });
    });
}

function flashCopiedAnchor(anchorEl) {
    if (!anchorEl) return;
    anchorEl.classList.add('copied');
    anchorEl.textContent = '✓';
    setTimeout(() => {
        anchorEl.classList.remove('copied');
        anchorEl.textContent = '#';
    }, 1200);
}

let shareToastTimer = null;

function showMultilangShareToast(kind, slug, initialCopiedLang) {
    let toast = document.getElementById('multilangShareToast');
    if (!toast) {
        toast = document.createElement('div');
        toast.id = 'multilangShareToast';
        toast.className = 'multilang-share-toast';
        toast.setAttribute('role', 'status');
        document.body.appendChild(toast);
    }

    const uiLang = getActiveLang();
    const titles = {
        uk: '🔗 Посилання скопійовано',
        ru: '🔗 Ссылка скопирована',
        en: '🔗 Link copied',
        fr: '🔗 Lien copié',
    };
    const autoLabels = {
        uk: '🌐 Авто',
        ru: '🌐 Авто',
        en: '🌐 Auto',
        fr: '🌐 Auto',
    };

    const langOptions = [
        { code: 'uk', label: '🇺🇦 UK' },
        { code: 'fr', label: '🇫🇷 FR' },
        { code: 'en', label: '🇬🇧 EN' },
        { code: 'ru', label: '🏳️ RU' },
        { code: 'auto', label: autoLabels[uiLang] || '🌐 Auto' },
    ];

    function renderToast(copiedLang) {
        const relPath = buildMultilangRelativeUrl(kind, slug, copiedLang);
        toast.innerHTML = `
            <div class="share-toast-top">
                <span class="share-toast-title">${titles[uiLang] || titles.uk}</span>
                <button type="button" class="share-toast-close" aria-label="Close">×</button>
            </div>
            <div class="share-toast-url">${relPath}</div>
            <div class="share-toast-langs">
                ${langOptions.map(opt => `
                    <button type="button"
                            class="share-lang-pill ${opt.code === copiedLang ? 'copied' : ''}"
                            data-share-lang="${opt.code}">
                        ${opt.label}${opt.code === copiedLang ? ' ✓' : ''}
                    </button>
                `).join('')}
            </div>
        `;

        toast.querySelector('.share-toast-close')?.addEventListener('click', () => {
            toast.classList.remove('visible');
        });

        toast.querySelectorAll('.share-lang-pill').forEach(btn => {
            btn.addEventListener('click', () => {
                const chosen = btn.getAttribute('data-share-lang');
                const chosenRel = buildMultilangRelativeUrl(kind, slug, chosen);
                const fullUrl = `${window.location.origin}${chosenRel}`;
                if (navigator.clipboard && navigator.clipboard.writeText) {
                    navigator.clipboard.writeText(fullUrl).catch(() => {});
                }
                renderToast(chosen);
                resetDismissTimer();
            });
        });
    }

    function resetDismissTimer() {
        if (shareToastTimer) clearTimeout(shareToastTimer);
        shareToastTimer = setTimeout(() => {
            toast.classList.remove('visible');
        }, 6000);
    }

    renderToast(initialCopiedLang);
    requestAnimationFrame(() => toast.classList.add('visible'));
    resetDismissTimer();
}

function copyMultilangUrl(kind, slug, anchorEl) {
    const activeLang = getActiveLang();
    const relPath = buildMultilangRelativeUrl(kind, slug, activeLang);
    const fullUrl = `${window.location.origin}${relPath}`;
    if (navigator.clipboard && navigator.clipboard.writeText) {
        navigator.clipboard.writeText(fullUrl).catch(() => {});
    }
    flashCopiedAnchor(anchorEl);
    showMultilangShareToast(kind, slug, activeLang);
}

function navigateToTopicHash(event, topicSlug) {
    if (event) {
        event.preventDefault();
        event.stopPropagation();
    }
    const activeLang = getActiveLang();
    const nextUrl = buildMultilangRelativeUrl('section', topicSlug, activeLang);
    if (window.location.pathname !== nextUrl) {
        history.pushState(null, '', nextUrl);
    }
    const nextInput = document.getElementById('langSwitchNextInput');
    if (nextInput) {
        nextInput.value = `/sections/${topicSlug}/`;
    }
    handleHashRoute(`#${topicSlug}`, { pushHistory: false, keepPathname: true });
    copyMultilangUrl('section', topicSlug, event?.currentTarget);
}

function copyHashLink(event, hashValue, kind = 'lesson') {
    if (event) {
        event.preventDefault();
        event.stopPropagation();
    }
    const resolvedKind = kind === 'sub' || (hashValue || '').match(/^.+-s\d+$/i) ? 'sub' : 'lesson';
    const activeLang = getActiveLang();
    const nextUrl = buildMultilangRelativeUrl(resolvedKind, hashValue, activeLang);
    if (`${window.location.pathname}${window.location.hash}` !== nextUrl) {
        history.pushState(null, '', nextUrl);
    }
    handleHashRoute(`#${hashValue}`, { pushHistory: false, keepPathname: true });
    copyMultilangUrl(resolvedKind, hashValue, event?.currentTarget);
}

function handlePopStateRoute() {
    if (window.location.hash && handleHashRoute(window.location.hash, { pushHistory: false, keepPathname: true })) {
        return;
    }
    const path = window.location.pathname || '/';
    const sectionMatch = path.match(/^(?:\/(?:uk|ru|en|fr))?\/sections\/([^/]+)\/?$/i);
    if (sectionMatch) {
        handleHashRoute(`#${sectionMatch[1]}`, { pushHistory: false, keepPathname: true });
        return;
    }
    const lessonMatch = path.match(/^(?:\/(?:uk|ru|en|fr))?\/lessons\/([^/]+)\/?$/i);
    if (lessonMatch) {
        handleHashRoute(`#${lessonMatch[1]}`, { pushHistory: false, keepPathname: true });
    }
}

function findTopicGroupByHash(cleanLower) {
    const normalized = cleanLower.replace(/^section-/, '');
    let group = document.querySelector(`.topic-group[data-topic-slug="${CSS.escape(normalized)}"]`);
    if (group) return group;

    const topicNumMatch = normalized.match(/^topic-(\d+)$/);
    if (topicNumMatch) {
        const num = topicNumMatch[1];
        group =
            document.querySelector(`.topic-group[data-topic-order="${num}"]`) ||
            document.querySelector(`.topic-group[data-topic-id="${num}"]`);
    }
    return group;
}

function handleHashRoute(rawHash, options = {}) {
    if (!rawHash || rawHash === '#') return false;
    const { pushHistory = true, keepPathname = false } = options;

    let decoded = '';
    try {
        decoded = decodeURIComponent(rawHash.replace(/^#/, '').trim());
    } catch (_) {
        decoded = rawHash.replace(/^#/, '').trim();
    }
    if (!decoded) return false;
    const lower = decoded.toLowerCase();

    // 1. Match sidebar section / topic (#noel, #basics, #topic-8, #section-noel)
    const topicGroup = findTopicGroupByHash(lower);
    if (topicGroup) {
        const slug = topicGroup.getAttribute('data-topic-slug') || lower;
        topicGroup.classList.remove('collapsed');
        topicGroup.querySelector('.topic-header')?.setAttribute('aria-expanded', 'true');
        topicGroup.querySelector('.topic-header')?.scrollIntoView({ behavior: 'smooth', block: 'nearest' });

        const nextInput = document.getElementById('langSwitchNextInput');
        if (nextInput) {
            nextInput.value = `/sections/${slug}/`;
        }

        const firstNavItem = topicGroup.querySelector('.nav-item');
        if (firstNavItem) {
            const firstLessonId = firstNavItem.getAttribute('data-lesson-id');
            switchLesson(firstLessonId, firstNavItem, {
                updateHash: pushHistory,
                customHash: slug
            });
            if (!pushHistory && !keepPathname && window.location.hash.toLowerCase() !== `#${slug}`) {
                history.replaceState(null, '', `#${slug}`);
            }
        }
        return true;
    }

    // 2. Match exact lesson ID (#lesson-noel-decorations, #lesson1)
    let navItem = document.querySelector(`.nav-item[data-lesson-id="${CSS.escape(decoded)}"]`);
    if (!navItem) {
        navItem = Array.from(document.querySelectorAll('.nav-item')).find(
            el => (el.getAttribute('data-lesson-id') || '').toLowerCase() === lower
        );
    }
    if (navItem) {
        const lessonId = navItem.getAttribute('data-lesson-id');
        switchLesson(lessonId, navItem, { updateHash: pushHistory });
        return true;
    }

    // 3. Match subsection inside a lesson (#lesson-noel-decorations-s2)
    const subMatch = decoded.match(/^(.+)-s(\d+)$/i);
    if (subMatch) {
        const candidateLesson = subMatch[1];
        const parentNav =
            document.querySelector(`.nav-item[data-lesson-id="${CSS.escape(candidateLesson)}"]`) ||
            Array.from(document.querySelectorAll('.nav-item')).find(
                el => (el.getAttribute('data-lesson-id') || '').toLowerCase() === candidateLesson.toLowerCase()
            );
        if (parentNav) {
            const lessonId = parentNav.getAttribute('data-lesson-id');
            const exactSubHash = `${lessonId}-s${subMatch[2]}`;
            switchLesson(lessonId, parentNav, {
                updateHash: pushHistory,
                customHash: exactSubHash,
                skipScrollTop: true
            });
            setTimeout(() => {
                const lessonEl = document.getElementById(lessonId);
                if (!lessonEl) return;
                const heading = lessonEl.querySelector(`[data-section-hash="${exactSubHash}"]`);
                if (heading) {
                    heading.scrollIntoView({ behavior: 'smooth', block: 'start' });
                    heading.classList.remove('hash-target-flash');
                    void heading.offsetWidth;
                    heading.classList.add('hash-target-flash');
                }
            }, 80);
            return true;
        }
    }

    return false;
}

// ========================================
// NAV BUTTONS & MODAL
// ========================================

function getSiblingLessonId(offset) {
    const allItems = Array.from(document.querySelectorAll('.nav-item'));
    const visibleItems = allItems.filter(item => item.style.display !== 'none');
    
    const activeIndex = visibleItems.findIndex(item => item.classList.contains('active'));
    
    if (activeIndex === -1) return null;
    
    const targetIndex = activeIndex + offset;
    
    if (targetIndex >= 0 && targetIndex < visibleItems.length) {
        return visibleItems[targetIndex].getAttribute('data-lesson-id');
    }
    return null;
}

function updateNavButtonsState() {
    const currentLessonView = document.querySelector('.lesson-view.active');
    if (!currentLessonView) return;

    const prevBtn = currentLessonView.querySelector('.nav-btn.prev');
    const nextBtn = currentLessonView.querySelector('.nav-btn.next');

    const prevId = getSiblingLessonId(-1);
    const nextId = getSiblingLessonId(1);

    if (prevBtn) {
        if (prevId) {
            prevBtn.classList.remove('hidden');
            prevBtn.onclick = () => switchLesson(prevId);
        } else {
            prevBtn.classList.add('hidden');
        }
    }

    const hasQuiz = currentLessonView.querySelectorAll('.quiz-question-card').length > 0;

    if (nextBtn) {
        if (nextId || hasQuiz) {
            nextBtn.classList.remove('hidden');
        } else {
            nextBtn.classList.add('hidden');
        }
    }
}

function openNextModal() {
    const currentLessonView = document.querySelector('.lesson-view.active');
    const hasQuiz = currentLessonView
        ? currentLessonView.querySelectorAll('.quiz-question-card').length > 0
        : false;
    const nextId = getSiblingLessonId(1);

    pendingNextLessonId = nextId;

    if (!hasQuiz && nextId) {
        switchLesson(nextId);
        return;
    }

    if (hasQuiz && !nextId) {
        startQuiz();
        return;
    }

    if (nextId) {
        const modal = document.getElementById('nextLessonModal');
        if (modal) {
            modal.style.display = 'flex';
            setTimeout(() => modal.classList.add('open'), 10);
        }
    }
}

function closeModal(event) {
    if (event && event.target.id !== 'nextLessonModal') return;
    
    const modal = document.getElementById('nextLessonModal');
    modal.classList.remove('open');
    setTimeout(() => modal.style.display = 'none', 300);
}

function confirmNextLesson() {
    const modal = document.getElementById('nextLessonModal');
    if (modal) {
        modal.classList.remove('open');
        setTimeout(() => modal.style.display = 'none', 300);
    }

    if (pendingNextLessonId) {
        switchLesson(pendingNextLessonId);
    } else if (quizState.activeLessonId) {
        switchLesson(quizState.activeLessonId);
    }
}

let quizState = {
    currentQuestion: 0,
    score: 0,
    totalQuestions: 0,
    activeLessonId: null
};

function startQuiz() {
    const currentLessonView = document.querySelector('.lesson-view.active');
    if (!currentLessonView) return;

    const lessonId = currentLessonView.id;
    const quizContainer = document.getElementById(`quiz-${lessonId}`);
    const lessonBody = currentLessonView.querySelectorAll('.lesson-body');
    const lessonTitles = currentLessonView.querySelectorAll('.lesson-title');
    const navButtons = currentLessonView.querySelector('.lesson-footer-nav');

    if (!quizContainer) return;

    // Close modal first
    const modal = document.getElementById('nextLessonModal');
    if (modal) {
        modal.classList.remove('open');
        setTimeout(() => modal.style.display = 'none', 300);
    }

    // Hide lesson content and nav
    lessonBody.forEach(el => el.style.display = 'none');
    lessonTitles.forEach(el => el.style.display = 'none');
    if (navButtons) navButtons.style.display = 'none';

    // Shuffle question cards & choices and pick up to 5 random questions per round
    const shuffleInPlace = (arr) => {
        for (let i = arr.length - 1; i > 0; i--) {
            const j = Math.floor(Math.random() * (i + 1));
            [arr[i], arr[j]] = [arr[j], arr[i]];
        }
        return arr;
    };

    const questionsWrap = quizContainer.querySelector('.quiz-questions');
    const resultsWrap = quizContainer.querySelector('.quiz-results');
    const allCards = Array.from(quizContainer.querySelectorAll('.quiz-question-card'));
    shuffleInPlace(allCards);
    const QUIZ_ROUND_LIMIT = 5;
    const roundSize = Math.min(allCards.length, QUIZ_ROUND_LIMIT);

    allCards.forEach((card, idx) => {
        const inRound = idx < roundSize;
        card.dataset.inRound = inRound ? 'true' : 'false';
        card.classList.toggle('active', idx === 0);
        const prevFb = card.querySelector('.quiz-inline-feedback');
        if (prevFb) prevFb.remove();
        const choicesWrap = card.querySelector('.quiz-choices');
        if (choicesWrap) {
            choicesWrap.classList.remove('answered');
            const btns = Array.from(choicesWrap.querySelectorAll('.quiz-choice-btn'));
            shuffleInPlace(btns);
            btns.forEach(b => {
                b.classList.remove('correct', 'incorrect', 'wrong');
                b.disabled = false;
                choicesWrap.appendChild(b);
            });
        }
        if (questionsWrap) {
            questionsWrap.appendChild(card);
        }
    });
    if (questionsWrap) questionsWrap.style.display = 'block';
    if (resultsWrap) resultsWrap.style.display = 'none';

    // Reset and show quiz
    quizState = {
        currentQuestion: 0,
        score: 0,
        totalQuestions: roundSize,
        activeLessonId: lessonId
    };

    // Initialize segments
    const segmentsContainer = quizContainer.querySelector('.quiz-progress-segments');
    if (segmentsContainer) {
        segmentsContainer.innerHTML = '';
        for (let i = 0; i < quizState.totalQuestions; i++) {
            const segment = document.createElement('div');
            segment.className = 'quiz-segment';
            segmentsContainer.appendChild(segment);
        }
    }

    quizContainer.style.display = 'block';
    updateQuizProgress();
    window.scrollTo({ top: 0, behavior: 'smooth' });
}

// ========================================
// READING PROGRESS TRACKER (RAF + GPU scaleX)
// ========================================

let cachedProgressBar = null;
let readingProgressRafPending = false;
let isActivelyScrolling = false;
let scrollIdleTimer = null;

function updateReadingProgress() {
    readingProgressRafPending = false;
    if (!cachedProgressBar) {
        cachedProgressBar = document.querySelector('.lesson-view.active .reading-progress-bar');
        if (!cachedProgressBar) return;
    }

    const docEl = document.documentElement;
    const maxScroll = docEl.scrollHeight - window.innerHeight;
    if (maxScroll <= 0) {
        cachedProgressBar.style.transform = 'scaleX(1)';
        return;
    }

    const ratio = Math.min(Math.max(window.scrollY / maxScroll, 0), 1);
    cachedProgressBar.style.transform = `scaleX(${ratio.toFixed(4)})`;
}

function scheduleReadingProgressUpdate() {
    isActivelyScrolling = true;
    if (scrollIdleTimer) clearTimeout(scrollIdleTimer);
    scrollIdleTimer = setTimeout(() => {
        isActivelyScrolling = false;
    }, 140);

    if (!readingProgressRafPending) {
        readingProgressRafPending = true;
        requestAnimationFrame(updateReadingProgress);
    }
}

// ========================================
// GAMIFICATION & CELEBRATION EFFECTS
// ========================================

function showXpBadge(eventOrElement, amount = 10) {
    const badge = document.createElement('div');
    badge.className = 'xp-float-badge';
    badge.textContent = `+${amount} XP ✨`;

    let x = window.innerWidth / 2;
    let y = window.innerHeight / 2;

    if (eventOrElement && eventOrElement.getBoundingClientRect) {
        const rect = eventOrElement.getBoundingClientRect();
        x = rect.left + rect.width / 2;
        y = rect.top;
    } else if (eventOrElement && eventOrElement.clientX) {
        x = eventOrElement.clientX;
        y = eventOrElement.clientY;
    }

    badge.style.left = `${x - 40}px`;
    badge.style.top = `${y - 20}px`;

    document.body.appendChild(badge);
    setTimeout(() => badge.remove(), 1250);
}

function launchCelebrationConfetti() {
    let canvas = document.getElementById('confetti-canvas');
    if (!canvas) {
        canvas = document.createElement('canvas');
        canvas.id = 'confetti-canvas';
        document.body.appendChild(canvas);
    }
    const ctx = canvas.getContext('2d');
    canvas.width = window.innerWidth;
    canvas.height = window.innerHeight;

    const pieces = [];
    const colors = ['#3B82F6', '#8B5CF6', '#EC4899', '#F59E0B', '#10B981', '#06B6D4'];

    for (let i = 0; i < 65; i++) {
        pieces.push({
            x: canvas.width * 0.5,
            y: canvas.height * 0.45,
            vx: (Math.random() - 0.5) * 16,
            vy: (Math.random() - 0.85) * 18,
            size: Math.random() * 8 + 5,
            color: colors[Math.floor(Math.random() * colors.length)],
            rotation: Math.random() * 360,
            rotSpeed: (Math.random() - 0.5) * 10,
            opacity: 1
        });
    }

    let animationFrame;
    function animate() {
        ctx.clearRect(0, 0, canvas.width, canvas.height);
        let alive = false;

        pieces.forEach(p => {
            p.x += p.vx;
            p.y += p.vy;
            p.vy += 0.4;
            p.vx *= 0.98;
            p.rotation += p.rotSpeed;
            p.opacity -= 0.012;

            if (p.opacity > 0) {
                alive = true;
                ctx.save();
                ctx.translate(p.x, p.y);
                ctx.rotate((p.rotation * Math.PI) / 180);
                ctx.fillStyle = p.color;
                ctx.globalAlpha = Math.max(p.opacity, 0);
                ctx.fillRect(-p.size / 2, -p.size / 2, p.size, p.size);
                ctx.restore();
            }
        });

        if (alive) {
            animationFrame = requestAnimationFrame(animate);
        } else {
            ctx.clearRect(0, 0, canvas.width, canvas.height);
            canvas.remove();
        }
    }
    animate();
}

function checkAnswer(btn) {
    const isCorrect = btn.dataset.isCorrect === 'true';
    if (btn.parentNode.classList.contains('answered')) return;
    
    btn.parentNode.classList.add('answered');
    const allBtns = btn.parentNode.querySelectorAll('.quiz-choice-btn');
    const quizContainer = document.getElementById(`quiz-${quizState.activeLessonId}`);
    const segments = quizContainer?.querySelectorAll('.quiz-segment');
    const currentSegment = segments ? segments[quizState.currentQuestion] : null;
    
    let correctAnswerText = '';
    allBtns.forEach(b => {
        if (b.dataset.isCorrect === 'true') {
            correctAnswerText = (b.textContent || '').trim();
        }
    });

    if (isCorrect) {
        btn.classList.add('correct');
        quizState.score++;
        showXpBadge(btn, 10);
        if (currentSegment) {
            currentSegment.classList.remove('active');
            currentSegment.classList.add('correct');
        }
    } else {
        btn.classList.add('incorrect');
        btn.classList.add('wrong');
        if (currentSegment) {
            currentSegment.classList.remove('active');
            currentSegment.classList.add('incorrect');
        }
        // Show correct answer
        allBtns.forEach(b => {
            if (b.dataset.isCorrect === 'true') b.classList.add('correct');
        });
    }

    // Clear inline feedback banner explaining the result
    const currentCardEl = btn.closest('.quiz-question-card');
    const advanceQuizStep = () => {
        if (!currentCardEl) return;
        const nextCard = currentCardEl.nextElementSibling;
        if (nextCard && nextCard.classList.contains('quiz-question-card') && nextCard.dataset.inRound === 'true') {
            currentCardEl.classList.remove('active');
            nextCard.classList.add('active');
            quizState.currentQuestion++;
            updateQuizProgress();
        } else {
            showQuizResults();
        }
    };

    if (!isCorrect && currentCardEl) {
        try {
            const qText = (currentCardEl.querySelector('.quiz-question-text')?.textContent || '').replace(/^❓\s*/, '').trim();
            const userText = (btn.textContent || '').trim();
            const saved = JSON.parse(localStorage.getItem('fl_review_mistakes') || '[]');
            const filtered = saved.filter(m => !(m.question === qText && m.correct === correctAnswerText));
            filtered.unshift({
                lessonId: quizState.activeLessonId || '',
                question: qText,
                correct: correctAnswerText,
                user: userText,
                ts: Date.now(),
            });
            localStorage.setItem('fl_review_mistakes', JSON.stringify(filtered.slice(0, 80)));
        } catch (_e) {}
    }

    if (currentCardEl) {
        const oldFb = currentCardEl.querySelector('.quiz-inline-feedback');
        if (oldFb) oldFb.remove();
        const uiLang = (document.documentElement.lang || 'uk').slice(0, 2).toLowerCase();
        const i18n = {
            ru: { ok: 'Отлично! Всё верно (+10 XP).', bad: 'Почти! Правильный вариант:', next: 'Понял, дальше →' },
            uk: { ok: 'Чудово! Усе вірно (+10 XP).', bad: 'Майже! Правильний варіант:', next: 'Зрозумів, далі →' },
            en: { ok: 'Great! Spot on (+10 XP).', bad: 'Almost! The right answer is:', next: 'Got it, next →' },
            fr: { ok: 'Bravo ! C’est exact (+10 XP).', bad: 'Presque ! La bonne réponse :', next: 'Compris, suivant →' },
        }[uiLang] || { ok: 'Чудово! (+10 XP)', bad: 'Майже! Правильний варіант:', next: 'Далі →' };

        const fb = document.createElement('div');
        fb.className = `quiz-inline-feedback ${isCorrect ? 'ok' : 'bad'}`;
        fb.setAttribute('role', 'status');
        const iconSvg = isCorrect
            ? '<svg width="18" height="18" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2.5" stroke-linecap="round" stroke-linejoin="round"><polyline points="20 6 9 17 4 12"></polyline></svg>'
            : '<svg width="18" height="18" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2.5" stroke-linecap="round" stroke-linejoin="round"><circle cx="12" cy="12" r="10"></circle><line x1="12" y1="8" x2="12" y2="12"></line><line x1="12" y1="16" x2="12.01" y2="16"></line></svg>';
        const msgWrap = document.createElement('div');
        msgWrap.className = 'quiz-fb-body';
        const msgSpan = document.createElement('span');
        msgSpan.textContent = isCorrect ? i18n.ok : `${i18n.bad} ${correctAnswerText}`;
        msgWrap.appendChild(msgSpan);
        fb.innerHTML = iconSvg;
        fb.appendChild(msgWrap);

        if (!isCorrect) {
            const nextBtn = document.createElement('button');
            nextBtn.type = 'button';
            nextBtn.className = 'quiz-next-btn';
            nextBtn.textContent = i18n.next;
            nextBtn.addEventListener('click', advanceQuizStep);
            fb.appendChild(nextBtn);
        }
        currentCardEl.appendChild(fb);
    }

    // Disable all buttons in this card
    allBtns.forEach(b => b.disabled = true);

    // Auto-advance only on correct answers; on mistakes let user click "Got it, next" without rushing
    if (isCorrect) {
        setTimeout(advanceQuizStep, 1100);
    }
}

function updateQuizProgress() {
    const quizContainer = document.getElementById(`quiz-${quizState.activeLessonId}`);
    if (!quizContainer) return;

    const counter = quizContainer.querySelector('.quiz-counter');
    const segments = quizContainer.querySelectorAll('.quiz-segment');
    
    // Update counter
    if (counter) {
        counter.textContent = `${quizState.currentQuestion + 1} / ${quizState.totalQuestions}`;
    }

    // Update segments active state
    segments.forEach((segment, idx) => {
        if (idx === quizState.currentQuestion) {
            segment.classList.add('active');
        } else if (idx > quizState.currentQuestion) {
            segment.classList.remove('active', 'correct', 'incorrect');
        }
    });
}

// ========================================
// HEADER STATS (STREAK & XP) & FRENCH TTS
// ========================================

function renderHeaderStats(streak, xp) {
    const streakEl = document.getElementById('headerStreakVal');
    const xpEl = document.getElementById('headerXpVal');

    if (streakEl && typeof streak === 'number') streakEl.textContent = streak;
    if (xpEl && typeof xp === 'number') xpEl.textContent = xp;
}

function loadHeaderStats() {
    if (isUserAuthenticated()) {
        // Server rendered authoritative initial stats; never leak them into guest localStorage
        return;
    }
    // Header stats are hidden for logged-out guests
}

function addXp(amount) {
    const streak = bumpGuestDailyStreak();
    let xp = parseInt(localStorage.getItem('userXP') || '0', 10);
    xp += amount;
    localStorage.setItem('userXP', String(xp));

    renderHeaderStats(streak, xp);
    const xpEl = document.getElementById('headerXpVal');
    if (xpEl) {
        xpEl.closest('.header-stat-pill')?.classList.add('pulse-stat');
        setTimeout(() => {
            xpEl.closest('.header-stat-pill')?.classList.remove('pulse-stat');
        }, 600);
    }
}

function cleanFrenchForSpeech(rawText) {
    if (!rawText) return '';
    return rawText
        .replace(/[\u{1F300}-\u{1FAFF}\u{2600}-\u{27BF}\u{1F1E6}-\u{1F1FF}]/gu, '')
        .replace(/\([^)]*\)/g, '')
        .replace(/\s*\/\s*/g, ', ')
        .replace(/\s+/g, ' ')
        .trim();
}

function getTtsRate() {
    try {
        return localStorage.getItem('fl_tts_rate') === 'slow' ? 0.72 : 0.95;
    } catch (_e) {
        return 0.95;
    }
}

function toggleTtsSpeed() {
    const next = getTtsRate() < 0.8 ? 'normal' : 'slow';
    try { localStorage.setItem('fl_tts_rate', next); } catch (_e) {}
    document.querySelectorAll('.vc-speed-toggle').forEach(btn => {
        btn.classList.toggle('is-slow', next === 'slow');
        btn.textContent = next === 'slow' ? '0.75×' : '1×';
    });
}

function pickBestFrenchVoice() {
    const voices = window.speechSynthesis.getVoices() || [];
    const preferredNames = ['Google français', 'Thomas', 'Amélie', 'Amelie', 'Audrey', 'Aurélie', 'Hortense'];
    for (const name of preferredNames) {
        const match = voices.find(v => v.name && v.name.toLowerCase().includes(name.toLowerCase()) && /^fr/i.test(v.lang));
        if (match) return match;
    }
    return (
        voices.find(v => /^fr[-_]BE/i.test(v.lang)) ||
        voices.find(v => /^fr[-_]FR/i.test(v.lang)) ||
        voices.find(v => /^fr/i.test(v.lang))
    );
}

function speakFrench(text, btnEl) {
    if (!('speechSynthesis' in window)) return;
    const phrase = cleanFrenchForSpeech(text);
    if (!phrase) return;

    window.speechSynthesis.cancel();
    const utterance = new SpeechSynthesisUtterance(phrase);
    utterance.lang = 'fr-FR';
    utterance.rate = getTtsRate();

    const frVoice = pickBestFrenchVoice();
    if (frVoice) {
        utterance.voice = frVoice;
        utterance.lang = frVoice.lang;
    }

    document.querySelectorAll('.flip-audio-btn.speaking, .vc-audio-btn.speaking').forEach(b => b.classList.remove('speaking'));
    if (btnEl) {
        btnEl.classList.add('speaking');
        utterance.onend = () => btnEl.classList.remove('speaking');
        utterance.onerror = () => btnEl.classList.remove('speaking');
    }
    window.speechSynthesis.speak(utterance);
}

function attachFlashcardAudioButtons() {
    if (typeof window === 'undefined') return;
    const SPEAKER_SVG = '<svg width="14" height="14" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2.2" stroke-linecap="round" stroke-linejoin="round"><polygon points="11 5 6 9 2 9 2 15 6 15 11 19 11 5"></polygon><path d="M15.54 8.46a5 5 0 0 1 0 7.07"></path></svg>';

    // 1. Flip cards
    document.querySelectorAll('.flip-card-back').forEach(back => {
        if (back.querySelector('.flip-audio-btn')) return;
        const strong = back.querySelector('strong');
        if (!strong) return;
        const raw = strong.textContent.trim();
        if (!raw || raw.startsWith('[')) return;

        const btn = document.createElement('button');
        btn.type = 'button';
        btn.className = 'flip-audio-btn';
        btn.title = 'Écouter la prononciation';
        btn.setAttribute('aria-label', `Écouter : ${raw}`);
        btn.innerHTML = SPEAKER_SVG;
        btn.addEventListener('click', (e) => {
            e.preventDefault();
            e.stopPropagation();
            speakFrench(raw, btn);
        });
        back.appendChild(btn);
    });

    // 2. Speed toggle + 1-click audio buttons inside .vc-card verb diagrams & first-5 lesson cards
    const isSlow = getTtsRate() < 0.8;
    document.querySelectorAll('.vc-card[data-verb-diagram], .vc-card[data-first5-card]').forEach(card => {
        const head = card.querySelector('.vc-head');
        if (head && !head.querySelector('.vc-speed-toggle')) {
            const sp = document.createElement('button');
            sp.type = 'button';
            sp.className = `vc-speed-toggle${isSlow ? ' is-slow' : ''}`;
            sp.title = 'Audio speed (1x / 0.75x)';
            sp.textContent = isSlow ? '0.75×' : '1×';
            sp.addEventListener('click', toggleTtsSpeed);
            head.appendChild(sp);
        }

        card.querySelectorAll('.vc-tile-audio[data-speak]').forEach(tile => {
            if (tile.querySelector('.vc-audio-btn')) return;
            const phrase = (tile.dataset.speak || '').trim();
            if (!phrase) return;
            const top = tile.querySelector('.vc-tile-top') || tile;
            const btn = document.createElement('button');
            btn.type = 'button';
            btn.className = 'vc-audio-btn';
            btn.title = `Écouter : ${phrase}`;
            btn.setAttribute('aria-label', `Écouter : ${phrase}`);
            btn.innerHTML = SPEAKER_SVG;
            btn.addEventListener('click', (e) => {
                e.preventDefault();
                e.stopPropagation();
                speakFrench(phrase, btn);
            });
            top.appendChild(btn);
            tile.style.cursor = 'pointer';
            tile.addEventListener('click', () => speakFrench(phrase, btn));
        });

        card.querySelectorAll('.vc-row, .vc-modal-row').forEach(row => {
            if (row.querySelector('.vc-audio-btn')) return;
            const pron = (row.querySelector('.vc-pron, .vc-modal-pron')?.textContent || '').split('/')[0].trim();
            const word = (row.querySelector('.vc-word, .vc-modal-word')?.textContent || '').trim();
            if (!word) return;
            const phrase = pron && !pron.includes('(') ? `${pron} ${word}`.replace(/’\s+/, '’') : word;
            const btn = document.createElement('button');
            btn.type = 'button';
            btn.className = 'vc-audio-btn';
            btn.title = `Écouter : ${phrase}`;
            btn.setAttribute('aria-label', `Écouter : ${phrase}`);
            btn.innerHTML = SPEAKER_SVG;
            btn.addEventListener('click', (e) => {
                e.preventDefault();
                speakFrench(phrase, btn);
            });
            const right = row.querySelector('.vc-row-right');
            if (right) {
                right.appendChild(btn);
            } else {
                row.appendChild(btn);
            }
        });
    });
}

function checkLessonWarmup(btn) {
    const wrap = btn.closest('.vc-warmup');
    if (!wrap) return;
    const isOk = btn.dataset.ok === '1';
    const msgEl = wrap.querySelector('.vc-wu-msg');
    const uiLang = (document.documentElement.lang || 'uk').slice(0, 2).toLowerCase();
    const i18n = {
        ru: { ok: 'Отлично! Вы уже схватываете на лету.', tryAgain: 'Почти! Попробуйте другой вариант — вы рядом.' },
        uk: { ok: 'Чудово! Ви вже схоплюєте на льоту.', tryAgain: 'Майже! Спробуйте інший варіант — ви поруч.' },
        en: { ok: 'Nice! You’re already picking it up fast.', tryAgain: 'Almost! Try another option — you’re right there.' },
        fr: { ok: 'Bravo ! Vous progressez déjà très vite.', tryAgain: 'Presque ! Essayez une autre réponse.' },
    }[uiLang] || { ok: 'Чудово!', tryAgain: 'Майже! Спробуйте ще.' };

    wrap.querySelectorAll('.vc-wu-btn').forEach(b => b.classList.remove('ok', 'try'));
    btn.classList.add(isOk ? 'ok' : 'try');
    if (msgEl) {
        msgEl.textContent = isOk ? i18n.ok : i18n.tryAgain;
        msgEl.className = `vc-wu-msg ${isOk ? 'ok' : 'try'}`;
    }
    if (isOk) {
        speakFrench(btn.textContent, btn);
    }
}

function showQuizResults() {
    const quizContainer = document.getElementById(`quiz-${quizState.activeLessonId}`);
    if (!quizContainer) return;

    const questionsContainer = quizContainer.querySelector('.quiz-questions');
    const resultsContainer = quizContainer.querySelector('.quiz-results');
    const scoreText = quizContainer.querySelector('.results-score');
    const progressBar = quizContainer.querySelector('.quiz-progress-bar');
    const victoryBadge = document.getElementById(`victoryBadge-${quizState.activeLessonId}`);
    const xpPillSpan = resultsContainer?.querySelector('.xp-reward-pill span');

    questionsContainer.style.display = 'none';
    resultsContainer.style.display = 'block';
    scoreText.textContent = `${quizState.score} / ${quizState.totalQuestions}`;
    if (progressBar) progressBar.style.width = '100%';

    const percent = quizState.totalQuestions > 0 ? Math.round((quizState.score / quizState.totalQuestions) * 100) : 100;
    
    // Dynamic localized badge based on result
    if (victoryBadge) {
        const uiLang = (document.documentElement.lang || 'uk').slice(0, 2).toLowerCase();
        const msgs = {
            ru: { p100: 'Блестяще (100%) — урок пройден!', p70: 'Отличный темп — урок засчитан!', low: 'Хороший шаг! Сложные вопросы сохранены для лёгкого повторения.' },
            uk: { p100: 'Блискуче (100%) — урок пройдено!', p70: 'Чудовий темп — урок зараховано!', low: 'Гарний крок! Складні питання збережено для легкого повторення.' },
            en: { p100: 'Brilliant (100%) — Lesson Completed!', p70: 'Great pace — Lesson Completed!', low: 'Nice step forward! Tricky items are saved for easy review.' },
            fr: { p100: 'Brillant (100%) — Leçon validée !', p70: 'Super rythme — Leçon validée !', low: 'Beau progrès ! Les points délicats sont gardés pour réviser en douceur.' },
        }[uiLang] || { p100: 'Блискуче (100%)', p70: 'Чудовий темп', low: 'Гарний крок!' };

        if (percent === 100) {
            victoryBadge.textContent = msgs.p100;
        } else if (percent >= 70) {
            victoryBadge.textContent = msgs.p70;
        } else {
            victoryBadge.textContent = msgs.low;
        }
    }

    // Gamification reward & automatic lesson completion
    const earnedXp = Math.max(quizState.score * 25, 25);
    if (xpPillSpan) {
        xpPillSpan.textContent = `⚡ +${earnedXp} XP`;
    }
    markLessonCompleted(quizState.activeLessonId);
    addXp(earnedXp);
    postProgressApi({
        action: 'quiz_complete',
        lesson_id: quizState.activeLessonId,
        score: quizState.score,
        total: quizState.totalQuestions,
        xp_earned: earnedXp,
    });

    if (quizState.score > 0) {
        launchCelebrationConfetti();
        showXpBadge(scoreText, earnedXp);
    }
}

// Global click delegation for interactive flip cards
document.addEventListener('click', (e) => {
    const flipCard = e.target.closest('.flip-card');
    if (flipCard) {
        flipCard.classList.toggle('is-flipped');
    }
});

// Scroll listener for reading progress bar (RAF-throttled, zero layout thrashing)
window.addEventListener('scroll', scheduleReadingProgressUpdate, { passive: true });


// ========================================
// FESTIVE SNOWFALL EFFECT (PRE-RENDERED SPRITES, ZERO SCROLL JANK)
// ========================================

let snowfallAnimId = null;
let snowfallFlakes = [];
let snowSpritesCache = null;

function buildSnowSprites() {
    if (snowSpritesCache) return snowSpritesCache;

    function makeDotSprite(color, glowColor) {
        const c = document.createElement('canvas');
        c.width = 24;
        c.height = 24;
        const g = c.getContext('2d');
        const grad = g.createRadialGradient(12, 12, 1, 12, 12, 10);
        grad.addColorStop(0, color);
        grad.addColorStop(0.45, color);
        grad.addColorStop(1, glowColor);
        g.fillStyle = grad;
        g.beginPath();
        g.arc(12, 12, 10, 0, Math.PI * 2);
        g.fill();
        return c;
    }

    function makeCrystalSprite(color) {
        const c = document.createElement('canvas');
        c.width = 32;
        c.height = 32;
        const g = c.getContext('2d');
        g.font = '20px sans-serif';
        g.textAlign = 'center';
        g.textBaseline = 'middle';
        g.fillStyle = color;
        g.fillText('❄', 16, 16);
        return c;
    }

    snowSpritesCache = {
        darkDot: makeDotSprite('rgba(255,255,255,0.95)', 'rgba(255,255,255,0)'),
        lightDot: makeDotSprite('rgba(96,165,250,0.9)', 'rgba(147,197,253,0)'),
        darkCrystal: makeCrystalSprite('#E0F2FE'),
        lightCrystal: makeCrystalSprite('#60A5FA'),
    };
    return snowSpritesCache;
}

function initFestiveSnowfall() {
    const snowToggle = document.getElementById('snowToggle');
    const stored = localStorage.getItem('snowfallEnabled');
    const enabled = stored === null ? true : stored === 'true';

    if (snowToggle) {
        snowToggle.checked = enabled;
        snowToggle.addEventListener('change', () => {
            const isOn = snowToggle.checked;
            localStorage.setItem('snowfallEnabled', String(isOn));
            if (isOn) {
                startSnowfall();
            } else {
                stopSnowfall();
            }
        });
    }

    if (enabled) {
        startSnowfall();
    }

    document.addEventListener('visibilitychange', () => {
        const currentlyEnabled = localStorage.getItem('snowfallEnabled') !== 'false';
        if (document.hidden) {
            if (snowfallAnimId) {
                cancelAnimationFrame(snowfallAnimId);
                snowfallAnimId = null;
            }
        } else if (currentlyEnabled && !snowfallAnimId) {
            startSnowfall();
        }
    });
}

function createSnowflake(width, height, randomY = false) {
    const isCrystal = Math.random() < 0.2;
    return {
        x: Math.random() * width,
        y: randomY ? Math.random() * height : -20 - Math.random() * 30,
        size: isCrystal ? Math.random() * 8 + 14 : Math.random() * 7 + 6,
        vy: Math.random() * 0.85 + 0.4,
        vx: (Math.random() - 0.5) * 0.35,
        swayAmp: Math.random() * 0.5 + 0.18,
        swaySpeed: Math.random() * 0.018 + 0.008,
        phase: Math.random() * Math.PI * 2,
        opacity: Math.random() * 0.4 + 0.42,
        isCrystal,
    };
}

function startSnowfall() {
    let canvas = document.getElementById('snowfall-canvas');
    if (!canvas) {
        canvas = document.createElement('canvas');
        canvas.id = 'snowfall-canvas';
        canvas.setAttribute('aria-hidden', 'true');
        document.body.appendChild(canvas);
    }
    canvas.classList.remove('snow-hidden');

    const ctx = canvas.getContext('2d');
    const sprites = buildSnowSprites();
    const resize = () => {
        canvas.width = window.innerWidth;
        canvas.height = window.innerHeight;
    };
    resize();

    if (!canvas.dataset.resizeBound) {
        window.addEventListener('resize', resize, { passive: true });
        canvas.dataset.resizeBound = 'true';
    }

    const targetCount = window.innerWidth < 640 ? 24 : 42;
    if (snowfallFlakes.length === 0) {
        for (let i = 0; i < targetCount; i++) {
            snowfallFlakes.push(createSnowflake(canvas.width, canvas.height, true));
        }
    }

    if (snowfallAnimId) {
        cancelAnimationFrame(snowfallAnimId);
    }

    let lastSnowTime = 0;
    function renderFrame(now) {
        snowfallAnimId = requestAnimationFrame(renderFrame);
        // Yield 100% of GPU compositor bandwidth while user is actively scrolling, and cap snow to ~30fps
        if (isActivelyScrolling || now - lastSnowTime < 32) {
            return;
        }
        lastSnowTime = now;

        ctx.clearRect(0, 0, canvas.width, canvas.height);
        const isDark = document.documentElement.getAttribute('data-theme') === 'dark';
        const dotSprite = isDark ? sprites.darkDot : sprites.lightDot;
        const crystalSprite = isDark ? sprites.darkCrystal : sprites.lightCrystal;

        for (let i = 0; i < snowfallFlakes.length; i++) {
            const f = snowfallFlakes[i];
            f.phase += f.swaySpeed;
            f.y += f.vy * 1.6;
            f.x += f.vx + Math.sin(f.phase) * f.swayAmp;

            if (f.y > canvas.height + 24) {
                Object.assign(f, createSnowflake(canvas.width, canvas.height, false));
            }
            if (f.x > canvas.width + 24) f.x = -24;
            if (f.x < -24) f.x = canvas.width + 24;

            ctx.globalAlpha = f.opacity;
            const sprite = f.isCrystal ? crystalSprite : dotSprite;
            ctx.drawImage(sprite, f.x - f.size * 0.5, f.y - f.size * 0.5, f.size, f.size);
        }
        ctx.globalAlpha = 1;
    }

    snowfallAnimId = requestAnimationFrame(renderFrame);
}

function stopSnowfall() {
    if (snowfallAnimId) {
        cancelAnimationFrame(snowfallAnimId);
        snowfallAnimId = null;
    }
    const canvas = document.getElementById('snowfall-canvas');
    if (canvas) {
        canvas.classList.add('snow-hidden');
        const ctx = canvas.getContext('2d');
        setTimeout(() => ctx?.clearRect(0, 0, canvas.width, canvas.height), 400);
    }
}

// ========================================
// SETTINGS DROPDOWN
// ========================================

function toggleSettings() {
    const dropdown = document.getElementById('settingsDropdown');
    if (!dropdown) return;
    dropdown.classList.toggle('open');
    // Close user menu if open
    document.getElementById('userMenuDropdown')?.classList.remove('open');
    document.querySelector('.user-profile')?.classList.remove('menu-open');
}

function toggleUserMenu() {
    const dropdown = document.getElementById('userMenuDropdown');
    if (!dropdown) return;
    const profile = document.querySelector('.user-profile');
    const isOpen = dropdown.classList.toggle('open');
    profile?.classList.toggle('menu-open', isOpen);
    // Close settings if open
    document.getElementById('settingsDropdown')?.classList.remove('open');
}

document.addEventListener('click', (e) => {
    const settingsWrapper = document.querySelector('.settings-wrapper');
    const settingsDropdown = document.getElementById('settingsDropdown');
    const userWrapper = document.querySelector('.user-profile-wrapper');
    const userDropdown = document.getElementById('userMenuDropdown');
    
    if (settingsWrapper && settingsDropdown && !settingsWrapper.contains(e.target)) {
        settingsDropdown.classList.remove('open');
    }
    
    if (userWrapper && userDropdown && !userWrapper.contains(e.target)) {
        userDropdown.classList.remove('open');
        document.querySelector('.user-profile')?.classList.remove('menu-open');
    }
});
