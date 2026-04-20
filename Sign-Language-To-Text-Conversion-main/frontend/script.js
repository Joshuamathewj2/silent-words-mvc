document.addEventListener('DOMContentLoaded', () => {
    const pages = {
        loading: document.getElementById('loading-page'),
        login: document.getElementById('login-page'),
        signup: document.getElementById('signup-page'),
        dashboard: document.getElementById('dashboard-page')
    };

    const navLinks = {
        toSignup: document.getElementById('to-signup'),
        toLogin: document.getElementById('to-login'),
        loginForm: document.getElementById('login-form'),
        signupForm: document.getElementById('signup-form'),
        openCamera: document.getElementById('open-camera-btn')
    };

    function showPage(pageId) {
        Object.values(pages).forEach(page => page.classList.remove('active'));
        pages[pageId].classList.add('active');
    }

    // 1. Loading sequence
    setTimeout(() => {
        showPage('login');
    }, 3000); // 3 seconds including bar animation

    // 2. Navigation
    navLinks.toSignup.addEventListener('click', (e) => {
        e.preventDefault();
        showPage('signup');
    });

    navLinks.toLogin.addEventListener('click', (e) => {
        e.preventDefault();
        showPage('login');
    });

    // 3. Form Submissions
    navLinks.loginForm.addEventListener('submit', (e) => {
        e.preventDefault();
        // Simulate login
        showPage('dashboard');
    });

    navLinks.signupForm.addEventListener('submit', (e) => {
        e.preventDefault();
        // Simulate signup
        showPage('dashboard');
    });

    // 4. Action interactions
    navLinks.openCamera.addEventListener('click', () => {
        const btn = navLinks.openCamera;
        btn.textContent = 'Initializing...';
        btn.style.opacity = '0.7';
        btn.disabled = true;

        // Trigger the backend via bridge
        fetch('http://localhost:5000/start_camera', { 
            method: 'POST',
            mode: 'cors'
        })
        .then(response => {
            if (response.ok) {
                btn.textContent = 'Camera Active';
                btn.classList.replace('btn-primary', 'btn-success');
                
                document.querySelector('.camera-preview-mock').innerHTML = `
                    <div style="color: var(--accent-primary); font-size: 1.5rem; font-weight: 600;">BACKEND INITIALIZED</div>
                    <div style="color: var(--text-muted)">Tracking symbols in external window...</div>
                `;
            } else {
                throw new Error('Server responded with error');
            }
        })
        .catch(error => {
            console.error('Error:', error);
            alert('Bridge Connection Failed: Ensure you ran the script via "python Application.py".');
            btn.disabled = false;
            btn.textContent = 'Open Camera';
            btn.style.opacity = '1';
        });
    });

    // Dashboard navigation highlight
    document.querySelectorAll('.nav-item').forEach(item => {
        item.addEventListener('click', () => {
            document.querySelectorAll('.nav-item').forEach(i => i.classList.remove('active'));
            item.classList.add('active');
        });
    });
});
