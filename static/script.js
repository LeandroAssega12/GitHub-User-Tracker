/**
 * GitHub User Repository Tracker - Frontend JavaScript
 * Handles form submission and API communication
 */

document.addEventListener('DOMContentLoaded', function() {
    const searchForm = document.getElementById('searchForm');
    const usernameInput = document.getElementById('usernameInput');
    const searchButton = document.getElementById('searchButton');
    const buttonText = document.getElementById('buttonText');
    const loadingSpinner = document.getElementById('loadingSpinner');
    const resultsSection = document.getElementById('resultsSection');
    const errorSection = document.getElementById('errorSection');
    const statusMessage = document.getElementById('statusMessage');
    const repositoriesList = document.getElementById('repositoriesList');
    const errorText = document.getElementById('errorText');

    // Form submission handler
    searchForm.addEventListener('submit', async function(e) {
        e.preventDefault();
        
        const username = usernameInput.value.trim();
        if (!username) {
            showError('Please enter a GitHub username');
            return;
        }

        // Show loading state
        setLoadingState(true);
        hideError();
        hideResults();

        try {
            const response = await fetch('/api/search', {
                method: 'POST',
                headers: {
                    'Content-Type': 'application/json',
                },
                body: JSON.stringify({ username: username })
            });

            const data = await response.json();

            if (!response.ok) {
                throw new Error(data.error || 'An error occurred');
            }

            // Display results
            displayResults(data);

        } catch (error) {
            console.error('Error:', error);
            showError(error.message);
        } finally {
            setLoadingState(false);
        }
    });

    function setLoadingState(loading) {
        searchButton.disabled = loading;
        if (loading) {
            buttonText.classList.add('hidden');
            loadingSpinner.classList.remove('hidden');
        } else {
            buttonText.classList.remove('hidden');
            loadingSpinner.classList.add('hidden');
        }
    }

    function showError(message) {
        errorText.textContent = message;
        errorSection.classList.remove('hidden');
        resultsSection.classList.add('hidden');
    }

    function hideError() {
        errorSection.classList.add('hidden');
    }

    function hideResults() {
        resultsSection.classList.add('hidden');
    }

    function displayResults(data) {
        // Update status message
        const statusClass = data.status === 'new_user' ? '' : 'updated';
        statusMessage.textContent = data.status === 'new_user' 
            ? `✅ New user data fetched for ${data.username}`
            : `🔄 Updated existing data for ${data.username}`;
        
        statusMessage.parentElement.className = `status-info ${statusClass}`;

        // Clear previous results
        repositoriesList.innerHTML = '';

        // Display repositories
        if (data.repositories && data.repositories.length > 0) {
            data.repositories.forEach(repo => {
                const repoCard = createRepositoryCard(repo);
                repositoriesList.appendChild(repoCard);
            });
        } else {
            repositoriesList.innerHTML = '<p>No repositories found for this user.</p>';
        }

        // Show results
        resultsSection.classList.remove('hidden');
    }

    function createRepositoryCard(repo) {
        const card = document.createElement('div');
        card.className = 'repository-card';

        const nameLink = document.createElement('a');
        nameLink.href = repo.html_url;
        nameLink.target = '_blank';
        nameLink.className = 'repo-name';
        nameLink.textContent = repo.name;

        const description = document.createElement('div');
        description.className = 'repo-description';
        description.textContent = repo.description;

        const details = document.createElement('div');
        details.className = 'repo-details';

        // Language detail
        const languageDetail = document.createElement('div');
        languageDetail.className = 'repo-detail';
        languageDetail.innerHTML = `
            <span class="icon">💻</span>
            <span>${repo.language}</span>
        `;

        // URL detail
        const urlDetail = document.createElement('div');
        urlDetail.className = 'repo-detail';
        urlDetail.innerHTML = `
            <span class="icon">🔗</span>
            <a href="${repo.html_url}" target="_blank" style="color: #667eea;">View Repository</a>
        `;

        details.appendChild(languageDetail);
        details.appendChild(urlDetail);

        card.appendChild(nameLink);
        card.appendChild(description);
        card.appendChild(details);

        return card;
    }

    // Focus on input when page loads
    usernameInput.focus();
});
