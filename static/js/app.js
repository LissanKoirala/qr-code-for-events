// QR Code Scanner and Event Management
let html5QrCode;
let scannerActive = false;
let isProcessingScan = false; // Flag to prevent multiple scans during freeze period
let allParticipants = []; // Store all participants for filtering

// Initialize
document.addEventListener('DOMContentLoaded', function() {
    initializeScanner();
    loadStats();
    loadParticipants();
    
    // Refresh stats every 5 seconds
    setInterval(loadStats, 5000);
    setInterval(loadParticipants, 10000);
    
    // Event listeners
    document.getElementById('start-scanner').addEventListener('click', startScanner);
    document.getElementById('stop-scanner').addEventListener('click', stopScanner);
    document.getElementById('refresh-list').addEventListener('click', loadParticipants);
    document.getElementById('search-participants').addEventListener('input', filterParticipants);
});

function initializeScanner() {
    html5QrCode = new Html5Qrcode("qr-reader");
}

async function startScanner() {
    if (scannerActive) return;
    
    try {
        const config = {
            fps: 10,
            qrbox: { width: 250, height: 250 },
            aspectRatio: 1.0
        };
        
        await html5QrCode.start(
            { facingMode: "environment" },
            config,
            onScanSuccess,
            onScanError
        );
        
        scannerActive = true;
        document.getElementById('start-scanner').style.display = 'none';
        document.getElementById('stop-scanner').style.display = 'inline-block';
        
        // Reset status display
        resetStatusDisplay();
    } catch (err) {
        console.error("Error starting scanner:", err);
        alert("Error starting camera. Please ensure you've granted camera permissions.");
    }
}

function stopScanner() {
    if (!scannerActive) return;
    
    html5QrCode.stop().then(() => {
        scannerActive = false;
        document.getElementById('start-scanner').style.display = 'inline-block';
        document.getElementById('stop-scanner').style.display = 'none';
        resetStatusDisplay();
    }).catch(err => {
        console.error("Error stopping scanner:", err);
    });
}

function onScanSuccess(decodedText, decodedResult) {
    // Prevent processing if already processing a scan
    if (isProcessingScan) {
        return;
    }
    
    // Process the scanned QR code
    processQRCode(decodedText);
}

function onScanError(errorMessage) {
    // Ignore scanning errors - they're normal during scanning
}

async function processQRCode(qrData) {
    // Set processing flag to prevent multiple scans
    isProcessingScan = true;
    
    // Stop scanner temporarily to freeze the view
    let wasActive = scannerActive;
    if (scannerActive) {
        try {
            await html5QrCode.stop();
            scannerActive = false;
        } catch (err) {
            console.error('Error stopping scanner:', err);
        }
    }
    
    try {
        const response = await fetch('/api/scan', {
            method: 'POST',
            headers: {
                'Content-Type': 'application/json',
            },
            body: JSON.stringify({ qr_data: qrData })
        });
        
        const result = await response.json();
        displayScanResult(result);
        
        // Refresh stats and list
        loadStats();
        setTimeout(loadParticipants, 500);
        
        // Wait 2 seconds before resuming scanning
        await new Promise(resolve => setTimeout(resolve, 2000));
        
    } catch (error) {
        console.error('Error processing QR code:', error);
        displayScanResult({
            success: false,
            message: 'Error processing QR code',
            status: 'error',
            color: 'red'
        });
        
        // Wait 2 seconds even on error
        await new Promise(resolve => setTimeout(resolve, 2000));
    } finally {
        // Resume scanning after freeze period
        if (wasActive) {
            try {
                await startScanner();
            } catch (err) {
                console.error('Error restarting scanner:', err);
                scannerActive = false;
            }
        }
        
        // Reset processing flag
        isProcessingScan = false;
    }
}

function displayScanResult(result) {
    const statusIndicator = document.getElementById('status-indicator');
    const statusMessage = document.getElementById('status-message');
    const participantInfo = document.getElementById('participant-info');
    
    // Remove all color classes
    statusIndicator.className = 'status-indicator';
    
    // Set color based on result
    const color = result.color || (result.success ? 'green' : 'red');
    statusIndicator.classList.add(color);
    
    // Set icon
    if (color === 'green') {
        statusIndicator.textContent = '✓';
    } else if (color === 'red') {
        statusIndicator.textContent = '✗';
    } else if (color === 'yellow') {
        statusIndicator.textContent = '⚠';
    } else {
        statusIndicator.textContent = '○';
    }
    
    // Set message
    statusMessage.textContent = result.message || 'Scan result';
    
    // Set participant info
    if (result.participant) {
        participantInfo.innerHTML = `
            <div><strong>Name:</strong> ${result.participant.name}</div>
            <div><strong>Email:</strong> ${result.participant.email}</div>
            ${result.participant.check_in_time ? `<div><strong>Check-in Time:</strong> ${new Date(result.participant.check_in_time).toLocaleString()}</div>` : ''}
        `;
    } else {
        participantInfo.innerHTML = '';
    }
    
    // Play sound effect (optional)
    playSound(color);
}

function resetStatusDisplay() {
    const statusIndicator = document.getElementById('status-indicator');
    const statusMessage = document.getElementById('status-message');
    const participantInfo = document.getElementById('participant-info');
    
    statusIndicator.className = 'status-indicator gray';
    statusIndicator.textContent = '○';
    statusMessage.textContent = 'Ready to scan...';
    participantInfo.innerHTML = '';
}

function playSound(color) {
    // Create audio context for beep sounds
    const audioContext = new (window.AudioContext || window.webkitAudioContext)();
    const oscillator = audioContext.createOscillator();
    const gainNode = audioContext.createGain();
    
    oscillator.connect(gainNode);
    gainNode.connect(audioContext.destination);
    
    if (color === 'green') {
        oscillator.frequency.value = 800; // Higher pitch for success
        gainNode.gain.value = 0.3;
        oscillator.start();
        oscillator.stop(audioContext.currentTime + 0.1);
    } else if (color === 'red') {
        oscillator.frequency.value = 400; // Lower pitch for error
        gainNode.gain.value = 0.3;
        oscillator.start();
        oscillator.stop(audioContext.currentTime + 0.2);
    } else if (color === 'yellow') {
        oscillator.frequency.value = 600; // Medium pitch for warning
        gainNode.gain.value = 0.3;
        oscillator.start();
        oscillator.stop(audioContext.currentTime + 0.15);
    }
}

async function loadStats() {
    try {
        const response = await fetch('/api/stats');
        const data = await response.json();
        
        if (data.success) {
            document.getElementById('total-participants').textContent = data.total;
            document.getElementById('checked-in-count').textContent = data.checked_in;
            document.getElementById('not-checked-in-count').textContent = data.not_checked_in;
            document.getElementById('check-in-percentage').textContent = `${data.percentage}%`;
        }
    } catch (error) {
        console.error('Error loading stats:', error);
    }
}

async function loadParticipants() {
    try {
        const response = await fetch('/api/participants');
        const data = await response.json();
        
        if (data.success) {
            allParticipants = data.participants; // Store all participants
            filterParticipants(); // Display with current filter
        }
    } catch (error) {
        console.error('Error loading participants:', error);
        document.getElementById('participants-list').innerHTML = 
            '<div class="empty-state">Error loading participants</div>';
    }
}

function filterParticipants() {
    const searchTerm = document.getElementById('search-participants').value.toLowerCase().trim();
    
    let filteredParticipants = allParticipants;
    
    if (searchTerm) {
        filteredParticipants = allParticipants.filter(participant => {
            const name = participant.name.toLowerCase();
            const email = participant.email.toLowerCase();
            return name.includes(searchTerm) || email.includes(searchTerm);
        });
    }
    
    displayParticipants(filteredParticipants, searchTerm);
}

function displayParticipants(participants, searchTerm = '') {
    const listContainer = document.getElementById('participants-list');
    
    if (participants.length === 0) {
        if (searchTerm) {
            listContainer.innerHTML = `<div class="empty-state">No participants found matching "${searchTerm}"</div>`;
        } else {
            listContainer.innerHTML = '<div class="empty-state">No participants found</div>';
        }
        return;
    }
    
    listContainer.innerHTML = participants.map(participant => {
        // Highlight matching text if searching
        let displayName = participant.name;
        let displayEmail = participant.email;
        
        if (searchTerm) {
            const regex = new RegExp(`(${searchTerm})`, 'gi');
            displayName = displayName.replace(regex, '<mark>$1</mark>');
            displayEmail = displayEmail.replace(regex, '<mark>$1</mark>');
        }
        
        return `
        <div class="participant-item ${participant.checked_in ? 'checked-in' : ''}">
            <div>
                <div class="participant-name">${displayName}</div>
                <div class="participant-email">${displayEmail}</div>
            </div>
            <div class="participant-status">
                <span class="status-badge ${participant.checked_in ? 'checked-in' : 'not-checked-in'}">
                    ${participant.checked_in ? '✓ Checked In' : '○ Not Checked In'}
                </span>
                ${participant.check_in_time ? 
                    `<div style="font-size: 0.85em; color: #6b7280; margin-left: 10px;">
                        ${new Date(participant.check_in_time).toLocaleString()}
                    </div>` : ''
                }
            </div>
        </div>
    `;
    }).join('');
}

