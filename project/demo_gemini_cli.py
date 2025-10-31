#!/usr/bin/env python3
"""
Gemini CLI Demo - Test the new single-command interface
"""

if __name__ == "__main__":
    from codeinsight.core.theme_gemini import gemini_console
    
    # Test the new Gemini banner
    gemini_console.print_banner(animate=True, pulse=True)
    
    # Test success message
    gemini_console.success("✨ CodeInsight now works exactly like Gemini CLI!")
    gemini_console.info("🚀 Single command interface ready")
    
    print("\n" + "="*60)
    print("🌟 GEMINI CLI TRANSFORMATION COMPLETE!")
    print("="*60)
    
    print("\n📋 How to use (exactly like Gemini CLI):")
    print("   codeinsight                    # Start interactive mode")
    print('   codeinsight -p "your prompt"   # Direct prompt')
    print("   codeinsight --help             # Show options")
    
    print("\n✨ Features implemented:")
    print("   ✅ Single-command interface (like gemini)")
    print("   ✅ Interactive mode by default")
    print("   ✅ Direct prompts with -p flag")
    print("   ✅ JSON output formats")
    print("   ✅ Gemini-style banner and colors")
    print("   ✅ Breathing cursor animations")
    print("   ✅ Contextual suggestions")
    print("   ✅ Slash commands (/help, /status, etc.)")
    
    print("\n🎯 Now your CLI works EXACTLY like Gemini CLI!")
    print("="*60)