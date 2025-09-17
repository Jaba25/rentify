// Booking Calendar with Availability Checking
class BookingCalendar {
    constructor(listingId, options = {}) {
        this.listingId = listingId;
        this.bookedDates = [];
        this.selectedStartDate = null;
        this.selectedEndDate = null;
        this.currentDate = new Date();
        this.options = {
            minDays: options.minDays || 1,
            maxDays: options.maxDays || 30,
            dailyRate: options.dailyRate || 0,
            securityDeposit: options.securityDeposit || 0,
            deliveryFee: options.deliveryFee || 0,
            ...options
        };
        
        this.init();
    }
    
    async init() {
        await this.loadBookedDates();
        this.setupCalendar();
        this.setupEventListeners();
    }
    
    async loadBookedDates() {
        try {
            const response = await fetch(`/bookings/api/availability/${this.listingId}/`);
            const data = await response.json();
            this.bookedDates = data.booked_dates || [];
            console.log('Loaded booked dates:', this.bookedDates);
        } catch (error) {
            console.error('Error loading booked dates:', error);
            this.bookedDates = [];
        }
    }
    
    setupCalendar() {
        const calendarContainer = document.getElementById('booking-calendar');
        if (!calendarContainer) return;
        
        // Create calendar HTML
        calendarContainer.innerHTML = `
            <div class="calendar-header mb-3">
                <h6>${this.getTranslation('Select dates')}</h6>
                <div class="d-flex gap-2 mb-2">
                    <button type="button" class="btn btn-sm btn-outline-secondary" id="prev-month">
                        <i class="bi bi-chevron-left"></i>
                    </button>
                    <span id="current-month" class="flex-grow-1 text-center fw-bold"></span>
                    <button type="button" class="btn btn-sm btn-outline-secondary" id="next-month">
                        <i class="bi bi-chevron-right"></i>
                    </button>
                </div>
            </div>
            <div id="calendar-grid" class="calendar-grid"></div>
            <div class="calendar-legend mt-2">
                <small class="text-muted">
                    <span class="badge bg-light text-dark me-2">●</span> ${this.getTranslation('Available')}
                    <span class="badge bg-danger me-2">●</span> ${this.getTranslation('Booked')}
                    <span class="badge bg-primary me-2">●</span> ${this.getTranslation('Selected')}
                </small>
            </div>
        `;
        
        this.currentDate = new Date();
        this.renderCalendar();
    }
    
    renderCalendar() {
        const monthNames = [
            'January', 'February', 'March', 'April', 'May', 'June',
            'July', 'August', 'September', 'October', 'November', 'December'
        ];
        
        const currentMonthElement = document.getElementById('current-month');
        const calendarGrid = document.getElementById('calendar-grid');
        
        if (!currentMonthElement || !calendarGrid) return;
        
        currentMonthElement.textContent = `${monthNames[this.currentDate.getMonth()]} ${this.currentDate.getFullYear()}`;
        
        // Clear previous calendar
        calendarGrid.innerHTML = '';
        
        // Create calendar grid
        const firstDay = new Date(this.currentDate.getFullYear(), this.currentDate.getMonth(), 1);
        const lastDay = new Date(this.currentDate.getFullYear(), this.currentDate.getMonth() + 1, 0);
        const startDate = new Date(firstDay);
        startDate.setDate(startDate.getDate() - firstDay.getDay());
        
        // Create day headers
        const dayHeaders = ['Sun', 'Mon', 'Tue', 'Wed', 'Thu', 'Fri', 'Sat'];
        dayHeaders.forEach(day => {
            const dayHeader = document.createElement('div');
            dayHeader.className = 'calendar-day-header text-center fw-bold';
            dayHeader.textContent = day;
            calendarGrid.appendChild(dayHeader);
        });
        
        // Create calendar days
        const today = new Date();
        today.setHours(0, 0, 0, 0);
        
        for (let i = 0; i < 42; i++) {
            const currentDay = new Date(startDate);
            currentDay.setDate(startDate.getDate() + i);
            
            const dayElement = document.createElement('div');
            dayElement.className = 'calendar-day text-center';
            dayElement.textContent = currentDay.getDate();
            dayElement.dataset.date = currentDay.toISOString().split('T')[0];
            
            // Add classes based on status
            if (currentDay.getMonth() !== this.currentDate.getMonth()) {
                dayElement.classList.add('other-month');
            } else if (currentDay < today) {
                dayElement.classList.add('past-date');
                dayElement.title = this.getTranslation('Past date');
            } else if (this.isDateBooked(currentDay)) {
                dayElement.classList.add('booked-date');
                dayElement.title = this.getTranslation('This date is booked');
                // Make booked dates unclickable
                dayElement.style.cursor = 'not-allowed';
            } else {
                dayElement.classList.add('available-date');
                dayElement.title = this.getTranslation('Available');
                dayElement.style.cursor = 'pointer';
                dayElement.addEventListener('click', () => this.selectDate(currentDay));
            }
            
            // Highlight selected dates
            if (this.isDateSelected(currentDay)) {
                dayElement.classList.add('selected-date');
            }
            
            calendarGrid.appendChild(dayElement);
        }
    }
    
    isDateBooked(date) {
        const dateString = date.toISOString().split('T')[0];
        return this.bookedDates.includes(dateString);
    }
    
    isDateSelected(date) {
        const dateString = date.toISOString().split('T')[0];
        if (!this.selectedStartDate) return false;
        
        const startString = this.selectedStartDate.toISOString().split('T')[0];
        if (!this.selectedEndDate) {
            return dateString === startString;
        }
        
        const endString = this.selectedEndDate.toISOString().split('T')[0];
        return dateString >= startString && dateString <= endString;
    }
    
    selectDate(date) {
        // Don't allow selection of booked dates
        if (this.isDateBooked(date)) {
            return;
        }
        
        // Don't allow selection of past dates
        const today = new Date();
        today.setHours(0, 0, 0, 0);
        if (date < today) {
            return;
        }
        
        if (!this.selectedStartDate || (this.selectedStartDate && this.selectedEndDate)) {
            // Start new selection
            this.selectedStartDate = new Date(date);
            this.selectedEndDate = null;
        } else if (date >= this.selectedStartDate) {
            // Check if there are any booked dates between start and end
            if (this.hasBookedDatesBetween(this.selectedStartDate, date)) {
                // Reset selection if there are booked dates in between
                this.selectedStartDate = new Date(date);
                this.selectedEndDate = null;
                alert(this.getTranslation('Cannot select dates with booked days in between'));
            } else {
                // Set end date
                this.selectedEndDate = new Date(date);
                this.updatePricing();
            }
        } else {
            // Date is before start date, reset selection
            this.selectedStartDate = new Date(date);
            this.selectedEndDate = null;
        }
        
        this.renderCalendar();
        this.updateDateInputs();
    }
    
    hasBookedDatesBetween(startDate, endDate) {
        const current = new Date(startDate);
        current.setDate(current.getDate() + 1); // Start from day after start date
        
        while (current < endDate) {
            if (this.isDateBooked(current)) {
                return true;
            }
            current.setDate(current.getDate() + 1);
        }
        return false;
    }
    
    updateDateInputs() {
        const startInput = document.getElementById('start_date');
        const endInput = document.getElementById('end_date');
        
        if (startInput && this.selectedStartDate) {
            startInput.value = this.selectedStartDate.toISOString().split('T')[0];
        }
        
        if (endInput && this.selectedEndDate) {
            endInput.value = this.selectedEndDate.toISOString().split('T')[0];
        }
    }
    
    updatePricing() {
        if (!this.selectedStartDate || !this.selectedEndDate) return;
        
        const days = Math.ceil((this.selectedEndDate - this.selectedStartDate) / (1000 * 60 * 60 * 24)) + 1;
        const subtotal = this.options.dailyRate * days;
        const serviceFeePct = 0.05;
        const baseAmount = subtotal + this.options.deliveryFee;
        const serviceFee = baseAmount * serviceFeePct;
        const total = baseAmount + serviceFee;
        
        // Update pricing display
        const pricingElement = document.getElementById('pricing-breakdown');
        if (pricingElement) {
            pricingElement.innerHTML = `
                <div class="card">
                    <div class="card-body">
                        <h6>${this.getTranslation('Price breakdown')}</h6>
                        <div class="d-flex justify-content-between">
                            <span>₾${this.options.dailyRate} × ${days} ${this.getTranslation('days')}</span>
                            <span>₾${subtotal.toFixed(2)}</span>
                        </div>
                        ${this.options.deliveryFee > 0 ? `
                        <div class="d-flex justify-content-between">
                            <span>${this.getTranslation('Delivery fee')}</span>
                            <span>₾${this.options.deliveryFee.toFixed(2)}</span>
                        </div>
                        ` : ''}
                        <div class="d-flex justify-content-between">
                            <span>${this.getTranslation('Service fee')}</span>
                            <span>₾${serviceFee.toFixed(2)}</span>
                        </div>
                        ${this.options.securityDeposit > 0 ? `
                        <div class="d-flex justify-content-between text-muted">
                            <span>${this.getTranslation('Security deposit')} (${this.getTranslation('included')})</span>
                            <span>₾${this.options.securityDeposit.toFixed(2)}</span>
                        </div>
                        ` : ''}
                        <hr>
                        <div class="d-flex justify-content-between fw-bold">
                            <span>${this.getTranslation('Total amount')}</span>
                            <span>₾${total.toFixed(2)}</span>
                        </div>
                    </div>
                </div>
            `;
        }
    }
    
    setupEventListeners() {
        const prevButton = document.getElementById('prev-month');
        const nextButton = document.getElementById('next-month');
        
        if (prevButton) {
            prevButton.addEventListener('click', () => {
                this.currentDate.setMonth(this.currentDate.getMonth() - 1);
                this.renderCalendar();
            });
        }
        
        if (nextButton) {
            nextButton.addEventListener('click', () => {
                this.currentDate.setMonth(this.currentDate.getMonth() + 1);
                this.renderCalendar();
            });
        }
    }
    
    getTranslation(key) {
        // Simple translation function - in a real app, this would use Django's i18n
        const translations = {
            'Select dates': 'აირჩიეთ თარიღები',
            'Available': 'ხელმისაწვდომი',
            'Booked': 'დაჯავშნილი',
            'Selected': 'არჩეული',
            'Price breakdown': 'ფასის დაშლა',
            'days': 'დღე',
            'Delivery fee': 'მიტანის საფასური',
            'Service fee': 'სერვისის საფასური',
            'Security deposit': 'საგარანტიო თანხა',
            'included': 'მოიცავს',
            'Total amount': 'სრული თანხა',
            'Past date': 'წარსული თარიღი',
            'This date is booked': 'ეს თარიღი დაჯავშნილია',
            'Cannot select dates with booked days in between': 'არ შეიძლება თარიღების არჩევა დაჯავშნილი დღეების შორის'
        };
        
        return translations[key] || key;
    }
}

// CSS for calendar
const calendarCSS = `
.calendar-grid {
    display: grid;
    grid-template-columns: repeat(7, 1fr);
    gap: 2px;
}

.calendar-day-header {
    padding: 8px 4px;
    font-size: 0.8rem;
    color: #6c757d;
}

.calendar-day {
    padding: 8px 4px;
    cursor: pointer;
    border-radius: 4px;
    font-size: 0.9rem;
    min-height: 32px;
    display: flex;
    align-items: center;
    justify-content: center;
}

.calendar-day.available-date:hover {
    background-color: #e9ecef;
}

.calendar-day.booked-date {
    background-color: #dc3545;
    color: white;
    cursor: not-allowed;
    position: relative;
}

.calendar-day.booked-date::after {
    content: '✕';
    position: absolute;
    top: 50%;
    left: 50%;
    transform: translate(-50%, -50%);
    font-size: 0.8rem;
    font-weight: bold;
}

.calendar-day.selected-date {
    background-color: #0d6efd;
    color: white;
}

.calendar-day.past-date {
    color: #adb5bd;
    cursor: not-allowed;
}

.calendar-day.other-month {
    color: #adb5bd;
}
`;

// Inject CSS
if (!document.getElementById('calendar-styles')) {
    const style = document.createElement('style');
    style.id = 'calendar-styles';
    style.textContent = calendarCSS;
    document.head.appendChild(style);
}