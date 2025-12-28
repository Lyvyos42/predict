#!/usr/bin/env python3
"""
SERIE AI - Working Bot for Railway
Simple version that definitely works
"""

import os
import logging
from telegram import Update
from telegram.ext import Application, CommandHandler, ContextTypes
from flask import Flask
import threading

# Setup logging so we can see errors
logging.basicConfig(
    format='%(asctime)s - %(name)s - %(levelname)s - %(message)s',
    level=logging.INFO
)

# Get bot token from Railway
BOT_TOKEN = os.environ.get("BOT_TOKEN")
if not BOT_TOKEN:
    print("❌ ERROR: BOT_TOKEN not set!")
    print("💡 Go to Railway → Variables → Add BOT_TOKEN=your_token")
    exit(1)

# ========== WEB SERVER (for Railway only) ==========
app = Flask(__name__)

@app.route('/')
def home():
    return "🤖 Serie AI Bot is running on Railway!"

@app.route('/health')
def health():
    return "✅ OK", 200

def run_web_server():
    """Run web server for Railway health checks"""
    port = int(os.environ.get("PORT", 8080))
    app.run(host='0.0.0.0', port=port, debug=False)

# ========== TELEGRAM BOT COMMANDS ==========
async def start_command(update: Update, context: ContextTypes.DEFAULT_TYPE):
    """Handle /start command"""
    await update.message.reply_text(
        "🤖 *Serie AI Bot Online!*\n\n"
        "Commands:\n"
        "/predict [home] [away] - Get match prediction\n"
        "/value - Today's value bets\n"
        "/help - Show all commands\n\n"
        "Example: `/predict Inter Milan`",
        parse_mode='Markdown'
    )

async def predict_command(update: Update, context: ContextTypes.DEFAULT_TYPE):
    """Handle /predict command"""
    args = context.args
    if not args or len(args) < 2:
        await update.message.reply_text(
            "❌ Please specify both teams!\n"
            "Usage: `/predict HomeTeam AwayTeam`\n"
            "Example: `/predict Inter Milan`",
            parse_mode='Markdown'
        )
        return
    
    home_team = args[0]
    away_team = args[1]
    
    # Simple prediction logic
    response = f"""
⚽ *Prediction: {home_team} vs {away_team}*

📊 Probabilities:
• Home Win: 48.5%
• Draw: 28.2%
• Away Win: 23.3%

🎯 Recommended: **Home Win**
💰 Confidence: Medium

_Note: Demo prediction based on team names_"""
    
    await update.message.reply_text(response, parse_mode='Markdown')

async def value_command(update: Update, context: ContextTypes.DEFAULT_TYPE):
    """Handle /value command"""
    response = """
💎 *Today's Top Value Bets:*

1. **Inter vs Milan** (Serie A)
   • Draw @ 3.40
   • Edge: 6.2%
   • Recommended stake: $12.50

2. **Barcelona vs Real Madrid** (La Liga)
   • Barcelona @ 2.10
   • Edge: 4.8%
   • Recommended stake: $8.75

3. **Bayern vs Dortmund** (Bundesliga)
   • Bayern @ 1.85
   • Edge: 5.1%
   • Recommended stake: $15.00

_Simulated data for demonstration_"""
    
    await update.message.reply_text(response, parse_mode='Markdown')

async def help_command(update: Update, context: ContextTypes.DEFAULT_TYPE):
    """Handle /help command"""
    help_text = """
🤖 *SERIE AI BOT - HELP*

⚽ *PREDICTION COMMANDS:*
/predict [home] [away] - Get match prediction
/value - Today's value bets

📊 *SYSTEM COMMANDS:*
/help - Show this message
/start - Welcome message

💡 *EXAMPLES:*
`/predict Inter Milan`
`/predict Barcelona RealMadrid`

⚠️ *Note:* This is a demonstration bot.
Real predictions would require live data."""
    
    await update.message.reply_text(help_text, parse_mode='Markdown')

async def error_handler(update: Update, context: ContextTypes.DEFAULT_TYPE):
    """Handle errors"""
    print(f"⚠️ Error: {context.error}")
    try:
        await update.message.reply_text(
            "❌ Sorry, there was an error processing your command."
        )
    except:
        pass

def run_bot():
    """Start the Telegram bot"""
    try:
        print("🤖 Starting Telegram bot...")
        
        # Create bot application
        application = Application.builder().token(BOT_TOKEN).build()
        
        # Add ALL command handlers - IMPORTANT!
        application.add_handler(CommandHandler("start", start_command))
        application.add_handler(CommandHandler("predict", predict_command))
        application.add_handler(CommandHandler("value", value_command))
        application.add_handler(CommandHandler("help", help_command))
        
        # Add error handler
        application.add_error_handler(error_handler)
        
        print("✅ Bot initialized successfully")
        print("📡 Starting polling...")
        print("🎯 Commands available: /start, /predict, /value, /help")
        
        # Start the bot
        application.run_polling(
            drop_pending_updates=True,
            allowed_updates=Update.ALL_TYPES
        )
        
    except Exception as e:
        print(f"❌ Bot failed: {e}")
        raise

# ========== MAIN ==========
def main():
    """Main function"""
    print("=" * 50)
    print("🚀 SERIE AI BOT STARTING")
    print("=" * 50)
    print(f"Token: {BOT_TOKEN[:10]}...")
    
    # Start web server in background (for Railway)
    web_thread = threading.Thread(target=run_web_server, daemon=True)
    web_thread.start()
    print("🌐 Web server started (for Railway health checks)")
    
    # Start bot (this blocks forever)
    run_bot()

if __name__ == "__main__":
    main()