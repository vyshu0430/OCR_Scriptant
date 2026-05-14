// --- Global Handlers ---
window.handleSidebarToggle = function () {
    const sidebar = document.getElementById('sidebar');
    const toggleBtn = document.getElementById('sidebar-toggle');
    const icon = document.getElementById('toggle-icon');

    const isHidden = sidebar.classList.toggle('sidebar-hidden');

    // Persist state
    localStorage.setItem('sidebar_hidden', isHidden);

    updateSidebarUI(isHidden, toggleBtn, icon);
}

window.logout = function () {
    localStorage.clear(); // Clear all user data
    window.location.href = '/';
}

window.openProfileModal = function () {
    const modal = document.getElementById('profile-modal');
    const userData = JSON.parse(localStorage.getItem('scriptant_user') || '{}');

    document.getElementById('edit-fullname').value = userData.name || "";
    document.getElementById('edit-email').value = userData.email || "";

    modal.classList.remove('hidden');
    // Hide the user menu when modal opens
    document.getElementById('user-menu').classList.add('hidden');
}

window.closeProfileModal = function () {
    document.getElementById('profile-modal').classList.add('hidden');
}

window.toggleUserMenu = function (event) {
    event.stopPropagation();
    const menu = document.getElementById('user-menu');
    menu.classList.toggle('hidden');
    menu.classList.toggle('animate-in');
    menu.classList.toggle('fade-in');
    menu.classList.toggle('zoom-in-95');
}

function updateSidebarUI(isHidden, toggleBtn, icon) {
    if (isHidden) {
        toggleBtn.title = "Open sidebar";
        icon.innerHTML = `
            <rect x="3" y="3" width="18" height="18" rx="2" stroke-dasharray="0" />
            <path d="M9 3v18" stroke-dasharray="4 2" opacity="0.5" />
            <path d="M12 9l3 3-3 3" stroke-linecap="round" stroke-linejoin="round" />
        `;
    } else {
        toggleBtn.title = "Close sidebar";
        icon.innerHTML = `
            <rect x="3" y="3" width="18" height="18" rx="2" />
            <path d="M9 3v18" />
        `;
    }
}

// Side-effect: Check initial state
document.addEventListener('DOMContentLoaded', () => {
    const sidebar = document.getElementById('sidebar');
    const toggleBtn = document.getElementById('sidebar-toggle');
    const icon = document.getElementById('toggle-icon');
    const isHidden = localStorage.getItem('sidebar_hidden') === 'true';

    if (isHidden) {
        sidebar.classList.add('sidebar-hidden');
        updateSidebarUI(true, toggleBtn, icon);
    }

    // CHECK AUTHENTICATION (Bypass for Guest Mode)
    const urlParams = new URLSearchParams(window.location.search);
    const isGuest = urlParams.get('mode') === 'guest';
    const isAuthenticated = localStorage.getItem('is_authenticated') === 'true';

    if (!isAuthenticated && !isGuest) {
        window.location.href = '/login';
    }

    // GUEST CREDIT TRACKING
    if (isGuest) {
        setupGuestUI();
    } else {
        personalizeUserUI();
    }
});

function setupGuestUI() {
    const today = new Date().toDateString();
    let guestData = JSON.parse(localStorage.getItem('guest_usage') || '{"date":"","count":0}');
    if (guestData.date !== today) guestData = { date: today, count: 0 };

    const creditsLeft = 3 - guestData.count;

    // Update Sidebar for Guest
    const sidebarProfile = document.querySelector('.mt-auto .flex.items-center.gap-3');
    if (sidebarProfile) {
        sidebarProfile.innerHTML = `
            <div class="w-8 h-8 rounded-full bg-slate-500/20 flex items-center justify-center text-[10px] font-bold text-slate-400 border border-slate-500/30">GS</div>
            <div class="flex flex-col overflow-hidden">
                <span class="text-xs font-bold text-white truncate">Guest User</span>
                <span class="text-[10px] text-indigo-400 font-bold uppercase tracking-widest">${creditsLeft} Credits Left</span>
            </div>
        `;
    }

    // Header initials
    const avatarHeader = document.querySelector('#user-menu-button .w-8.h-8');
    if (avatarHeader) avatarHeader.innerText = "GS";
}

async function personalizeUserUI() {
    let userDataStr = localStorage.getItem('scriptant_user');
    const token = localStorage.getItem('access_token');

    // If local data is missing but we have a token, try to fetch from server
    if (!userDataStr && token) {
        try {
            const res = await fetch(`/api/auth/me?token=${token}`);
            if (res.ok) {
                const data = await res.json();
                const userProfile = { name: data.full_name, email: data.email, credits: data.credits };
                localStorage.setItem('scriptant_user', JSON.stringify(userProfile));
                userDataStr = JSON.stringify(userProfile);
            }
        } catch (e) {
            console.warn("Could not sync profile from server:", e);
        }
    }

    if (userDataStr) {
        try {
            const userData = JSON.parse(userDataStr);

            let name = userData.name || "Enterprise User";
            const email = userData.email || "user@enterprise.com";
            const credits = userData.credits !== undefined ? userData.credits : "...";

            // Update Name and Plan/Credits
            const sidebarName = document.getElementById('sidebar-user-name');
            const sidebarPlan = document.getElementById('sidebar-user-plan');
            if (sidebarName) sidebarName.innerText = name;
            if (sidebarPlan) sidebarPlan.innerText = `${credits} Credits Left`;

            // Generate initials
            const nameParts = name.trim().split(/\s+/);
            let initials = "EU";
            if (nameParts.length > 1) {
                initials = (nameParts[0][0] + nameParts[1][0]).toUpperCase();
            } else if (nameParts.length === 1 && nameParts[0].length > 0) {
                initials = nameParts[0].substring(0, Math.min(2, nameParts[0].length)).toUpperCase();
            }

            // Update Avatars
            const avatarSidebar = document.getElementById('sidebar-avatar');
            const avatarHeader = document.getElementById('header-avatar');
            const avatarModal = document.getElementById('modal-avatar');
            if (avatarSidebar) avatarSidebar.innerText = initials;
            if (avatarHeader) avatarHeader.innerText = initials;
            if (avatarModal) avatarModal.innerText = initials;

            // Update Email Display
            const emailMenu = document.getElementById('menu-user-email');
            if (emailMenu) emailMenu.innerText = email;

            // Fetch history for this specific user
            renderHistory();

        } catch (e) {
            console.error("Scriptant Profile Error:", e);
        }
    }
}

// --- Constants & Config ---
const UI = {
    dropZone: document.getElementById('drop-zone'),
    fileInput: document.getElementById('file-input'),
    uploadOverlay: document.getElementById('upload-overlay'),
    loadingOverlay: document.getElementById('loading-overlay'),
    loadingText: document.getElementById('loading-text'),
    contentViewer: document.getElementById('content-viewer'),
    blocksContainer: document.getElementById('extracted-content-blocks'),
    sidebar: document.getElementById('sidebar'),
    pageList: document.getElementById('page-list'),
    toolbar: document.getElementById('toolbar'),
    statusIndicator: document.getElementById('status-indicator'),
    sourceContainer: document.getElementById('source-container'),
    sourcePane: document.getElementById('source-pane'),
    extractionPane: document.getElementById('extraction-pane'),
    layoutToggleBtn: document.getElementById('layout-toggle-btn'),
    sidebarToggle: document.getElementById('sidebar-toggle'),
    historyList: document.getElementById('history-list'),
    pageNavSection: document.getElementById('page-nav-section')
};

let currentData = null;
let showLayout = true;
let extractionHistory = [];

// --- Event Listeners ---
marked.setOptions({ breaks: true });

// Profile Form Listener
const profileForm = document.getElementById('profile-form');
if (profileForm) {
    profileForm.addEventListener('submit', async (e) => {
        e.preventDefault();
        const btn = document.getElementById('profile-save-text');
        const originalText = btn.innerText;
        const newName = document.getElementById('edit-fullname').value;
        const token = localStorage.getItem('access_token');

        btn.innerText = "Saving...";

        try {
            const response = await fetch(`/api/auth/profile?token=${token}`, {
                method: 'PUT',
                headers: { 'Content-Type': 'application/json' },
                body: JSON.stringify({ full_name: newName })
            });

            if (response.ok) {
                const userData = JSON.parse(localStorage.getItem('scriptant_user') || '{}');
                userData.name = newName;
                localStorage.setItem('scriptant_user', JSON.stringify(userData));

                personalizeUserUI();
                closeProfileModal();
                alert("Profile updated successfully!");
            } else {
                alert("Failed to update profile.");
            }
        } catch (err) {
            alert("Error connecting to server.");
        } finally {
            btn.innerText = originalText;
        }
    });
}

UI.dropZone.addEventListener('click', () => UI.fileInput.click());
UI.fileInput.addEventListener('change', handleFileSelect);

// Drag & Drop Visuals
UI.dropZone.addEventListener('dragover', (e) => {
    e.preventDefault();
    UI.dropZone.classList.add('border-accent/50', 'bg-glass/80');
});

UI.dropZone.addEventListener('dragleave', (e) => {
    e.preventDefault();
    UI.dropZone.classList.remove('border-accent/50', 'bg-glass/80');
});

UI.dropZone.addEventListener('drop', (e) => {
    e.preventDefault();
    UI.dropZone.classList.remove('border-accent/50', 'bg-glass/80');
    if (e.dataTransfer.files.length) handleUpload(e.dataTransfer.files[0]);
});

function handleFileSelect(e) {
    if (e.target.files.length) handleUpload(e.target.files[0]);
}

// --- Upload Logic ---
async function handleUpload(file) {
    // Transition UI
    UI.uploadOverlay.classList.add('opacity-0', 'pointer-events-none');
    UI.loadingOverlay.classList.remove('hidden');
    updateStatus('busy');

    // We'll save to history AFTER successful extraction
    // saveToHistory(file.name); 

    const loadingMessages = [
        "Analyzing document layout...",
        "Converitng format if needed...",
        "Identifying text regions...",
        "Extracting tables & structures...",
        "Recognizing mathematical formulas...",
        "Finalizing extraction..."
    ];
    let msgIdx = 0;
    const msgInterval = setInterval(() => {
        UI.loadingText.innerText = loadingMessages[msgIdx % loadingMessages.length];
        msgIdx++;
    }, 2000);

    const token = localStorage.getItem('access_token');
    const formData = new FormData();
    formData.append('file', file);

    try {
        const response = await fetch(`/extract${token ? `?token=${token}` : ''}`, {
            method: 'POST',
            body: formData
        });

        clearInterval(msgInterval);

        if (response.status === 403) {
            document.getElementById('limit-modal').classList.remove('hidden');
            updateStatus('ready');
            return;
        }

        if (!response.ok) throw new Error("Extraction Failed. Please try again.");

        const result = await response.json();
        if (result.status === 'success') {
            currentData = result.data;
            renderAll(currentData);

            // Update Guest Counter if in Guest mode
            if (!token) {
                let guestData = JSON.parse(localStorage.getItem('guest_usage') || '{"count":0}');
                guestData.count = (guestData.count || 0) + 1;
                localStorage.setItem('guest_usage', JSON.stringify(guestData));
                setupGuestUI(); // Refresh UI counter
            }

            saveToHistory(file.name, result);
        } else {
            throw new Error(result.error || "Unknown Extraction Error");
        }

    } catch (error) {
        clearInterval(msgInterval);
        console.error("Upload Error:", error);
        alert(`Error: ${error.message}`);
        resetApp();
    }
}

// --- Rendering Logic ---
function renderAll(data) {
    UI.loadingOverlay.classList.add('hidden');
    UI.contentViewer.classList.remove('opacity-0');
    UI.sidebar.classList.remove('-ml-72'); // Show sidebar
    UI.toolbar.classList.remove('opacity-0', 'translate-y-10');
    updateStatus('ready');

    // Populate Sidebar
    UI.pageList.innerHTML = '';
    data.forEach(page => {
        const btn = document.createElement('button');
        btn.className = `w-full text-left p-3 rounded-lg text-sm font-medium text-slate-400 hover:bg-white/10 hover:text-white transition-all group border border-transparent page-nav-btn`;
        btn.innerHTML = `
            <div class="flex items-center justify-between">
                <span>Page ${page.page}</span>
                <span class="text-[10px] bg-white/5 px-1.5 py-0.5 rounded text-slate-500">${page.blocks.length}</span>
            </div>
        `;
        btn.onclick = () => scrollToPage(page.page, btn);
        UI.pageList.appendChild(btn);
    });

    // Populate Sources and Blocks
    UI.sourceContainer.innerHTML = '';
    UI.blocksContainer.innerHTML = '';

    data.forEach(page => {
        // 1. Source Image (Left Pane)
        const pageContainer = document.createElement('div');
        pageContainer.id = `src-page-${page.page}`;
        pageContainer.className = "source-page-container animate-slide-up mb-8 relative group/src"; // Added relative
        pageContainer.innerHTML = `<img src="${page.image}" class="source-page-image rounded-lg shadow-xl" alt="Page ${page.page}">`;

        // --- Layout Overlay ---
        const overlayContainer = document.createElement('div');
        overlayContainer.className = `layout-overlay absolute inset-0 pointer-events-none transition-opacity duration-300 ${showLayout ? 'opacity-100' : 'opacity-0'}`;

        page.blocks.forEach(block => {
            const box = document.createElement('div');
            // Calculate percentage based positions
            const top = (block.bbox[1] / page.height) * 100;
            const left = (block.bbox[0] / page.width) * 100;
            const width = ((block.bbox[2] - block.bbox[0]) / page.width) * 100;
            const height = ((block.bbox[3] - block.bbox[1]) / page.height) * 100;

            box.className = `layout-box layout-box-${block.type}`;
            box.style.top = `${top}%`;
            box.style.left = `${left}%`;
            box.style.width = `${width}%`;
            box.style.height = `${height}%`;

            // Label for Figures/Tables
            let labelText = block.type;
            if (block.label) labelText = block.label;

            // Only show labels for structural elements or if it has a custom label
            if (block.type !== 'text' || block.label) {
                const label = document.createElement('div');
                label.className = "layout-label";
                label.innerText = labelText;
                box.appendChild(label);
            }

            overlayContainer.appendChild(box);
        });

        pageContainer.appendChild(overlayContainer);
        UI.sourceContainer.appendChild(pageContainer);

        /* 
        // 2. Page Divider (Right Pane)
        const divider = document.createElement('div');
        divider.id = `page-${page.page}`;
        divider.className = "flex items-center gap-4 py-8";
        divider.innerHTML = `
            <div class="h-px flex-1 bg-gradient-to-r from-transparent via-white/10 to-transparent"></div>
            <span class="text-xs font-mono text-slate-500 uppercase tracking-widest bg-void px-2 border border-white/5 rounded">Page ${page.page} Content</span>
            <div class="h-px flex-1 bg-gradient-to-r from-transparent via-white/10 to-transparent"></div>
        `;
        UI.blocksContainer.appendChild(divider);
        */

        // 3. Digital Twin Card (Right Pane)
        const pageCard = document.createElement('div');
        pageCard.id = `page-${page.page}`; // Anchor for scrolling
        const aspectRatio = (page.height / page.width) || 1.414;
        pageCard.className = "digital-page-card rounded-md mb-12 animate-slide-up shadow-2xl relative bg-white overflow-hidden mx-auto";
        pageCard.style.width = "100%";
        pageCard.style.paddingTop = `${aspectRatio * 100}%`;
        pageCard.style.animationDelay = "0.1s";

        // Inner container for absolute elements (using inset-0 to fill the padding-top box)
        const contentContainer = document.createElement('div');
        contentContainer.className = "absolute inset-0";
        pageCard.appendChild(contentContainer);

        page.blocks.forEach((block) => {
            const blockEl = document.createElement('div');
            // Calculate proportional position and size
            const top = (block.bbox[1] / page.height) * 100;
            const left = (block.bbox[0] / page.width) * 100;
            const width = ((block.bbox[2] - block.bbox[0]) / page.width) * 100;
            const height = ((block.bbox[3] - block.bbox[1]) / page.height) * 100;

            blockEl.style.top = `${top}%`;
            blockEl.style.left = `${left}%`;
            blockEl.style.width = `${width}%`;
            blockEl.style.height = `${height}%`;

            // Overrides for Vision-First (Handwriting)
            if (page.strategy === 'vision-first') {
                blockEl.style.display = 'flex';
                blockEl.style.alignItems = 'flex-start';
                blockEl.style.justifyContent = 'flex-start';
                blockEl.style.padding = '20px';
                blockEl.style.color = '#000'; // FIX: Was #fff (white on white)
                blockEl.style.fontSize = '1.2rem';
                blockEl.style.textAlign = 'left';
            }

            if (block.type === 'image') {
                blockEl.className = "absolute overflow-hidden flex items-center justify-center bg-slate-50 border border-slate-200 shadow-sm rounded-sm";
                blockEl.innerHTML = `<img src="${block.content}" class="max-w-full max-h-full object-contain" alt="Snipped Region">`;
            }

            if (block.type === 'combined_text' || block.type === 'text' || block.type === 'title' || block.type === 'list' || block.type === 'header' || block.type === 'footer') {
                // For Digital Twin, we want clean text without markdown symbols
                let cleanContent = block.content || '';
                cleanContent = cleanContent.replace(/\*\*/g, '').replace(/### /g, ''); // Strip markdown

                // UNIFORM CALIBRATION:
                let fontSize = block.size ? (block.size * 0.12) : 1.3;
                let extraClasses = 'document-block';
                if (block.is_header) {
                    extraClasses += ' bg-slate-200/80 px-1 rounded-sm border-b border-slate-300';
                    fontSize = Math.max(fontSize, 1.4);
                }
                if (block.bold) extraClasses += ' font-bold';

                blockEl.className = extraClasses + " text-black";
                blockEl.style.fontSize = `${fontSize}cqw`;
                blockEl.style.fontWeight = block.bold ? '700' : '400';
                // Add a visual grid effect for segregation
                blockEl.style.border = "1px solid rgba(0,0,0,0.08)";
                blockEl.style.backgroundColor = "rgba(255,255,255,0.5)";

                // Use line-height 1.1 for tight layouts. Use pre-wrap to prevent horizontal clipping.
                blockEl.innerHTML = `<div style="width:100%; height:100%; display:flex; align-items:center; justify-content:center; margin:0; padding:2px; color:#000000 !important; visibility:visible !important; opacity:1 !important; line-height: 1.0; word-break: break-all; white-space: pre-wrap; text-align: center;">${block.content || ''}</div>`;

            } else if (block.type === 'table') {
                blockEl.className = "absolute document-block overflow-hidden";
                blockEl.innerHTML = `
                    <div class="w-full h-full border border-emerald-500/20 bg-emerald-50/10 rounded overflow-auto p-1 custom-scrollbar">
                        <div class="modern-table-container origin-top-left scale-[0.85]">${block.html}</div>
                    </div>
                `;
            } else if (block.type === 'equation') {
                blockEl.className = "absolute document-block overflow-visible";
                blockEl.innerHTML = `
                    <div class="w-full h-full flex items-center justify-center bg-transparent border-0">
                        <div class="math-block scale-110 text-black overflow-visible">
                            $$${block.latex || block.content}$$
                        </div>
                    </div>
                `;
            } else if (block.type === 'figure') {
                blockEl.className = "absolute document-block overflow-hidden";
                blockEl.innerHTML = `
                    <div class="w-full h-full rounded border border-indigo-500/20 bg-indigo-50/5 overflow-hidden group/fig relative">
                        <img src="${block.image}" class="w-full h-full object-contain mix-blend-multiply" alt="Extracted Figure">
                        <div class="absolute bottom-1 right-1 bg-indigo-600/80 text-[0.4cqw] text-white px-1 rounded opacity-0 group-hover/fig:opacity-100 transition-opacity">
                            Figure
                        </div>
                    </div>
                `;
            }

            contentContainer.appendChild(blockEl);
        });

        UI.blocksContainer.appendChild(pageCard);
    });

    renderMathInElement(UI.blocksContainer, {
        delimiters: [
            { left: '$$', right: '$$', display: true },
            { left: '$', right: '$', display: false }
        ],
        throwOnError: false
    });

    // Update Sidebar Navigation Section
    UI.pageNavSection.classList.remove('hidden');
}

// --- History Persistence (Secure Postgres) ---
async function saveToHistory(filename, extractionData = null) {
    const token = localStorage.getItem('access_token');
    if (!token) return;

    const entry = {
        filename: filename,
        date: new Date().toLocaleDateString(),
        time: new Date().toLocaleTimeString([], { hour: '2-digit', minute: '2-digit' }),
        data: extractionData
    };

    try {
        const response = await fetch(`/api/history?token=${token}`, {
            method: 'POST',
            headers: { 'Content-Type': 'application/json' },
            body: JSON.stringify(entry)
        });

        if (response.ok) {
            renderHistory();
        } else {
            console.error("Save History Failed:", response.status, await response.text());
        }
    } catch (e) {
        console.error("Failed to save history to server:", e);
    }
}

async function renderHistory() {
    if (!UI.historyList) return;
    const token = localStorage.getItem('access_token');
    if (!token) return;

    try {
        const res = await fetch(`/api/history?token=${token}`);
        if (res.ok) {
            extractionHistory = await res.json();

            if (extractionHistory.length === 0) {
                UI.historyList.innerHTML = `<div class="px-3 py-2 text-xs text-slate-500 italic">No recent history</div>`;
                return;
            }

            // Map history items with click handler to load data and a delete button
            UI.historyList.innerHTML = extractionHistory.map((item, idx) => `
                <div class="group flex items-center gap-3 px-3 py-2.5 rounded-lg hover:bg-white/5 cursor-pointer text-slate-300 hover:text-white transition-all overflow-hidden border border-transparent hover:border-white/5 relative">
                    <div onclick="viewPastExtraction(${idx})" class="flex items-center gap-3 flex-1 min-w-0">
                        <svg class="w-4 h-4 text-slate-500 group-hover:text-indigo-400 shrink-0" fill="none" viewBox="0 0 24 24" stroke="currentColor"><path stroke-linecap="round" stroke-linejoin="round" stroke-width="2" d="M9 12h6m-6 4h6m2 5H7a2 2 0 01-2-2V5a2 2 0 012-2h5.586a1 1 0 01.707.293l5.414 5.414a1 1 0 01.293.707V19a2 2 0 01-2 2z"></path></svg>
                        <div class="flex-1 truncate">
                            <p class="text-[13px] truncate font-medium">${item.filename}</p>
                            <p class="text-[10px] text-slate-500 uppercase tracking-tighter">${item.date} • ${item.time}</p>
                        </div>
                    </div>
                    <button onclick="deleteHistoryItem(${item.id}, event)" class="p-1.5 rounded-md text-slate-600 hover:text-red-400 hover:bg-red-500/10 opacity-0 group-hover:opacity-100 transition-all" title="Delete record">
                        <svg class="w-3.5 h-3.5" fill="none" viewBox="0 0 24 24" stroke="currentColor"><path stroke-linecap="round" stroke-linejoin="round" stroke-width="2" d="M19 7l-.867 12.142A2 2 0 0116.138 21H7.862a2 2 0 01-1.995-1.858L5 7m5 4v6m4-6v6m1-10V4a1 1 0 00-1-1h-4a1 1 0 00-1 1v3M4 7h16"></path></svg>
                    </button>
                </div>
            `).join('');
        }
    } catch (e) {
        console.error("Failed to render history:", e);
    }
}

// Function to view a past extraction from the history list
window.viewPastExtraction = function (index) {
    const item = extractionHistory[index];
    if (item && item.data && item.data.data) {
        // Switch to busy status briefly to show transition
        updateStatus('busy');

        // Hide upload and show content
        UI.uploadOverlay.classList.add('opacity-0', 'pointer-events-none');
        UI.loadingOverlay.classList.add('hidden');

        currentData = item.data.data;
        renderAll(currentData);

        // Return to ready status
        setTimeout(() => updateStatus('ready'), 500);
    } else {
        alert("This record was processed before the history update and doesn't have saved extraction data. Please upload the document again to save its results to your history.");
    }
}

// Function to delete a specific history item
window.deleteHistoryItem = async function (id, event) {
    if (event) {
        event.stopPropagation(); // Avoid triggering viewPastExtraction
        // Prevent rapid double-clicks from throwing "Not Found" errors
        if (event.currentTarget.disabled) return;
        event.currentTarget.disabled = true;
        event.currentTarget.style.opacity = '0.5';
    }

    // Removed confirmation pop-up per user request for instant deletion
    // if (!confirm("Are you sure you want to delete this extraction record?")) return;

    const token = localStorage.getItem('access_token');
    if (!token) return;

    try {
        const response = await fetch(`/api/history/${id}?token=${token}`, {
            method: 'DELETE'
        });

        // If it's 200 OK or 404 Not Found (already deleted by a fast double-click), it's a success
        if (response.ok || response.status === 404) {
            renderHistory(); // Refresh the list
        } else {
            alert("Failed to delete record.");
            if (event) event.currentTarget.disabled = false; // Re-enable if legit failure
        }
    } catch (err) {
        console.error("Delete Error:", err);
        if (event) event.currentTarget.disabled = false;
    }
}

// --- Navigation ---
function scrollToPage(pageNum, btn) {
    const divider = document.getElementById(`page-${pageNum}`);
    const srcPage = document.getElementById(`src-page-${pageNum}`);

    if (divider) divider.scrollIntoView({ behavior: 'smooth', block: 'start' });
    if (srcPage) srcPage.scrollIntoView({ behavior: 'smooth', block: 'start' });

    // Update active state
    document.querySelectorAll('.page-nav-btn').forEach(b => {
        b.classList.remove('bg-white/10', 'text-white', 'border-indigo-500');
        b.classList.add('border-transparent');
    });
    btn.classList.add('bg-white/10', 'text-white', 'border-indigo-500');
    btn.classList.remove('border-transparent');
}

// --- Utils ---
function updateStatus(state) {
    if (state === 'busy') {
        UI.statusIndicator.innerHTML = `
            <span class="animate-spin h-3 w-3 rounded-full border-2 border-indigo-500 border-t-transparent"></span>
            <span class="text-indigo-400 text-xs font-mono">PROCESSING</span>
        `;
    } else {
        UI.statusIndicator.innerHTML = `
            <span class="relative flex h-2 w-2">
              <span class="animate-ping absolute inline-flex h-full w-full rounded-full bg-green-400 opacity-75"></span>
              <span class="relative inline-flex rounded-full h-2 w-2 bg-green-500"></span>
            </span>
            <span class="text-slate-400 text-xs font-mono">READY</span>
        `;
    }
}

function resetApp() {
    UI.contentViewer.classList.add('opacity-0');
    UI.toolbar.classList.add('opacity-0', 'translate-y-10');

    // Hide page navigation in sidebar
    UI.pageNavSection.classList.add('hidden');

    setTimeout(() => {
        UI.uploadOverlay.classList.remove('opacity-0', 'pointer-events-none');
        UI.loadingOverlay.classList.add('hidden');
        UI.blocksContainer.innerHTML = '';
        UI.sourceContainer.innerHTML = '';
        UI.pageList.innerHTML = '';
        currentData = null;
        updateStatus('ready');
    }, 500);
}

function copyAll() {
    if (!currentData) return;
    const text = currentData.map(p => p.blocks.map(b => b.content).join('\n\n')).join('\n\n---\n\n');
    navigator.clipboard.writeText(text).then(() => alert("All content copied to clipboard!"));
}

function toggleLayout() {
    showLayout = !showLayout;
    // Update Toggle Button Visuals
    if (showLayout) {
        UI.layoutToggleBtn.classList.add('text-indigo-400');
        UI.layoutToggleBtn.classList.remove('text-slate-500');
    } else {
        UI.layoutToggleBtn.classList.remove('text-indigo-400');
        UI.layoutToggleBtn.classList.add('text-slate-500');
    }

    // Update Overlays
    document.querySelectorAll('.layout-overlay').forEach(el => {
        if (showLayout) el.classList.remove('opacity-0');
        else el.classList.add('opacity-0');
    });
}
