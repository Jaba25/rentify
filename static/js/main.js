// Rentify Georgia - Main JavaScript

document.addEventListener('DOMContentLoaded', function() {
    
    // Initialize tooltips
    var tooltipTriggerList = [].slice.call(document.querySelectorAll('[data-bs-toggle="tooltip"]'));
    var tooltipList = tooltipTriggerList.map(function (tooltipTriggerEl) {
        return new bootstrap.Tooltip(tooltipTriggerEl);
    });

    // Initialize popovers
    var popoverTriggerList = [].slice.call(document.querySelectorAll('[data-bs-toggle="popover"]'));
    var popoverList = popoverTriggerList.map(function (popoverTriggerEl) {
        return new bootstrap.Popover(popoverTriggerEl);
    });

    // Search functionality
    const searchForm = document.getElementById('search-form');
    if (searchForm) {
        searchForm.addEventListener('submit', function(e) {
            const searchInput = document.getElementById('search-input');
            if (searchInput && searchInput.value.trim() === '') {
                e.preventDefault();
                searchInput.focus();
                showAlert('Please enter a search term', 'warning');
            }
        });
    }

    // Image carousel for listings
    const imageInputs = document.querySelectorAll('input[type="file"][accept*="image"]');
    imageInputs.forEach(function(input) {
        input.addEventListener('change', function(e) {
            const files = e.target.files;
            const preview = document.getElementById('image-preview');
            
            if (preview && files.length > 0) {
                preview.innerHTML = '';
                Array.from(files).forEach(function(file, index) {
                    if (file.type.startsWith('image/')) {
                        const reader = new FileReader();
                        reader.onload = function(e) {
                            const imgContainer = document.createElement('div');
                            imgContainer.className = 'col-md-3 mb-3';
                            imgContainer.innerHTML = `
                                <div class="position-relative">
                                    <img src="${e.target.result}" class="img-fluid rounded" alt="Preview">
                                    <button type="button" class="btn btn-sm btn-danger position-absolute top-0 end-0 m-1" 
                                            onclick="removeImagePreview(this)">
                                        <i class="bi bi-x"></i>
                                    </button>
                                </div>
                            `;
                            preview.appendChild(imgContainer);
                        };
                        reader.readAsDataURL(file);
                    }
                });
            }
        });
    });

    // Booking form validation
    const bookingForm = document.getElementById('booking-form');
    if (bookingForm) {
        const startDateInput = document.getElementById('start-date');
        const endDateInput = document.getElementById('end-date');
        
        if (startDateInput && endDateInput) {
            // Set minimum date to today
            const today = new Date().toISOString().split('T')[0];
            startDateInput.min = today;
            endDateInput.min = today;
            
            startDateInput.addEventListener('change', function() {
                endDateInput.min = this.value;
                if (endDateInput.value && endDateInput.value < this.value) {
                    endDateInput.value = this.value;
                }
                calculateBookingTotal();
            });
            
            endDateInput.addEventListener('change', function() {
                calculateBookingTotal();
            });
        }
    }

    // Rating stars
    const ratingStars = document.querySelectorAll('.rating-star');
    ratingStars.forEach(function(star, index) {
        star.addEventListener('click', function() {
            const rating = index + 1;
            const ratingInput = document.getElementById('rating-input');
            if (ratingInput) {
                ratingInput.value = rating;
            }
            
            ratingStars.forEach(function(s, i) {
                if (i < rating) {
                    s.classList.add('text-warning');
                    s.classList.remove('text-muted');
                } else {
                    s.classList.add('text-muted');
                    s.classList.remove('text-warning');
                }
            });
        });
    });

    // Filter form auto-submit
    const filterInputs = document.querySelectorAll('.filter-input');
    filterInputs.forEach(function(input) {
        input.addEventListener('change', function() {
            const form = this.closest('form');
            if (form) {
                form.submit();
            }
        });
    });

    // Infinite scroll for listings
    let loading = false;
    const loadMoreBtn = document.getElementById('load-more');
    if (loadMoreBtn) {
        loadMoreBtn.addEventListener('click', function() {
            if (!loading) {
                loadMoreListings();
            }
        });
    }

    // Auto-hide alerts
    const alerts = document.querySelectorAll('.alert');
    alerts.forEach(function(alert) {
        if (!alert.classList.contains('alert-danger')) {
            setTimeout(function() {
                const bsAlert = new bootstrap.Alert(alert);
                bsAlert.close();
            }, 5000);
        }
    });
});

// Helper functions
function showAlert(message, type = 'info') {
    const alertContainer = document.getElementById('alert-container') || document.body;
    const alertDiv = document.createElement('div');
    alertDiv.className = `alert alert-${type} alert-dismissible fade show`;
    alertDiv.innerHTML = `
        ${message}
        <button type="button" class="btn-close" data-bs-dismiss="alert"></button>
    `;
    
    alertContainer.appendChild(alertDiv);
    
    // Auto-hide after 5 seconds
    setTimeout(function() {
        const bsAlert = new bootstrap.Alert(alertDiv);
        bsAlert.close();
    }, 5000);
}

function removeImagePreview(button) {
    const container = button.closest('.col-md-3');
    if (container) {
        container.remove();
    }
}

function calculateBookingTotal() {
    const startDate = document.getElementById('start-date');
    const endDate = document.getElementById('end-date');
    const dailyRate = parseFloat(document.getElementById('daily-rate')?.dataset.rate || 0);
    const totalElement = document.getElementById('booking-total');
    
    if (startDate && endDate && startDate.value && endDate.value && totalElement) {
        const start = new Date(startDate.value);
        const end = new Date(endDate.value);
        const days = Math.ceil((end - start) / (1000 * 60 * 60 * 24)) + 1;
        
        if (days > 0) {
            const subtotal = dailyRate * days;
            const serviceFee = subtotal * 0.05;
            const total = subtotal + serviceFee;
            
            document.getElementById('days-count').textContent = days;
            document.getElementById('subtotal').textContent = subtotal.toFixed(2);
            document.getElementById('service-fee').textContent = serviceFee.toFixed(2);
            document.getElementById('total-amount').textContent = total.toFixed(2);
        }
    }
}

function loadMoreListings() {
    loading = true;
    const loadMoreBtn = document.getElementById('load-more');
    const originalText = loadMoreBtn.textContent;
    
    loadMoreBtn.innerHTML = '<span class="loading"></span> Loading...';
    loadMoreBtn.disabled = true;
    
    // Simulate loading (replace with actual AJAX call)
    setTimeout(function() {
        loading = false;
        loadMoreBtn.textContent = originalText;
        loadMoreBtn.disabled = false;
    }, 1000);
}

// Form validation helpers
function validateEmail(email) {
    const re = /^[^\s@]+@[^\s@]+\.[^\s@]+$/;
    return re.test(email);
}

function validatePhone(phone) {
    const re = /^[\+]?[1-9][\d]{0,15}$/;
    return re.test(phone.replace(/\s/g, ''));
}

// Price formatting
function formatPrice(price) {
    return new Intl.NumberFormat('en-US', {
        style: 'currency',
        currency: 'GEL',
        minimumFractionDigits: 0,
        maximumFractionDigits: 2
    }).format(price);
}

// Date formatting
function formatDate(dateString) {
    const options = { year: 'numeric', month: 'long', day: 'numeric' };
    return new Date(dateString).toLocaleDateString('en-US', options);
}

// Copy to clipboard
function copyToClipboard(text) {
    navigator.clipboard.writeText(text).then(function() {
        showAlert('Copied to clipboard!', 'success');
    }).catch(function() {
        showAlert('Failed to copy to clipboard', 'danger');
    });
} 