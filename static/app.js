// Modal functions
function openModal(type) {
    document.getElementById(type + 'Modal').style.display = 'block';
}

function closeModal(type) {
    document.getElementById(type + 'Modal').style.display = 'none';
}

// Close modal when clicking outside
window.onclick = function(event) {
    if (event.target.classList.contains('modal')) {
        event.target.style.display = 'none';
    }
}

// Tone selector functionality
document.querySelectorAll('.tone-selector').forEach(selector => {
    selector.querySelectorAll('.tone-btn').forEach(btn => {
        btn.addEventListener('click', function(e) {
            e.preventDefault();
            selector.querySelectorAll('.tone-btn').forEach(b => b.classList.remove('active'));
            this.classList.add('active');
        });
    });
});

// Get selected tone
function getSelectedTone(formId) {
    const form = document.getElementById(formId);
    const activeBtn = form.querySelector('.tone-btn.active');
    return activeBtn ? activeBtn.dataset.tone : 'professional';
}

// Compose Email
document.getElementById('composeForm').addEventListener('submit', async function(e) {
    e.preventDefault();
    
    const submitBtn = this.querySelector('.btn');
    const loading = document.getElementById('composeLoading');
    const result = document.getElementById('composeResult');
    
    submitBtn.disabled = true;
    loading.style.display = 'block';
    result.style.display = 'none';
    
    const data = {
        subject: document.getElementById('composeSubject').value,
        recipient: document.getElementById('composeRecipient').value,
        key_points: document.getElementById('composeKeyPoints').value,
        tone: getSelectedTone('composeForm')
    };
    
    try {
        const response = await fetch('/api/compose', {
            method: 'POST',
            headers: {
                'Content-Type': 'application/json'
            },
            body: JSON.stringify(data)
        });
        
        const responseData = await response.json();
        
        if (responseData.success) {
            result.textContent = responseData.email;
            result.style.display = 'block';
        } else {
            result.textContent = 'Error generating email. Please try again.';
            result.style.display = 'block';
        }
    } catch (error) {
        result.textContent = 'Error: ' + error.message;
        result.style.display = 'block';
    }
    
    loading.style.display = 'none';
    submitBtn.disabled = false;
});

// Reply to Email
document.getElementById('replyForm').addEventListener('submit', async function(e) {
    e.preventDefault();
    
    const submitBtn = this.querySelector('.btn');
    const loading = document.getElementById('replyLoading');
    const result = document.getElementById('replyResult');
    
    submitBtn.disabled = true;
    loading.style.display = 'block';
    result.style.display = 'none';
    
    const data = {
        original_email: document.getElementById('replyOriginal').value,
        reply_points: document.getElementById('replyPoints').value,
        tone: getSelectedTone('replyForm')
    };
    
    try {
        const response = await fetch('/api/reply', {
            method: 'POST',
            headers: {
                'Content-Type': 'application/json'
            },
            body: JSON.stringify(data)
        });
        
        const responseData = await response.json();
        
        if (responseData.success) {
            result.textContent = responseData.reply;
            result.style.display = 'block';
        } else {
            result.textContent = 'Error generating reply. Please try again.';
            result.style.display = 'block';
        }
    } catch (error) {
        result.textContent = 'Error: ' + error.message;
        result.style.display = 'block';
    }
    
    loading.style.display = 'none';
    submitBtn.disabled = false;
});

// Summarize Email
document.getElementById('summarizeForm').addEventListener('submit', async function(e) {
    e.preventDefault();
    
    const submitBtn = this.querySelector('.btn');
    const loading = document.getElementById('summarizeLoading');
    const result = document.getElementById('summarizeResult');
    
    submitBtn.disabled = true;
    loading.style.display = 'block';
    result.style.display = 'none';
    
    const data = {
        email_content: document.getElementById('summarizeContent').value
    };
    
    try {
        const response = await fetch('/api/summarize', {
            method: 'POST',
            headers: {
                'Content-Type': 'application/json'
            },
            body: JSON.stringify(data)
        });
        
        const responseData = await response.json();
        
        if (responseData.success) {
            result.textContent = responseData.summary;
            result.style.display = 'block';
        } else {
            result.textContent = 'Error summarizing email. Please try again.';
            result.style.display = 'block';
        }
    } catch (error) {
        result.textContent = 'Error: ' + error.message;
        result.style.display = 'block';
    }
    
    loading.style.display = 'none';
    submitBtn.disabled = false;
});

// Classify Email
document.getElementById('classifyForm').addEventListener('submit', async function(e) {
    e.preventDefault();
    
    const submitBtn = this.querySelector('.btn');
    const loading = document.getElementById('classifyLoading');
    const result = document.getElementById('classifyResult');
    
    submitBtn.disabled = true;
    loading.style.display = 'block';
    result.style.display = 'none';
    
    const data = {
        email_content: document.getElementById('classifyContent').value
    };
    
    try {
        const response = await fetch('/api/classify', {
            method: 'POST',
            headers: {
                'Content-Type': 'application/json'
            },
            body: JSON.stringify(data)
        });
        
        const responseData = await response.json();
        
        if (responseData.success) {
            result.textContent = responseData.classification;
            result.style.display = 'block';
        } else {
            result.textContent = 'Error classifying email. Please try again.';
            result.style.display = 'block';
        }
    } catch (error) {
        result.textContent = 'Error: ' + error.message;
        result.style.display = 'block';
    }
    
    loading.style.display = 'none';
    submitBtn.disabled = false;
});

// Improve Email
document.getElementById('improveForm').addEventListener('submit', async function(e) {
    e.preventDefault();
    
    const submitBtn = this.querySelector('.btn');
    const loading = document.getElementById('improveLoading');
    const result = document.getElementById('improveResult');
    
    submitBtn.disabled = true;
    loading.style.display = 'block';
    result.style.display = 'none';
    
    const data = {
        email_draft: document.getElementById('improveDraft').value
    };
    
    try {
        const response = await fetch('/api/improve', {
            method: 'POST',
            headers: {
                'Content-Type': 'application/json'
            },
            body: JSON.stringify(data)
        });
        
        const responseData = await response.json();
        
        if (responseData.success) {
            result.textContent = responseData.improved;
            result.style.display = 'block';
        } else {
            result.textContent = 'Error improving email. Please try again.';
            result.style.display = 'block';
        }
    } catch (error) {
        result.textContent = 'Error: ' + error.message;
        result.style.display = 'block';
    }
    
    loading.style.display = 'none';
    submitBtn.disabled = false;
});

// Extract Action Items
document.getElementById('actionsForm').addEventListener('submit', async function(e) {
    e.preventDefault();
    
    const submitBtn = this.querySelector('.btn');
    const loading = document.getElementById('actionsLoading');
    const result = document.getElementById('actionsResult');
    
    submitBtn.disabled = true;
    loading.style.display = 'block';
    result.style.display = 'none';
    
    const data = {
        email_content: document.getElementById('actionsContent').value
    };
    
    try {
        const response = await fetch('/api/extract-actions', {
            method: 'POST',
            headers: {
                'Content-Type': 'application/json'
            },
            body: JSON.stringify(data)
        });
        
        const responseData = await response.json();
        
        if (responseData.success) {
            result.textContent = responseData.action_items;
            result.style.display = 'block';
        } else {
            result.textContent = 'Error extracting action items. Please try again.';
            result.style.display = 'block';
        }
    } catch (error) {
        result.textContent = 'Error: ' + error.message;
        result.style.display = 'block';
    }
    
    loading.style.display = 'none';
    submitBtn.disabled = false;
});