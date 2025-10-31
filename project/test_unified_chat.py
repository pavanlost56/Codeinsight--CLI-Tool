"""
Test script for CodeInsight v2.0 unified chat components.
Run this to verify all modules are working correctly.
"""

import sys
from pathlib import Path

# Add parent directory to path
sys.path.insert(0, str(Path(__file__).parent))

def test_imports():
    """Test that all modules can be imported."""
    print("🧪 Testing imports...")
    
    try:
        from codeinsight.core.themes import get_theme, list_themes, FRAPPE, MOCHA, MACCHIATO
        print("  ✅ themes.py")
    except Exception as e:
        print(f"  ❌ themes.py: {e}")
        return False
    
    try:
        from codeinsight.core.llm_adapter import LLMAdapter, get_llm_adapter
        print("  ✅ llm_adapter.py")
    except Exception as e:
        print(f"  ❌ llm_adapter.py: {e}")
        return False
    
    try:
        from codeinsight.core.router import CommandRouter
        print("  ✅ router.py")
    except Exception as e:
        print(f"  ❌ router.py: {e}")
        return False
    
    try:
        from codeinsight.shell import UnifiedChatShell, start_unified_chat
        print("  ✅ shell.py")
    except Exception as e:
        print(f"  ❌ shell.py: {e}")
        return False
    
    try:
        from codeinsight.cli_v2 import main
        print("  ✅ cli_v2.py")
    except Exception as e:
        print(f"  ❌ cli_v2.py: {e}")
        return False
    
    return True


def test_themes():
    """Test theme functionality."""
    print("\n🎨 Testing themes...")
    
    from codeinsight.core.themes import get_theme, list_themes
    
    themes = list_themes()
    print(f"  Available themes: {themes}")
    
    for theme_name in themes:
        theme = get_theme(theme_name)
        print(f"  ✅ {theme_name}: {theme.primary}")
    
    return True


def test_llm_adapter():
    """Test LLM adapter initialization."""
    print("\n🤖 Testing LLM adapter...")
    
    from codeinsight.core.llm_adapter import get_llm_adapter
    from rich.console import Console
    
    console = Console()
    llm = get_llm_adapter(console=console)
    
    # Check connection (don't fail if Ollama isn't running)
    connected = llm.check_connection()
    if connected:
        print("  ✅ Connected to Ollama")
        models = llm.get_available_models()
        print(f"  ✅ Found {len(models)} models: {', '.join(models[:3])}")
    else:
        print("  ⚠️  Ollama not running (this is okay for testing imports)")
    
    return True


def test_router():
    """Test command router."""
    print("\n🔀 Testing command router...")
    
    from codeinsight.core.router import CommandRouter
    from codeinsight.core.llm_adapter import get_llm_adapter
    from rich.console import Console
    
    console = Console()
    llm = get_llm_adapter(console=console)
    router = CommandRouter(llm, console)
    
    # Test command detection
    assert router.is_command("/model")
    assert router.is_command("/theme mocha")
    assert not router.is_command("hello world")
    
    print("  ✅ Command detection works")
    print("  ✅ Router initialized with all commands")
    
    return True


def test_shell():
    """Test shell initialization (don't actually run it)."""
    print("\n💬 Testing shell initialization...")
    
    from codeinsight.shell import UnifiedChatShell
    
    shell = UnifiedChatShell()
    
    assert shell.theme_name in ["frappe", "mocha", "macchiato"]
    print(f"  ✅ Shell initialized with theme: {shell.theme_name}")
    print(f"  ✅ Default model: {shell.model}")
    
    return True


def test_cli():
    """Test CLI entry point."""
    print("\n🚀 Testing CLI entry point...")
    
    from codeinsight.cli_v2 import main
    
    # Just verify it's importable and callable
    assert callable(main)
    print("  ✅ CLI entry point is callable")
    
    return True


def main_test():
    """Run all tests."""
    print("=" * 60)
    print("CodeInsight v2.0 — Component Tests")
    print("=" * 60)
    
    tests = [
        test_imports,
        test_themes,
        test_llm_adapter,
        test_router,
        test_shell,
        test_cli,
    ]
    
    passed = 0
    failed = 0
    
    for test in tests:
        try:
            if test():
                passed += 1
            else:
                failed += 1
        except Exception as e:
            print(f"\n  ❌ Test failed with exception: {e}")
            failed += 1
    
    print("\n" + "=" * 60)
    print(f"Results: {passed} passed, {failed} failed")
    print("=" * 60)
    
    if failed == 0:
        print("\n✅ All tests passed! CodeInsight v2.0 is ready to use.")
        print("\nRun 'codeinsight' to start the unified chat!")
    else:
        print("\n⚠️  Some tests failed. Please check the errors above.")
        return False
    
    return True


if __name__ == "__main__":
    success = main_test()
    sys.exit(0 if success else 1)
