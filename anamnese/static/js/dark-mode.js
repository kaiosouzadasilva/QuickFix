// Dark Mode Toggle Functionality

document.addEventListener('DOMContentLoaded', function() {
  const darkModeToggle = document.querySelector('.dark-mode-toggle');
  const htmlElement = document.documentElement;
  
  // Get saved preference or default to light mode
  const isDarkMode = localStorage.getItem('darkMode') === 'true';
  
  // Apply saved preference on page load
  if (isDarkMode) {
    htmlElement.classList.add('dark');
    document.body.classList.add('dark');
    if (darkModeToggle) {
      darkModeToggle.textContent = '☀️';
    }
  }
  
  // Toggle dark mode on button click
  if (darkModeToggle) {
    darkModeToggle.addEventListener('click', function() {
      const isDark = document.body.classList.toggle('dark');
      htmlElement.classList.toggle('dark');
      
      // Save preference
      localStorage.setItem('darkMode', isDark);
      
      // Update icon
      darkModeToggle.textContent = isDark ? '☀️' : '🌙';
    });
  }
});
