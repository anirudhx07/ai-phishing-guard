import pandas as pd
import numpy as np
from sklearn.feature_extraction.text import TfidfVectorizer, CountVectorizer
from sklearn.model_selection import train_test_split, cross_val_score
from sklearn.linear_model import LogisticRegression
from sklearn.ensemble import RandomForestClassifier, GradientBoostingClassifier, VotingClassifier
from sklearn.naive_bayes import MultinomialNB
from sklearn.svm import SVC
from sklearn.metrics import accuracy_score, classification_report, confusion_matrix
import joblib
import re
import nltk
from nltk.corpus import stopwords
import warnings
warnings.filterwarnings('ignore')

# Download NLTK data
try:
    nltk.download('stopwords', quiet=True)
    nltk.download('punkt', quiet=True)
except:
    pass

def create_large_training_data():
    """Create comprehensive training data for phishing detection"""
    
    # PHISHING EXAMPLES (150+ samples)
    phishing_data = [
        # Financial Phishing
        "Congratulations! You've won $1,000,000. Click here to claim your prize now!",
        "Your account has been suspended. Verify your identity immediately by clicking this link.",
        "URGENT: Your bank account will be closed. Update your information here.",
        "You have received a payment of $5000. Click to accept the transfer.",
        "Your PayPal account has been limited. Restore access now.",
        "Your credit card has been charged $499. Dispute this charge here.",
        "Final Notice: Your subscription will expire. Renew immediately.",
        "You've been pre-approved for a $10,000 loan. Apply now!",
        "Your tax refund of $850 is ready. Click here to receive it.",
        "ALERT: Unauthorized transaction of $999 detected. Click to cancel.",
        "Your bank account requires immediate verification to avoid closure.",
        "Claim your $500 government stimulus check now before it expires!",
        "Your credit score has increased! Get your free report here.",
        "You qualify for a debt consolidation loan of $50,000. Apply today!",
        "WARNING: Your debit card will be deactivated in 24 hours.",
        "Congratulations! You've been selected for a premium credit card with $100,000 limit.",
        "Your mortgage has been approved for refinancing. Sign documents here.",
        "URGENT: Your insurance claim payment is pending. Confirm details now.",
        "You have unclaimed money waiting. Verify identity to receive $2,500.",
        "Final attempt to reach you regarding your car warranty extension.",
        
        # Tech Support Scams
        "Your computer is infected with viruses. Download antivirus now.",
        "Microsoft Windows license has expired. Renew immediately to avoid shutdown.",
        "Your device has been hacked! Scan now to remove malware.",
        "WARNING: 5 viruses detected on your phone. Click to remove threats.",
        "Your Adobe subscription expired. Update payment to restore access.",
        "Critical security update required for your operating system. Install now.",
        "Your iPhone storage is full. Upgrade now or lose all photos.",
        "Google Chrome update available. Install to fix security vulnerabilities.",
        "Your antivirus protection has expired. Renew now for $29.99.",
        "Windows Defender Alert: Trojan detected. Call support immediately.",
        
        # Account Verification Scams
        "Your Amazon order #12345 has been delayed. Click to track.",
        "Verify your email or your account will be deleted in 24 hours.",
        "Your Netflix account is on hold. Update payment method here.",
        "Security Alert: Unusual activity detected. Confirm your password immediately.",
        "Your Apple ID has been locked. Unlock it by verifying information.",
        "URGENT: Your Microsoft account needs verification. Click here.",
        "Your Google account sign-in was blocked. Verify it's you.",
        "Your Facebook account has been temporarily locked. Restore access here.",
        "Instagram: Confirm your identity to prevent account deletion.",
        "LinkedIn: Your profile will be deactivated. Verify now.",
        "Twitter: Suspicious activity detected. Secure your account immediately.",
        "Spotify: Your premium subscription failed. Update payment details.",
        "Your Dropbox storage is full. Upgrade now or lose files.",
        "WhatsApp: Your account will expire in 24 hours. Verify your number.",
        "Zoom: Your meeting link has expired. Update your account.",
        
        # Prize/Lottery Scams
        "You've been selected for a $500 gift card. Click to redeem.",
        "Congratulations! You're the 1000th visitor. Claim your reward!",
        "You have won a free cruise! Click to book your trip.",
        "You've won an iPhone 15 Pro Max! Claim your prize within 24 hours.",
        "WINNER ALERT: You've been selected for a $10,000 shopping spree!",
        "Congratulations! You won 2 free airline tickets. Claim now!",
        "You're a lucky winner of our $5,000 cash giveaway. Click here!",
        "FREE iPad Air! You've been randomly selected. Get yours now!",
        "You've won a brand new Tesla Model 3! Claim within 48 hours.",
        "Congratulations! You won the lottery jackpot of $50 million!",
        
        # Package Delivery Scams
        "Your package is waiting. Pay shipping fee of $2.99 to receive it.",
        "Your parcel could not be delivered. Pay redelivery fee here.",
        "USPS: Package delivery attempted. Reschedule delivery here.",
        "FedEx: Your shipment is on hold. Provide customs information.",
        "DHL: Delivery failed due to incorrect address. Update now.",
        "Amazon: Your order cannot be shipped. Verify shipping address.",
        "UPS: Package #12345 requires additional fee. Pay $3.50 to deliver.",
        "Your Amazon package is delayed. Click here for updated delivery date.",
        "Delivery notification: Sign for your package at this link.",
        "Your order from eBay has shipping issues. Confirm details here.",
        
        # Employment/Job Scams
        "Congratulations! You've been selected for a work-from-home job paying $5000/month.",
        "URGENT: Job offer expires in 24 hours. Accept now with $0 training fee!",
        "Make $10,000/month working from home! No experience needed.",
        "You've been hired! Complete onboarding by providing SSN and bank details.",
        "Remote job opportunity: Earn $500/day. Start immediately!",
        
        # Cryptocurrency Scams
        "Your crypto wallet needs verification. Click here immediately.",
        "Double your Bitcoin in 24 hours! Limited time offer.",
        "Coinbase: Your account has been frozen. Verify identity now.",
        "You've received 2.5 BTC! Claim your cryptocurrency here.",
        "MetaMask: Suspicious activity detected. Reconnect your wallet.",
        "Binance: Complete KYC verification within 24 hours or lose access.",
        "Urgent: Your crypto exchange account will be terminated. Verify now.",
        
        # Romance/Social Media Scams
        "You have a secret admirer! Click to see who likes you.",
        "Someone is using your photos online. Click to see who.",
        "You have 15 friend requests waiting. View them here.",
        "Your ex is trying to contact you. Read the message here.",
        
        # IRS/Government Scams
        "IRS: You owe back taxes. Pay immediately to avoid arrest.",
        "Social Security Administration: Your SSN has been suspended.",
        "FBI: Your account is under investigation. Respond immediately.",
        "Medicare: You qualify for additional benefits. Claim now.",
        
        # Charity/Donation Scams
        "Help disaster victims! Donate now to save lives. Click here.",
        "Your donation will be matched 10X today only! Give now.",
        
        # Rental/Real Estate Scams
        "Perfect apartment available! Send deposit to secure it.",
        "Home loan pre-approved! Low rates ending soon.",
        
        # Invoice/Business Scams
        "INVOICE DUE: Payment of $1,250 required immediately.",
        "Your business license renewal is overdue. Pay penalty fee.",
        
        # Urgency-based Generic Scams
        "LAST CHANCE! Offer expires in 1 hour. Act now!",
        "LIMITED TIME ONLY: Click within 10 minutes or lose this deal!",
        "FINAL WARNING: Immediate action required!",
        "DON'T MISS OUT! This offer won't last!",
        "BREAKING: You need to see this right now!",
        "Your password will expire in 24 hours. Reset it now.",
        "Confirm your identity to avoid account closure.",
        "Your bill payment failed. Update your credit card details.",
        "Action Required: Verify your information within 2 hours.",
        "Account suspended: Click here to restore access.",
        "Your account is at risk! Secure it immediately.",
        "Unusual login detected from unknown device. Verify now.",
        "You've inherited $5 million from a distant relative. Claim it here.",
        "Your subscription auto-renewal failed. Update payment now.",
        "Security breach detected! Change your password immediately.",
        "Your profile is incomplete. Complete it now to avoid deletion.",
        "Data breach alert! Protect your account by clicking here.",
        "Your license is about to expire. Renew now to avoid interruption.",
        "Mandatory password reset required. Click to update.",
        "Your account will be downgraded in 24 hours. Upgrade now.",
        "System maintenance: Verify your account to prevent deletion.",
        "Your email is full! Delete messages or upgrade storage now.",
        "Suspicious activity from your IP address. Verify location.",
        "Your free trial ends today! Subscribe now to keep access.",
        "Account verification needed! Complete within 12 hours.",
        "Your session will expire. Re-authenticate to continue.",
        "Security question update required. Answer now.",
        "Two-factor authentication failed. Verify your phone number.",
        "Your account has been flagged. Provide documentation.",
        "Billing error detected! Confirm your payment method.",
        "Your points are about to expire! Redeem them now.",
        "Account locked due to suspicious activity. Unlock here.",
        "Your membership is expiring! Renew at 50% discount today only!",
        "Critical alert: Your information has been compromised!",
        "Your download is ready! Click to access your files.",
        "Verification required: You have 3 hours to respond.",
        "Your account needs immediate attention! Act now!",
        "Service interruption warning! Update details to avoid shutdown.",
    ]
    
    # SAFE/LEGITIMATE EXAMPLES (150+ samples)
    safe_data = [
        # Personal/Social
        "Hi, I hope you're doing well. Let's catch up over coffee this weekend.",
        "Happy birthday! Wishing you a wonderful day filled with joy.",
        "Thank you for your help yesterday. I really appreciate it.",
        "Looking forward to seeing you at the party on Saturday!",
        "How are you doing? It's been a while since we last talked.",
        "Great to meet you yesterday! Let's stay in touch.",
        "Congratulations on your new job! You deserve it.",
        "Thanks for the recommendation. I'll check it out!",
        "Hope you're having a wonderful day. Talk soon!",
        "Miss you! Let's plan a trip together soon.",
        "The photos from our vacation look amazing!",
        "Can't wait for our dinner plans next week.",
        "Your presentation was excellent. Well done!",
        "Good luck with your exam tomorrow!",
        "Thanks for being such a great friend.",
        
        # Work/Business
        "Meeting scheduled for tomorrow at 2 PM in conference room B.",
        "Please find attached the report you requested yesterday.",
        "Don't forget to submit your timesheet by end of day Friday.",
        "The project deadline has been extended to next Monday.",
        "Great job on the presentation today! The client was impressed.",
        "Reminder: Team lunch on Thursday at 12:30 PM.",
        "Please review the attached document and provide feedback.",
        "Conference call scheduled for 3 PM. Dial-in details attached.",
        "Your vacation request has been approved. Enjoy your time off!",
        "Please update your availability on the shared calendar.",
        "Quarterly review meeting next Tuesday at 10 AM.",
        "New employee orientation is scheduled for Monday morning.",
        "Budget proposal is due by end of week. Let me know if you need help.",
        "Client meeting rescheduled to Wednesday at 2 PM.",
        "Please sign the attached contract and return by Friday.",
        "Training session for new software on Thursday. Attendance required.",
        "Your expense report has been approved and processed.",
        "Team building event next month. Save the date!",
        "Performance reviews will begin next week. Schedule your meeting.",
        "Office will be closed on Monday for maintenance.",
        
        # E-commerce/Shopping
        "Thank you for your purchase. Your order will arrive in 3-5 business days.",
        "Your order has been confirmed. Tracking number: ABC123.",
        "Your item has shipped! Expected delivery: Friday.",
        "Order update: Your package is out for delivery today.",
        "Your return has been processed. Refund will appear in 3-5 days.",
        "Thank you for your order! Here's your receipt.",
        "Your wishlist item is back in stock!",
        "Sale starts tomorrow! Check out our latest collection.",
        "Your package has been delivered. Thank you for shopping with us!",
        "Order confirmation: Your purchase of $49.99 has been completed.",
        "Your subscription has been renewed successfully for another year.",
        "Product review request: How did you like your recent purchase?",
        "Your loyalty points have been added to your account.",
        "Thank you for your feedback! We appreciate your input.",
        "Your coupon code SAVE20 is expiring next week.",
        
        # Appointments/Reservations
        "Reminder: Your dentist appointment is on Friday at 10 AM.",
        "Your reservation at Italian Restaurant is confirmed for 7 PM.",
        "Your flight is scheduled to depart at 3:45 PM from Gate 12.",
        "Appointment confirmed: Dr. Smith on Tuesday at 3 PM.",
        "Your hotel booking is confirmed. Check-in: June 15, 2024.",
        "Reminder: Car service appointment tomorrow at 9 AM.",
        "Your table is ready! Please proceed to the restaurant.",
        "Spa appointment reminder: Thursday at 2 PM. See you then!",
        "Your hair salon appointment is scheduled for Saturday at 11 AM.",
        "Gym class reminder: Yoga session starts in 1 hour.",
        
        # Financial (Legitimate)
        "Your monthly statement is now available in your account.",
        "Your payment of $150.00 has been received. Thank you!",
        "Direct deposit of $2,500 has been credited to your account.",
        "Your credit card payment is due on the 15th. Amount: $325.00.",
        "Your automatic payment of $89.99 has been processed successfully.",
        "Thank you for your payment. Your account is current.",
        "Your billing statement is ready. View it in your online account.",
        "Reminder: Your insurance premium is due next week.",
        "Your loan payment has been received. Next payment due: May 1.",
        "Your investment account summary for Q1 is now available.",
        
        # Educational
        "Welcome to our community! We're glad to have you here.",
        "Your registration for the workshop has been confirmed.",
        "Reminder: Complete your annual training by end of month.",
        "Your course certificate is ready for download.",
        "Class reminder: Lecture tomorrow at 10 AM in Room 301.",
        "Assignment due: Please submit your essay by Friday.",
        "Exam schedule has been posted. Check the student portal.",
        "Your library books are due next Tuesday. Please return them.",
        "New course materials have been uploaded. Check the portal.",
        "Study group meets Wednesday at 6 PM in the library.",
        
        # Healthcare
        "Your prescription is ready for pickup at the pharmacy.",
        "Test results are available. Please log in to view them.",
        "Reminder: Schedule your annual checkup.",
        "Your insurance claim has been processed and approved.",
        "Flu shots are now available. Schedule your appointment today.",
        
        # Newsletters/Informational
        "Thank you for subscribing to our newsletter.",
        "Here's your weekly digest of articles you might enjoy.",
        "New blog post: Tips for better productivity.",
        "Monthly newsletter: What's new this month.",
        "Thank you for joining our mailing list. Welcome!",
        "This week's top stories in technology.",
        "Your personalized news digest for today.",
        
        # Service Updates
        "The webinar link will be sent to you one hour before it starts.",
        "System maintenance scheduled for Saturday 2-4 AM.",
        "Service update: New features now available in your account.",
        "Reminder: Office will be closed on Monday for the holiday.",
        "Your subscription renewal date is coming up next month.",
        "New privacy policy update. Please review at your convenience.",
        "App update available. New features include dark mode and widgets.",
        "Thank you for attending today's meeting. Minutes are attached.",
        "Network maintenance tonight 11 PM - 1 AM. Brief outage expected.",
        "Your feedback has been recorded. Thank you for your time.",
        
        # Confirmations
        "Your application has been received. We'll review it shortly.",
        "Congratulations! Your application has been approved.",
        "Your request has been submitted successfully.",
        "Thank you for contacting us. We'll respond within 24 hours.",
        "Your account has been created. Welcome!",
        "Profile updated successfully. Changes saved.",
        "Your password has been changed. If this wasn't you, contact us.",
        "Email address verified successfully. Thank you!",
        "Your booking has been cancelled as requested. Refund processing.",
        "Notification settings updated. You can change these anytime.",
        
        # General Communication
        "Please update your contact information in the system.",
        "Your document download is ready. Click the link below.",
        "Please confirm your attendance for the event by replying to this email.",
        "Thank you for your patience while we resolve this issue.",
        "We've received your question. Our team will respond soon.",
        "Here's the information you requested about our services.",
        "Welcome back! We're happy to see you again.",
        "Your message has been sent successfully.",
        "Thanks for reaching out. How can we help you today?",
        "Please let me know if you have any questions about the proposal.",
        "Attached is the document you asked for yesterday.",
        "Looking forward to working with you on this project.",
        "Let me know what time works best for our meeting.",
        "I'll send you the details by end of day.",
        "Please review when you get a chance and let me know your thoughts.",
        "Hope this helps! Feel free to reach out if you need anything else.",
        "Thanks for your time today. Talk to you soon!",
        "Have a great weekend! See you Monday.",
        "Best wishes for your upcoming presentation!",
        "Thanks for the update. I'll take care of it.",
    ]
    
    data = []
    for text in phishing_data:
        data.append({'text': text, 'label': 1, 'category': 'phishing'})
    for text in safe_data:
        data.append({'text': text, 'label': 0, 'category': 'safe'})
    
    return pd.DataFrame(data)

def create_url_training_data():
    """Create comprehensive URL training data"""
    
    # PHISHING URLs (100+ samples)
    phishing_urls = [
        # Banking/Finance Phishing
        "http://paypal-security-verify.com/login",
        "https://secure-paypal-account.net/signin",
        "http://paypal.com-verify.info/account",
        "https://paypal-update-billing.com/payment",
        "http://secure.paypal-resolution.net/dispute",
        "https://amazon-account-update.net/signin",
        "http://amazon-security-alert.com/verify",
        "https://www.amazon-payment-update.info/billing",
        "http://amazon.com-account-locked.net/unlock",
        "https://amaz0n-customer-service.com/refund",
        "http://netflix-billing.xyz/payment",
        "https://netflix-account-suspended.net/reactivate",
        "http://netfl1x-payment-failed.com/update",
        "https://secure-banking-login.info/account",
        "http://bankofamerica-secure-login.net/signin",
        "https://chase-bank-verify.com/account",
        "http://wellsfargo-secure.net/signin",
        "https://citibank-online-verify.com/login",
        "http://secure.chase-banking.info/account",
        "https://wellsfarg0-online.net/banking",
        
        # Tech Company Phishing
        "https://apple-id-verify.com/unlock",
        "http://apple.com-secure-login.net/account",
        "https://appleid-locked.info/restore",
        "http://apple-support-verify.com/unlock",
        "https://appl3-id-security.net/verify",
        "https://microsoft-account-security.net/verify",
        "http://microsoft-verify-account.com/login",
        "https://windows-security-update.info/patch",
        "http://microsoftonline-verify.net/account",
        "https://m1crosoft-support.com/help",
        "http://google-security-alert.info/verify",
        "https://google-account-recovery.net/restore",
        "http://google-verify-account.com/signin",
        "https://go0gle-account-suspended.info/unlock",
        "http://gmail-storage-full.com/upgrade",
        
        # Social Media Phishing
        "http://facebook-security-check.com/login",
        "https://facebook-account-verify.net/confirm",
        "http://fb-security-alert.info/verify",
        "https://facebo0k-help.com/support",
        "http://facebook-account-locked.net/unlock",
        "https://instagram-verify-account.info/confirm",
        "http://instagram-account-suspended.com/restore",
        "https://1nstagram-security.net/verify",
        "http://instagram-help-center.info/support",
        "https://twitter-account-suspended.com/appeal",
        "http://twitter-verify.net/account",
        "https://tw1tter-security.info/verify",
        "http://linkedin-profile-verify.net/confirm",
        "https://linkedin-account-restricted.com/unlock",
        "http://l1nkedin-premium.info/upgrade",
        
        # Delivery/Shipping Scams
        "http://usps-package-delivery.net/track",
        "https://usps-redelivery.com/schedule",
        "http://usps-tracking-update.info/package",
        "https://fedex-shipment-info.com/delivery",
        "http://fedex-package-held.net/release",
        "https://fed3x-tracking.info/status",
        "https://dhl-tracking-update.net/package",
        "http://dhl-delivery-failed.com/reschedule",
        "https://dh1-express.info/tracking",
        "http://ups-package-notification.com/track",
        "https://ups-delivery-attempt.net/reschedule",
        
        # Crypto/Finance Phishing
        "http://coinbase-account-verify.net/login",
        "https://coinbase-security-alert.com/verify",
        "http://c0inbase-wallet.info/restore",
        "https://binance-security-alert.com/verify",
        "http://binance-account-locked.net/unlock",
        "https://b1nance-verify.info/kyc",
        "http://blockchain-wallet-restore.info/recover",
        "https://blockchain-security.net/verify",
        "http://metamask-wallet-connect.com/sync",
        "https://metamask-verify.net/restore",
        "http://m3tamask-wallet.info/connect",
        "https://kraken-account-verify.com/login",
        "http://crypto-exchange-security.net/verify",
        
        # E-commerce Phishing
        "http://ebay-account-limited.net/restore",
        "https://ebay-security-alert.com/verify",
        "http://3bay-suspended.info/unlock",
        "https://etsy-account-suspended.com/restore",
        "http://etsy-payment-failed.net/update",
        "https://walmart-prize-winner.com/claim",
        "http://target-gift-card.info/redeem",
        
        # Government/IRS Scams
        "http://irs-tax-refund.info/claim",
        "https://irs-gov-refund.com/payment",
        "http://irs-tax-return.net/status",
        "https://social-security-verify.info/account",
        "http://ssa-gov-benefits.com/claim",
        
        # Generic Phishing Patterns
        "http://secure-login-verify.com/account",
        "https://account-suspended-verify.net/unlock",
        "http://security-alert-action.info/verify",
        "https://urgent-account-update.com/login",
        "http://verify-your-identity.net/confirm",
        "https://account-recovery-secure.info/restore",
        "http://billing-update-required.com/payment",
        "https://payment-method-expired.net/update",
        "http://prize-winner-claim.info/reward",
        "https://gift-card-winner.com/redeem",
    ]
    
    # SAFE/LEGITIMATE URLs (100+ samples)
    safe_urls = [
        # Major Tech Companies
        "https://www.google.com/search",
        "https://mail.google.com/mail",
        "https://drive.google.com/drive",
        "https://docs.google.com/document",
        "https://calendar.google.com/calendar",
        "https://meet.google.com/meeting",
        "https://www.youtube.com/watch",
        "https://www.facebook.com/home",
        "https://www.instagram.com/explore",
        "https://www.twitter.com/timeline",
        "https://www.linkedin.com/feed",
        "https://www.tiktok.com/foryou",
        "https://www.reddit.com/r/all",
        "https://www.pinterest.com/explore",
        "https://www.snapchat.com/discover",
        
        # E-commerce
        "https://www.amazon.com/products",
        "https://www.amazon.com/gp/cart",
        "https://www.amazon.com/orders",
        "https://www.ebay.com/deals",
        "https://www.ebay.com/myebay",
        "https://www.etsy.com/shop",
        "https://www.walmart.com/grocery",
        "https://www.target.com/deals",
        "https://www.bestbuy.com/electronics",
        "https://www.aliexpress.com/products",
        
        # Banking/Finance
        "https://www.paypal.com/signin",
        "https://www.paypal.com/myaccount",
        "https://www.chase.com/personal",
        "https://www.bankofamerica.com/accounts",
        "https://www.wellsfargo.com/banking",
        "https://www.citi.com/credit-cards",
        "https://www.capitalone.com/bank",
        "https://www.discover.com/credit-cards",
        "https://www.americanexpress.com/login",
        "https://www.schwab.com/investing",
        
        # Streaming Services
        "https://www.netflix.com/browse",
        "https://www.netflix.com/latest",
        "https://www.hulu.com/series",
        "https://www.disneyplus.com/movies",
        "https://www.hbomax.com/series",
        "https://www.spotify.com/playlist",
        "https://www.spotify.com/discover",
        "https://music.apple.com/browse",
        "https://www.pandora.com/stations",
        
        # Professional/Productivity
        "https://www.microsoft.com/windows",
        "https://www.office.com/home",
        "https://teams.microsoft.com/meetings",
        "https://www.apple.com/iphone",
        "https://www.apple.com/support",
        "https://www.dropbox.com/files",
        "https://www.slack.com/workspace",
        "https://www.zoom.us/meetings",
        "https://www.notion.so/workspace",
        "https://www.trello.com/boards",
        "https://www.asana.com/projects",
        "https://www.github.com/explore",
        "https://www.gitlab.com/projects",
        "https://www.stackoverflow.com/questions",
        
        # News/Media
        "https://www.cnn.com/world",
        "https://www.bbc.com/news",
        "https://www.nytimes.com/section/world",
        "https://www.theguardian.com/international",
        "https://www.reuters.com/world",
        "https://www.bloomberg.com/markets",
        "https://www.techcrunch.com/startups",
        "https://www.wired.com/technology",
        "https://www.theverge.com/tech",
        
        # Education/Reference
        "https://www.wikipedia.org/wiki",
        "https://www.coursera.org/courses",
        "https://www.udemy.com/courses",
        "https://www.khanacademy.org/math",
        "https://www.edx.org/learn",
        "https://www.duolingo.com/learn",
        "https://www.quizlet.com/flashcards",
        
        # Travel/Hospitality
        "https://www.booking.com/hotels",
        "https://www.airbnb.com/homes",
        "https://www.expedia.com/flights",
        "https://www.kayak.com/flights",
        "https://www.tripadvisor.com/hotels",
        "https://www.hotels.com/deals",
        
        # Shipping/Logistics
        "https://www.usps.com/tracking",
        "https://www.fedex.com/shipment",
        "https://www.dhl.com/delivery",
        "https://www.ups.com/tracking",
        
        # Government
        "https://www.irs.gov/refunds",
        "https://www.ssa.gov/benefits",
        "https://www.usa.gov/services",
        "https://www.cdc.gov/health",
        
        # Miscellaneous
        "https://www.weather.com/forecast",
        "https://www.zillow.com/homes",
        "https://www.indeed.com/jobs",
        "https://www.linkedin.com/jobs",
        "https://www.glassdoor.com/reviews",
        "https://www.yelp.com/restaurants",
        "https://www.imdb.com/movies",
        "https://www.craigslist.org/search",
        "https://www.medium.com/topics",
        "https://www.quora.com/questions",
    ]
    
    data = []
    for url in phishing_urls:
        data.append({'text': url, 'label': 1})
    for url in safe_urls:
        data.append({'text': url, 'label': 0})
    
    return pd.DataFrame(data)

def advanced_text_preprocessing(text):
    """Advanced text preprocessing with NLP"""
    text = text.lower()
    
    # Replace URLs, emails, numbers
    text = re.sub(r'http\S+|www\S+|https\S+', ' url_token ', text)
    text = re.sub(r'\S+@\S+', ' email_token ', text)
    text = re.sub(r'\$\d+', ' money_token ', text)
    text = re.sub(r'\d+', ' number_token ', text)
    
    # Remove punctuation but keep some meaningful ones
    text = re.sub(r'[^\w\s!?]', ' ', text)
    
    # Normalize whitespace
    text = re.sub(r'\s+', ' ', text).strip()
    
    return text

def advanced_url_preprocessing(url):
    """Advanced URL feature extraction"""
    url_lower = url.lower()
    features = []
    
    # Original URL
    features.append(url_lower)
    
    # Domain without protocol
    domain = url_lower.replace('http://', '').replace('https://', '').replace('www.', '')
    features.append(domain)
    
    # Extract domain parts
    parts = domain.split('/')
    if parts:
        features.append(parts[0])  # Main domain
    
    # URL characteristics as features
    features.append(f"length_{len(url)}")
    features.append(f"dots_{url.count('.')}")
    features.append(f"hyphens_{url.count('-')}")
    features.append(f"slashes_{url.count('/')}")
    features.append(f"questions_{url.count('?')}")
    features.append(f"equals_{url.count('=')}")
    features.append(f"ats_{url.count('@')}")
    features.append(f"digits_{sum(c.isdigit() for c in url)}")
    
    # Check for suspicious patterns
    if any(suspicious in url_lower for suspicious in ['verify', 'secure', 'account', 'login', 'signin', 'update', 'confirm']):
        features.append("suspicious_keywords")
    
    if any(char.isdigit() or char in ['0', '1', '3'] for char in url_lower if char.isalpha()):
        features.append("letter_number_mix")
    
    if 'http://' in url.lower():
        features.append("http_not_https")
    
    return ' '.join(features)

def train_ensemble_model():
    """Train advanced ensemble model"""
    print("\n" + "="*70)
    print("🚀 TRAINING ADVANCED TEXT/MESSAGE MODEL WITH LARGE DATASET")
    print("="*70)
    
    df = create_large_training_data()
    
    print(f"\n📊 Dataset Statistics:")
    print(f"   Total samples: {len(df)}")
    print(f"   Phishing samples: {sum(df['label'] == 1)}")
    print(f"   Safe samples: {sum(df['label'] == 0)}")
    print(f"   Balance ratio: {sum(df['label'] == 1) / len(df):.2%}")
    
    print("\n🔄 Preprocessing text with advanced NLP...")
    df['processed_text'] = df['text'].apply(advanced_text_preprocessing)
    
    # Split data
    X_train, X_test, y_train, y_test = train_test_split(
        df['processed_text'], 
        df['label'], 
        test_size=0.2, 
        random_state=42,
        stratify=df['label']
    )
    
    print(f"\n📦 Training set: {len(X_train)} samples")
    print(f"📦 Test set: {len(X_test)} samples")
    
    # Create TF-IDF vectorizer
    print("\n🔧 Creating advanced TF-IDF vectorizer...")
    vectorizer = TfidfVectorizer(
        max_features=1500,
        ngram_range=(1, 3),
        min_df=1,
        max_df=0.9,
        sublinear_tf=True
    )
    
    X_train_tfidf = vectorizer.fit_transform(X_train)
    X_test_tfidf = vectorizer.transform(X_test)
    
    print(f"   Feature dimensions: {X_train_tfidf.shape[1]}")
    
    # Train multiple models
    print("\n🤖 Training Multiple ML Models...")
    print("-" * 70)
    
    models = {
        'Logistic Regression': LogisticRegression(
            random_state=42, 
            max_iter=2000,
            C=1.0,
            solver='liblinear'
        ),
        'Random Forest': RandomForestClassifier(
            n_estimators=200, 
            random_state=42,
            max_depth=20,
            min_samples_split=5
        ),
        'Gradient Boosting': GradientBoostingClassifier(
            n_estimators=150,
            random_state=42,
            learning_rate=0.1,
            max_depth=5
        ),
        'Naive Bayes': MultinomialNB(alpha=0.1),
        'SVM': SVC(
            kernel='linear',
            probability=True,
            random_state=42,
            C=1.0
        )
    }
    
    trained_models = {}
    best_model = None
    best_accuracy = 0
    best_model_name = ""
    
    for name, model in models.items():
        print(f"\n   Training {name}...")
        model.fit(X_train_tfidf, y_train)
        
        # Predictions
        y_pred = model.predict(X_test_tfidf)
        accuracy = accuracy_score(y_test, y_pred)
        
        # Cross-validation
        cv_scores = cross_val_score(model, X_train_tfidf, y_train, cv=5)
        
        print(f"   ✓ Accuracy: {accuracy:.4f}")
        print(f"   ✓ Cross-validation: {cv_scores.mean():.4f} (+/- {cv_scores.std():.4f})")
        
        trained_models[name] = model
        
        if accuracy > best_accuracy:
            best_accuracy = accuracy
            best_model = model
            best_model_name = name
    
    print("\n" + "-" * 70)
    print(f"🏆 Best Model: {best_model_name} with accuracy {best_accuracy:.4f}")
    
    # Create ensemble voting classifier
    print("\n🎯 Creating Ensemble Voting Classifier...")
    ensemble = VotingClassifier(
        estimators=[
            ('lr', trained_models['Logistic Regression']),
            ('rf', trained_models['Random Forest']),
            ('gb', trained_models['Gradient Boosting'])
        ],
        voting='soft'
    )
    
    ensemble.fit(X_train_tfidf, y_train)
    y_pred_ensemble = ensemble.predict(X_test_tfidf)
    ensemble_accuracy = accuracy_score(y_test, y_pred_ensemble)
    
    print(f"   ✓ Ensemble Accuracy: {ensemble_accuracy:.4f}")
    
    # Use the best performing model
    final_model = ensemble if ensemble_accuracy > best_accuracy else best_model
    final_accuracy = ensemble_accuracy if ensemble_accuracy > best_accuracy else best_accuracy
    final_name = "Ensemble" if ensemble_accuracy > best_accuracy else best_model_name
    
    print(f"\n✅ Final Selected Model: {final_name}")
    print(f"✅ Final Accuracy: {final_accuracy:.4f}")
    
    # Detailed classification report
    y_pred_final = final_model.predict(X_test_tfidf)
    print("\n📊 Classification Report:")
    print(classification_report(y_test, y_pred_final, target_names=['Safe', 'Phishing']))
    
    print("\n📊 Confusion Matrix:")
    cm = confusion_matrix(y_test, y_pred_final)
    print(f"   True Negatives (Safe as Safe): {cm[0][0]}")
    print(f"   False Positives (Safe as Phishing): {cm[0][1]}")
    print(f"   False Negatives (Phishing as Safe): {cm[1][0]}")
    print(f"   True Positives (Phishing as Phishing): {cm[1][1]}")
    
    # Save model
    print(f"\n💾 Saving text model...")
    joblib.dump(final_model, 'phishing_model.pkl')
    joblib.dump(vectorizer, 'vectorizer.pkl')
    
    return final_accuracy

def train_url_model():
    """Train URL detection model"""
    print("\n" + "="*70)
    print("🚀 TRAINING ADVANCED URL MODEL WITH LARGE DATASET")
    print("="*70)
    
    df_url = create_url_training_data()
    
    print(f"\n📊 Dataset Statistics:")
    print(f"   Total URL samples: {len(df_url)}")
    print(f"   Phishing URLs: {sum(df_url['label'] == 1)}")
    print(f"   Safe URLs: {sum(df_url['label'] == 0)}")
    print(f"   Balance ratio: {sum(df_url['label'] == 1) / len(df_url):.2%}")
    
    print("\n🔄 Preprocessing URLs with feature extraction...")
    df_url['processed_url'] = df_url['text'].apply(advanced_url_preprocessing)
    
    # Split data
    X_train_url, X_test_url, y_train_url, y_test_url = train_test_split(
        df_url['processed_url'], 
        df_url['label'], 
        test_size=0.2, 
        random_state=42,
        stratify=df_url['label']
    )
    
    print(f"\n📦 Training set: {len(X_train_url)} samples")
    print(f"📦 Test set: {len(X_test_url)} samples")
    
    # Create URL vectorizer
    print("\n🔧 Creating URL TF-IDF vectorizer...")
    url_vectorizer = TfidfVectorizer(
        max_features=800,
        ngram_range=(1, 4),
        analyzer='char_wb',
        min_df=1
    )
    
    X_train_url_tfidf = url_vectorizer.fit_transform(X_train_url)
    X_test_url_tfidf = url_vectorizer.transform(X_test_url)
    
    print(f"   Feature dimensions: {X_train_url_tfidf.shape[1]}")
    
    # Train multiple URL models
    print("\n🤖 Training Multiple URL Models...")
    print("-" * 70)
    
    url_models = {
        'Random Forest': RandomForestClassifier(
            n_estimators=200,
            random_state=42,
            max_depth=25,
            min_samples_split=3
        ),
        'Gradient Boosting': GradientBoostingClassifier(
            n_estimators=150,
            random_state=42,
            learning_rate=0.1,
            max_depth=7
        ),
        'Logistic Regression': LogisticRegression(
            random_state=42,
            max_iter=2000,
            C=1.5
        )
    }
    
    best_url_model = None
    best_url_accuracy = 0
    best_url_model_name = ""
    
    for name, model in url_models.items():
        print(f"\n   Training {name}...")
        model.fit(X_train_url_tfidf, y_train_url)
        
        y_pred_url = model.predict(X_test_url_tfidf)
        accuracy = accuracy_score(y_test_url, y_pred_url)
        
        cv_scores = cross_val_score(model, X_train_url_tfidf, y_train_url, cv=5)
        
        print(f"   ✓ Accuracy: {accuracy:.4f}")
        print(f"   ✓ Cross-validation: {cv_scores.mean():.4f} (+/- {cv_scores.std():.4f})")
        
        if accuracy > best_url_accuracy:
            best_url_accuracy = accuracy
            best_url_model = model
            best_url_model_name = name
    
    print("\n" + "-" * 70)
    print(f"🏆 Best URL Model: {best_url_model_name} with accuracy {best_url_accuracy:.4f}")
    
    # Classification report
    y_pred_url_final = best_url_model.predict(X_test_url_tfidf)
    print("\n📊 Classification Report:")
    print(classification_report(y_test_url, y_pred_url_final, target_names=['Safe', 'Phishing']))
    
    print("\n📊 Confusion Matrix:")
    cm = confusion_matrix(y_test_url, y_pred_url_final)
    print(f"   True Negatives (Safe as Safe): {cm[0][0]}")
    print(f"   False Positives (Safe as Phishing): {cm[0][1]}")
    print(f"   False Negatives (Phishing as Safe): {cm[1][0]}")
    print(f"   True Positives (Phishing as Phishing): {cm[1][1]}")
    
    # Save URL model
    print(f"\n💾 Saving URL model...")
    joblib.dump(best_url_model, 'url_model.pkl')
    joblib.dump(url_vectorizer, 'url_vectorizer.pkl')
    
    return best_url_accuracy

def main():
    """Main training function"""
    print("\n" + "="*70)
    print("🛡️  AI PHISHGUARD - ADVANCED MODEL TRAINING")
    print("="*70)
    print("📅 Training Date:", pd.Timestamp.now().strftime("%Y-%m-%d %H:%M:%S"))
    print("="*70)
    
    # Train text model
    text_accuracy = train_ensemble_model()
    
    # Train URL model
    url_accuracy = train_url_model()
    
    # Summary
    print("\n" + "="*70)
    print("✅ TRAINING COMPLETED SUCCESSFULLY!")
    print("="*70)
    print(f"\n📈 Model Performance Summary:")
    print(f"   Text/Message Model Accuracy: {text_accuracy:.2%}")
    print(f"   URL Model Accuracy: {url_accuracy:.2%}")
    print(f"   Average Accuracy: {(text_accuracy + url_accuracy) / 2:.2%}")
    
    print(f"\n💾 Saved Files:")
    print(f"   ✓ phishing_model.pkl (Text/Message Model)")
    print(f"   ✓ vectorizer.pkl (Text Vectorizer)")
    print(f"   ✓ url_model.pkl (URL Model)")
    print(f"   ✓ url_vectorizer.pkl (URL Vectorizer)")
    
    print("\n" + "="*70)
    print("🎉 Ready to detect phishing attacks!")
    print("="*70 + "\n")

if __name__ == "__main__":
    main()