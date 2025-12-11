/**
 * Budget Buddy Templates - Product Loader
 * 
 * This script:
 * 1. Loads products from products.json
 * 2. Renders product cards on the homepage
 * 3. Provides utility functions for product display
 * 
 * It's designed to be simple and easy to understand!
 */

// =============================================================================
// CONFIGURATION
// =============================================================================

// Path to products.json (relative to the HTML file)
const PRODUCTS_JSON_URL = '/data/products.json';

// Icons for different product categories
const CATEGORY_ICONS = {
  'budgeting': '📊',
  'debt': '💳',
  'savings': '👷',
  'planning': '📅',
  'wealth-tracking': '💰',
  'default': '📝'
};

// =============================================================================
// GLOBAL VARIABLE (will hold loaded products)
// =============================================================================

let allProducts = [];

// =============================================================================
// LOAD PRODUCTS FROM JSON
// =============================================================================

/**
 * Load products from products.json file.
 * 
 * This is called automatically when the page loads (see bottom of file).
 * 
 * Returns:
 *   Promise that resolves with array of products
 */
async function loadProducts() {
  try {
    console.log('Loading products from', PRODUCTS_JSON_URL);
    
    const response = await fetch(PRODUCTS_JSON_URL);
    
    if (!response.ok) {
      throw new Error(`HTTP error! Status: ${response.status}`);
    }
    
    const products = await response.json();
    
    // Filter to only active products
    const activeProducts = products.filter(p => p.status === 'active');
    
    console.log(`Loaded ${activeProducts.length} active products`);
    
    return activeProducts;
    
  } catch (error) {
    console.error('Failed to load products:', error);
    
    // Show error message to user
    showErrorMessage('Failed to load products. Please refresh the page.');
    
    return [];
  }
}

// =============================================================================
// RENDER PRODUCT CARDS
// =============================================================================

/**
 * Render product cards into the products grid.
 * 
 * Args:
 *   products: Array of product objects
 *   containerId: ID of the container element (default: 'products-grid')
 */
function renderProductCards(products, containerId = 'products-grid') {
  const container = document.getElementById(containerId);
  
  if (!container) {
    console.error(`Container #${containerId} not found`);
    return;
  }
  
  // Clear existing content
  container.innerHTML = '';
  
  if (products.length === 0) {
    container.innerHTML = '<p class="text-center">No products available at this time.</p>';
    return;
  }
  
  // Create a card for each product
  products.forEach(product => {
    const card = createProductCard(product);
    container.appendChild(card);
  });
  
  console.log(`Rendered ${products.length} product cards`);
}

/**
 * Create a product card element.
 * 
 * Args:
 *   product: Product object from products.json
 * 
 * Returns:
 *   HTML element (div) containing the product card
 */
function createProductCard(product) {
  // Create card container
  const card = document.createElement('div');
  card.className = 'product-card';
  
  // Get icon for this product's category
  const icon = CATEGORY_ICONS[product.category] || CATEGORY_ICONS.default;
  
  // Build the card HTML
  card.innerHTML = `
    <div class="product-image">
      ${icon}
    </div>
    <div class="product-content">
      <h3 class="product-title">${escapeHtml(product.name)}</h3>
      <p class="product-description">${escapeHtml(product.description)}</p>
      <div class="product-price">$${product.price_usd.toFixed(2)}</div>
      <a href="/products/${product.slug}.html" class="btn btn-primary btn-block">
        View Details →
      </a>
    </div>
  `;
  
  return card;
}

// =============================================================================
// LOAD SINGLE PRODUCT (for product detail pages)
// =============================================================================

/**
 * Load a single product by slug.
 * 
 * This is used on product detail pages to load the specific product.
 * 
 * Args:
 *   slug: Product slug (from URL)
 * 
 * Returns:
 *   Promise that resolves with the product object, or null if not found
 */
async function loadProductBySlug(slug) {
  try {
    const products = await loadProducts();
    const product = products.find(p => p.slug === slug);
    
    if (!product) {
      console.error(`Product not found: ${slug}`);
      return null;
    }
    
    console.log('Loaded product:', product.name);
    return product;
    
  } catch (error) {
    console.error('Failed to load product:', error);
    return null;
  }
}

/**
 * Render product detail page.
 * 
 * This is called from product detail pages.
 * It fills in all the product information.
 * 
 * Args:
 *   product: Product object
 */
function renderProductDetail(product) {
  // Update page title
  document.title = `${product.name} - Budget Buddy Templates`;
  
  // Update meta description
  let metaDesc = document.querySelector('meta[name="description"]');
  if (metaDesc) {
    metaDesc.setAttribute('content', product.description);
  }
  
  // Fill in product name
  const nameElements = document.querySelectorAll('[data-product="name"]');
  nameElements.forEach(el => {
    el.textContent = product.name;
  });
  
  // Fill in product price
  const priceElements = document.querySelectorAll('[data-product="price"]');
  priceElements.forEach(el => {
    el.textContent = `$${product.price_usd.toFixed(2)}`;
  });
  
  // Fill in long description
  const longDescElements = document.querySelectorAll('[data-product="long-description"]');
  longDescElements.forEach(el => {
    el.textContent = product.long_description;
  });
  
  // Fill in features list
  const featuresElements = document.querySelectorAll('[data-product="features"]');
  featuresElements.forEach(el => {
    el.innerHTML = product.features
      .map(feature => `<li>${escapeHtml(feature)}</li>`)
      .join('');
  });
  
  // Set buy button link
  const buyButtons = document.querySelectorAll('[data-product="buy-link"]');
  buyButtons.forEach(button => {
    if (product.stripe_payment_link) {
      button.href = product.stripe_payment_link;
      button.style.display = '';
    } else {
      // No payment link yet (might be in development)
      button.style.display = 'none';
      console.warn('No payment link available for', product.name);
    }
  });
  
  // Set product icon
  const icon = CATEGORY_ICONS[product.category] || CATEGORY_ICONS.default;
  const iconElements = document.querySelectorAll('[data-product="icon"]');
  iconElements.forEach(el => {
    el.textContent = icon;
  });
  
  console.log('Product detail page rendered');
}

// =============================================================================
// UTILITY FUNCTIONS
// =============================================================================

/**
 * Escape HTML to prevent XSS attacks.
 * 
 * Always use this when inserting user-generated content!
 * 
 * Args:
 *   text: String to escape
 * 
 * Returns:
 *   HTML-safe string
 */
function escapeHtml(text) {
  const div = document.createElement('div');
  div.textContent = text;
  return div.innerHTML;
}

/**
 * Show an error message to the user.
 * 
 * Args:
 *   message: Error message to display
 */
function showErrorMessage(message) {
  // Try to find products grid container
  const container = document.getElementById('products-grid');
  
  if (container) {
    container.innerHTML = `
      <div style="
        grid-column: 1 / -1;
        text-align: center;
        padding: 3rem;
        background-color: #fee2e2;
        border-radius: 0.5rem;
        color: #991b1b;
      ">
        <h3>Oops! Something went wrong</h3>
        <p>${escapeHtml(message)}</p>
      </div>
    `;
  } else {
    // Fallback: browser alert
    alert(message);
  }
}

/**
 * Format price for display.
 * 
 * Args:
 *   price: Price as number
 * 
 * Returns:
 *   Formatted price string (e.g., "$9.99")
 */
function formatPrice(price) {
  return `$${price.toFixed(2)}`;
}

/**
 * Get category display name.
 * 
 * Args:
 *   category: Category slug
 * 
 * Returns:
 *   Human-readable category name
 */
function getCategoryName(category) {
  const names = {
    'budgeting': 'Budgeting',
    'debt': 'Debt Management',
    'savings': 'Savings',
    'planning': 'Financial Planning',
    'wealth-tracking': 'Wealth Tracking'
  };
  
  return names[category] || category;
}

// =============================================================================
// AUTO-INITIALIZATION
// =============================================================================

/**
 * Initialize the products page.
 * 
 * This runs automatically when the page loads.
 */
async function initProductsPage() {
  console.log('Initializing products page...');
  
  // Load products
  allProducts = await loadProducts();
  
  // If we're on the homepage (products grid exists), render cards
  if (document.getElementById('products-grid')) {
    renderProductCards(allProducts);
  }
}

// Run initialization when DOM is ready
if (document.readyState === 'loading') {
  document.addEventListener('DOMContentLoaded', initProductsPage);
} else {
  // DOM already loaded
  initProductsPage();
}

// =============================================================================
// GOOGLE ANALYTICS (Placeholder)
// =============================================================================

/**
 * Initialize Google Analytics.
 * 
 * IMPORTANT: Replace G-XXXXXXX with your actual GA4 measurement ID!
 * Get this from: Google Analytics → Admin → Data Streams
 */
function initAnalytics() {
  // Placeholder GA4 ID - REPLACE THIS!
  const GA_MEASUREMENT_ID = 'G-XXXXXXXXXX';
  
  // Check if analytics should be loaded
  // (You might want to skip in development)
  if (window.location.hostname === 'localhost' || window.location.hostname === '127.0.0.1') {
    console.log('Analytics disabled on localhost');
    return;
  }
  
  // Load GA4 script
  const script = document.createElement('script');
  script.async = true;
  script.src = `https://www.googletagmanager.com/gtag/js?id=${GA_MEASUREMENT_ID}`;
  document.head.appendChild(script);
  
  // Initialize GA4
  window.dataLayer = window.dataLayer || [];
  function gtag(){dataLayer.push(arguments);}
  gtag('js', new Date());
  gtag('config', GA_MEASUREMENT_ID);
  
  console.log('Google Analytics initialized');
}

// Initialize analytics (uncomment when you have your GA4 ID)
// initAnalytics();
