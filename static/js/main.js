/**
 * Main JavaScript for Savings Plan Generator
 */

// Selected amounts array
let selectedAmounts = [];

/**
 * Initialize amount selector with checkboxes
 */
function initAmountSelector() {
  const checkboxes = document.querySelectorAll('.amount-checkbox input[type="checkbox"]');
  const hiddenInput = document.getElementById('amounts');

  checkboxes.forEach((checkbox) => {
    checkbox.addEventListener('change', function () {
      updateSelectedAmounts();
    });
  });

  // Initialize with checked values
  updateSelectedAmounts();
}

/**
 * Update selected amounts array
 */
function updateSelectedAmounts() {
  const checkboxes = document.querySelectorAll('.amount-checkbox input[type="checkbox"]');
  const hiddenInput = document.getElementById('amounts');

  selectedAmounts = [];

  checkboxes.forEach((checkbox) => {
    if (checkbox.checked) {
      selectedAmounts.push(parseInt(checkbox.value));
    }
  });

  // Sort and update hidden input
  selectedAmounts.sort((a, b) => a - b);
  hiddenInput.value = selectedAmounts.join(', ');
}

/**
 * Format number with thousands separator
 */
function formatNumberWithCommas(value) {
  // Remove all non-digit characters
  const number = value.replace(/\D/g, '');

  // Format with commas
  return number.replace(/\B(?=(\d{3})+(?!\d))/g, ',');
}

/**
 * Remove formatting from number
 */
function unformatNumber(value) {
  return value.replace(/,/g, '');
}

/**
 * Initialize number formatting for target input
 */
function initNumberFormatting() {
  const targetInput = document.getElementById('target');

  if (targetInput) {
    // Format on input
    targetInput.addEventListener('input', function (e) {
      let cursorPosition = this.selectionStart;
      const oldLength = this.value.length;

      // Get the unformatted value
      const unformatted = unformatNumber(this.value);

      // Format the value
      const formatted = formatNumberWithCommas(unformatted);

      // Update the input
      this.value = formatted;

      // Adjust cursor position
      const newLength = formatted.length;
      cursorPosition += newLength - oldLength;
      this.setSelectionRange(cursorPosition, cursorPosition);
    });

    // Remove formatting on form submit
    const form = document.getElementById('savingsForm');
    if (form) {
      form.addEventListener('submit', function (e) {
        // Store original value
        const originalValue = targetInput.value;

        // Set unformatted value for submission
        targetInput.value = unformatNumber(originalValue);

        // After a brief delay, restore formatted value (in case of validation error)
        setTimeout(() => {
          if (targetInput.value === unformatNumber(originalValue)) {
            targetInput.value = originalValue;
          }
        }, 100);
      });
    }
  }
}

/**
 * Show alert message
 */
function showAlert(message, type = 'danger') {
  const alertContainer = document.getElementById('alertContainer');
  const icon = type === 'danger' ? 'exclamation-triangle-fill' : 'check-circle-fill';

  const alertHtml = `
        <div class="alert alert-${type} alert-dismissible fade show alert-custom" role="alert">
            <i class="bi bi-${icon}"></i>
            ${message}
            <button type="button" class="btn-close" data-bs-dismiss="alert"></button>
        </div>
    `;
  alertContainer.innerHTML = alertHtml;

  // Auto dismiss after 5 seconds
  setTimeout(() => {
    const alert = alertContainer.querySelector('.alert');
    if (alert) {
      const bsAlert = new bootstrap.Alert(alert);
      bsAlert.close();
    }
  }, 5000);
}

/**
 * Format number as currency
 */
function formatCurrency(amount) {
  return '$' + amount.toLocaleString();
}

/**
 * Format number as percentage
 */
function formatPercentage(value) {
  return value.toFixed(1) + '%';
}

/**
 * Set loading state
 */
function setLoading(isLoading) {
  const btn = document.getElementById('generateBtn');
  const resultsSection = document.getElementById('resultsSection');

  if (isLoading) {
    btn.disabled = true;
    btn.innerHTML = `
            <span class="spinner-border spinner-custom" role="status" aria-hidden="true"></span>
            Generating...
        `;
    resultsSection.style.display = 'none';
  } else {
    btn.disabled = false;
    btn.innerHTML = '<i class="bi bi-gear-fill"></i> Generate Plan';
  }
}

/**
 * Display results
 */
function displayResults(data) {
  const resultsSection = document.getElementById('resultsSection');
  const statsContent = document.getElementById('statsContent');
  const breakdownTable = document.getElementById('breakdownTable');
  const downloadBtn = document.getElementById('downloadBtn');

  // Set download link
  downloadBtn.href = data.download_url;

  // Display statistics
  const stats = data.stats;
  const averagePerDay = Math.round(stats.total_amount / stats.total_days);

  statsContent.innerHTML = `
        <div class="stats-item">
            <span class="stats-label">Total Days:</span>
            <span class="stats-value">${stats.total_days}</span>
        </div>
        <div class="stats-item">
            <span class="stats-label">Total Amount:</span>
            <span class="stats-value">${formatCurrency(stats.total_amount)}</span>
        </div>
        <div class="stats-item">
            <span class="stats-label">Equity Ratio:</span>
            <span class="stats-value">${stats.equity_ratio}x</span>
        </div>
        <div class="stats-item">
            <span class="stats-label">Average per Day:</span>
            <span class="stats-value">${formatCurrency(averagePerDay)}</span>
        </div>
    `;

  // Display breakdown
  let breakdownHtml = '';
  stats.breakdown.forEach((item) => {
    breakdownHtml += `
            <tr>
                <td><strong>${formatCurrency(item.amount)}</strong></td>
                <td>${item.count}</td>
                <td>${formatPercentage(item.percentage)}</td>
                <td>${formatCurrency(item.subtotal)}</td>
            </tr>
        `;
  });
  breakdownTable.innerHTML = breakdownHtml;

  // Show results
  resultsSection.style.display = 'block';

  // Scroll to results
  resultsSection.scrollIntoView({ behavior: 'smooth', block: 'nearest' });
}

/**
 * Handle form submission
 */
async function handleFormSubmit(e) {
  e.preventDefault();

  // Validate at least 2 amounts selected
  if (selectedAmounts.length < 2) {
    showAlert('Please select at least 2 amounts', 'danger');
    return;
  }

  setLoading(true);

  const formData = new FormData(e.target);

  try {
    const response = await fetch('/api/generate', {
      method: 'POST',
      body: formData,
    });

    const data = await response.json();

    if (response.ok && data.success) {
      showAlert('Plan generated successfully!', 'success');
      displayResults(data);
    } else {
      showAlert(data.error || 'An error occurred', 'danger');
    }
  } catch (error) {
    showAlert('Network error. Please try again.', 'danger');
    console.error('Error:', error);
  } finally {
    setLoading(false);
  }
}

/**
 * Validate numeric input
 */
function validateNumericInput(input, min = 0, max = null) {
  const value = parseInt(unformatNumber(input.value));

  if (isNaN(value) || value < min) {
    input.value = formatNumberWithCommas(min.toString());
  }
  if (max !== null && value > max) {
    input.value = formatNumberWithCommas(max.toString());
  }
}

/**
 * Initialize application
 */
document.addEventListener('DOMContentLoaded', function () {
  // Initialize amount selector
  initAmountSelector();

  // Initialize number formatting
  initNumberFormatting();

  // Form submission
  const form = document.getElementById('savingsForm');
  if (form) {
    form.addEventListener('submit', handleFormSubmit);
  }

  // Input validation
  const targetInput = document.getElementById('target');
  if (targetInput) {
    targetInput.addEventListener('blur', function () {
      validateNumericInput(this, 1);
    });
  }

  const daysInput = document.getElementById('days');
  if (daysInput) {
    daysInput.addEventListener('input', function () {
      if (this.value < 0) this.value = 0;
      if (this.value > 3650) this.value = 3650;
    });
  }
});
