/* SubZero Pro - Core Logic with SQLite Data, Multi-Currency, Tracker & Suggestion Form */

const i18n = {
    en: {
        heroTitle: "SHATTER<br>SUBSCRIPTIONS",
        heroSub: "Break free from monthly traps. Access a database of million-dollar alternatives tailored for professionals.",
        searchPlaceholder: "Search a subscription (e.g. Photoshop)...",
        appsTracked: "APPS TRACKED",
        potentialSavings: "AVG. SAVINGS",
        all: "ALL",
        design: "DESIGN",
        video: "VIDEO",
        productivity: "PRODUCTIVITY",
        music: "MUSIC",
        entertainment: "ENTERTAINMENT",
        ai: "AI",
        communication: "COMMUNICATION",
        cloud: "CLOUD",
        security: "SECURITY",
        development: "DEVELOPMENT",
        education: "EDUCATION",
        gaming: "GAMING",
        reading: "READING",
        writing: "WRITING",
        finance: "FINANCE",
        hosting: "HOSTING",
        email: "EMAIL",
        utilities: "UTILITIES",
        bestAlts: "RECOMMENDED ALTERNATIVES",
        potentialSavingsTitle: "POTENTIAL SAVINGS HORIZON",
        year1: "1 YEAR",
        year3: "3 YEARS",
        year5: "5 YEARS",
        btnDetails: "RUN CALCULATION",
        hideDetails: "HIDE DATA",
        free: "FREE",
        onetime: "ONE-TIME",
        perMonth: "/ MONTH",
        switchMsg: "Switch to {app} and keep {currency}{amount} in your pocket over 5 years!",
        githubBtn: "CONTRIBUTE",
        footerText: "Can't find an app? Submit a PR to",
        footerStatus: "SYSTEM ONLINE",
        errorLoad: "DATABASE ERROR. RETRY INITIATION.",
        myTracker: "MY SUBSCRIPTION PANOPTICON",
        monthlyBleed: "MONTHLY BLEED",
        yearlyRecovery: "5-YEAR RECOVERY",
        suggestBtn: "SUGGEST",
        suggestTitle: "CONTRIBUTE TO DATABASE",
        labelApp: "SUBSCRIPTION NAME",
        labelAlt: "ALTERNATIVE RECOMMENDATION",
        labelWhy: "WHY IS IT BETTER?",
        btnSubmit: "GENERATE GITHUB ISSUE"
    },
    tr: {
        heroTitle: "ABONELİKLERİ<br>PARÇALA",
        heroSub: "Aylık tuzaklardan kurtulun. Profesyoneller için hazırlanmış milyon dolarlık alternatifler veritabanına erişin.",
        searchPlaceholder: "Bir abonelik arayın (örn. Photoshop)...",
        appsTracked: "TAKİP EDİLEN UYGULAMA",
        potentialSavings: "ORTALAMA TASARRUF",
        all: "TÜMÜ",
        design: "TASARIM",
        video: "VİDEO",
        productivity: "ÜRETKENLİK",
        music: "MÜZİK",
        entertainment: "EĞLENCE",
        ai: "YAPAY ZEKA",
        communication: "İLETİŞİM",
        cloud: "BULUT",
        security: "GÜVENLİK",
        development: "GELİŞTİRME",
        education: "EĞİTİM",
        gaming: "OYUN",
        reading: "OKUMA",
        writing: "YAZMA",
        finance: "FİNANS",
        hosting: "BARINDIRMA",
        email: "E-POSTA",
        utilities: "ARAÇLAR",
        bestAlts: "ÖNERİLEN ALTERNATİFLER",
        potentialSavingsTitle: "POTANSİYEL TASARRUF UFKU",
        year1: "1 YIL",
        year3: "3 YIL",
        year5: "5 YIL",
        btnDetails: "HESAPLA",
        hideDetails: "GİZLE",
        free: "ÜCRETSİZ",
        onetime: "TEK SEFER",
        perMonth: "/ AY",
        switchMsg: "{app}'a geçin ve 5 yılda {currency}{amount} cebinizde kalsın!",
        githubBtn: "KATKIDA BULUN",
        footerText: "Bir uygulama bulamadınız mı? PR gönderin",
        footerStatus: "SİSTEM ÇEVRİMİÇİ",
        errorLoad: "VERİTABANI HATASI. YENİDEN DENEYİN.",
        myTracker: "ABONELİK TAKİP PANELİM",
        monthlyBleed: "AYLIK KAYIP",
        yearlyRecovery: "5 YILLIK TASARRUF",
        suggestBtn: "ÖNER",
        suggestTitle: "VERİTABANINA KATKIDA BULUN",
        labelApp: "ABONELİK ADI",
        labelAlt: "ALTERNATİF ÖNERİSİ",
        labelWhy: "NEDEN DAHA İYİ?",
        btnSubmit: "GITHUB ISSUE OLUŞTUR"
    }
};

const currencySymbols = {
    USD: "$",
    TRY: "₺"
};

document.addEventListener('DOMContentLoaded', () => {
    // Selectors
    const searchInput = document.getElementById('searchInput');
    const categoryFilters = document.getElementById('categoryFilters');
    const subscriptionGrid = document.getElementById('subscriptionGrid');
    const cardTemplate = document.getElementById('cardTemplate');
    const appCountEl = document.getElementById('appCount');
    const savingsEl = document.querySelector('.glow-text');
    
    // Tracker Elements
    const trackerDashboard = document.getElementById('trackerDashboard');
    const monthlyBleedValue = document.getElementById('monthlyBleedValue');
    const yearlyRecoveryValue = document.getElementById('yearlyRecoveryValue');
    const trackedItemsList = document.getElementById('trackedItemsList');
    const clearTrackerBtn = document.getElementById('clearTracker');

    // Modal Elements
    const suggestModal = document.getElementById('suggestModal');
    const openSuggestBtn = document.getElementById('openSuggestModal');
    const closeSuggestBtn = document.getElementById('closeSuggestModal');
    const submitSuggestBtn = document.getElementById('submitSuggestion');

    let allSubscriptions = [];
    let trackedIds = JSON.parse(localStorage.getItem('subzero_tracked')) || [];
    let activeCategory = 'all';
    let currentLang = 'en';
    let currentCurrency = 'USD';

    // 1. UI Handling
    function applyUIUpdates() {
        document.querySelectorAll('[data-i18n]').forEach(el => {
            const key = el.getAttribute('data-i18n');
            if (i18n[currentLang][key]) el.innerHTML = i18n[currentLang][key];
        });
        document.querySelectorAll('[data-i18n-placeholder]').forEach(el => {
            const key = el.getAttribute('data-i18n-placeholder');
            if (i18n[currentLang][key]) el.placeholder = i18n[currentLang][key];
        });

        calculateStats();
        updateTrackerDashboard();
        initFilters();
        filterAndRender();
    }

    function calculateStats() {
        if (allSubscriptions.length === 0) return;
        appCountEl.textContent = allSubscriptions.length;
        let totalSaving = 0;
        allSubscriptions.forEach(sub => {
            if (sub.alternatives && sub.alternatives.length > 0) {
                const subCost = sub.subscriptionCost.amount[currentCurrency];
                const bestAltCost = sub.alternatives[0].cost[currentCurrency];
                totalSaving += (subCost * 12 - bestAltCost);
            }
        });
        savingsEl.textContent = `${currencySymbols[currentCurrency]}${Math.round(totalSaving / allSubscriptions.length)}`;
    }

    // 2. Tracker Logic
    function updateTrackerDashboard() {
        if (trackedIds.length === 0) {
            trackerDashboard.style.display = 'none';
            return;
        }

        trackerDashboard.style.display = 'block';
        let totalMonthly = 0;
        let totalRecovery = 0;
        trackedItemsList.innerHTML = '';

        trackedIds.forEach(id => {
            const sub = allSubscriptions.find(s => s.id === id);
            if (sub) {
                totalMonthly += sub.subscriptionCost.amount[currentCurrency];
                const recovery = (sub.subscriptionCost.amount[currentCurrency] * 12 * 5) - (sub.alternatives[0] ? sub.alternatives[0].cost[currentCurrency] : 0);
                totalRecovery += recovery;

                const badge = document.createElement('span');
                badge.className = 'tracked-badge';
                badge.textContent = sub.name;
                trackedItemsList.appendChild(badge);
            }
        });

        const symbol = currencySymbols[currentCurrency];
        monthlyBleedValue.textContent = `${symbol}${totalMonthly.toFixed(2)}`;
        yearlyRecoveryValue.textContent = `${symbol}${Math.round(totalRecovery)}`;
        localStorage.setItem('subzero_tracked', JSON.stringify(trackedIds));
    }

    function toggleTrack(id) {
        const index = trackedIds.indexOf(id);
        if (index === -1) {
            trackedIds.push(id);
            trackerDashboard.classList.add('pulse-green');
            setTimeout(() => trackerDashboard.classList.remove('pulse-green'), 600);
        } else {
            trackedIds.splice(index, 1);
        }
        
        updateTrackerDashboard();
        const card = document.querySelector(`.subscription-card[data-id="${id}"]`);
        if (card) {
            const btn = card.querySelector('.btn-track');
            btn.classList.toggle('active', trackedIds.includes(id));
        }
    }

    if(clearTrackerBtn) {
        clearTrackerBtn.addEventListener('click', () => {
            trackedIds = [];
            updateTrackerDashboard();
            filterAndRender();
        });
    }

    // 3. Modal Logic
    if(openSuggestBtn) openSuggestBtn.addEventListener('click', () => suggestModal.style.display = 'flex');
    if(closeSuggestBtn) closeSuggestBtn.addEventListener('click', () => suggestModal.style.display = 'none');
    window.addEventListener('click', (e) => { if (e.target === suggestModal) suggestModal.style.display = 'none'; });

    if(submitSuggestBtn) {
        submitSuggestBtn.addEventListener('click', () => {
            const app = document.getElementById('suggestApp').value;
            const alt = document.getElementById('suggestAlt').value;
            const why = document.getElementById('suggestWhy').value;

            if (!app || !alt) {
                alert(currentLang === 'tr' ? 'Lütfen uygulama ve alternatif adını girin.' : 'Please enter app and alternative name.');
                return;
            }

            const title = encodeURIComponent(`[SUGGESTION] ${app}`);
            const body = encodeURIComponent(`**Subscription:** ${app}\n**Alternative:** ${alt}\n**Why:** ${why}\n\n*Sent via SubZero Web*`);
            const githubUrl = `https://github.com/ensisdev/SubZero/issues/new?title=${title}&body=${body}`;
            
            window.open(githubUrl, '_blank');
            suggestModal.style.display = 'none';
        });
    }

    // 4. Lang & Currency Events
    document.querySelectorAll('.lang-btn').forEach(btn => {
        btn.addEventListener('click', (e) => {
            document.querySelectorAll('.lang-btn').forEach(b => b.classList.remove('active'));
            e.target.classList.add('active');
            currentLang = e.target.dataset.lang;
            applyUIUpdates();
        });
    });

    document.querySelectorAll('.curr-btn').forEach(btn => {
        btn.addEventListener('click', (e) => {
            document.querySelectorAll('.curr-btn').forEach(b => b.classList.remove('active'));
            e.target.classList.add('active');
            currentCurrency = e.target.dataset.curr;
            applyUIUpdates();
        });
    });

    // 5. Fetch & Render
    async function fetchData() {
        try {
            const response = await fetch('data.json');
            if (!response.ok) throw new Error('Network response was not ok');
            allSubscriptions = await response.json();
            applyUIUpdates();
        } catch (error) {
            console.error('Fetch error:', error);
            subscriptionGrid.innerHTML = `<div class="loading cyber-glitch">${i18n[currentLang].errorLoad}</div>`;
        }
    }

    function initFilters() {
        const categories = ['all', ...new Set(allSubscriptions.map(sub => sub.category.toLowerCase()))];
        categoryFilters.innerHTML = '';
        categories.forEach(cat => {
            const btn = document.createElement('button');
            btn.className = `filter-btn ${cat === activeCategory ? 'active' : ''}`;
            btn.textContent = i18n[currentLang][cat] || cat.toUpperCase();
            btn.addEventListener('click', () => {
                activeCategory = cat;
                applyUIUpdates(); // Re-render everything to maintain consistency
            });
            categoryFilters.appendChild(btn);
        });
    }

    function filterAndRender() {
        const term = searchInput.value.toLowerCase();
        const filtered = allSubscriptions.filter(sub => {
            const matchesSearch = sub.name.toLowerCase().includes(term) || sub.category.toLowerCase().includes(term);
            const matchesCat = activeCategory === 'all' || sub.category.toLowerCase() === activeCategory;
            return matchesSearch && matchesCat;
        });
        renderCards(filtered);
    }

    searchInput.addEventListener('input', filterAndRender);

    function renderCards(data) {
        subscriptionGrid.innerHTML = '';
        data.forEach((sub, index) => {
            const clone = cardTemplate.content.cloneNode(true);
            const card = clone.querySelector('.subscription-card');
            card.dataset.id = sub.id;
            
            // Staggered entrance animation
            card.style.animationDelay = `${index * 0.05}s`;
            
            card.querySelector('.app-name').textContent = sub.name;
            card.querySelector('.app-category').textContent = sub.category;
            
            const subAmt = sub.subscriptionCost.amount[currentCurrency];
            card.querySelector('.cost-amount').textContent = `${currencySymbols[currentCurrency]}${subAmt}`;
            card.querySelector('.cost-period').textContent = i18n[currentLang].perMonth;

            const altList = card.querySelector('.alternatives-list');
            sub.alternatives.forEach(alt => {
                const li = document.createElement('li');
                li.className = 'alt-item';
                const cost = alt.cost[currentCurrency] === 0 ? i18n[currentLang].free : `${currencySymbols[currentCurrency]}${alt.cost[currentCurrency]}`;
                li.innerHTML = `<div class="alt-info"><a href="${alt.link}" target="_blank" class="alt-name">${alt.name}</a><span class="alt-type cyber-badge" style="border-color: var(--neon-green); color: var(--neon-green)">${i18n[currentLang][alt.type] || alt.type}</span></div><span class="alt-cost">${cost}</span>`;
                altList.appendChild(li);
            });

            const expandBtn = card.querySelector('.btn-expand');
            expandBtn.addEventListener('click', () => {
                card.classList.toggle('expanded');
                expandBtn.textContent = card.classList.contains('expanded') ? i18n[currentLang].hideDetails : i18n[currentLang].btnDetails;
                if (card.classList.contains('expanded')) updateSavings(card, sub);
            });

            const trackBtn = card.querySelector('.btn-track');
            if (trackedIds.includes(sub.id)) trackBtn.classList.add('active');
            trackBtn.addEventListener('click', (e) => {
                e.stopPropagation();
                toggleTrack(sub.id);
            });

            subscriptionGrid.appendChild(card);
        });
    }

    function updateSavings(card, sub) {
        const subCost = sub.subscriptionCost.amount[currentCurrency];
        const bestAltCost = sub.alternatives[0] ? sub.alternatives[0].cost[currentCurrency] : 0;
        const symbol = currencySymbols[currentCurrency];
        const calculate = (y) => Math.round((subCost * 12 * y) - bestAltCost);
        
        card.querySelector('.year-1').textContent = `${symbol}${calculate(1)}`;
        card.querySelector('.year-3').textContent = `${symbol}${calculate(3)}`;
        card.querySelector('.year-5').textContent = `${symbol}${calculate(5)}`;
        
        const altName = sub.alternatives[0] ? sub.alternatives[0].name : 'Alternative';
        card.querySelector('.savings-message').textContent = i18n[currentLang].switchMsg.replace('{app}', altName).replace('{currency}', symbol).replace('{amount}', calculate(5));
    }

    fetchData();
});
