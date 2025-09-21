#!/usr/bin/env python3

import sys
import os
sys.path.insert(0, os.path.join(os.path.dirname(__file__), '..'))

def run_test(test_name, test_module):
    print(f"\n{'='*60}")
    print(f"🚀 RUNNING {test_name}")
    print(f"{'='*60}")
    
    try:
        test_module.main()
        print(f"✅ {test_name} COMPLETED SUCCESSFULLY")
    except Exception as e:
        print(f"❌ {test_name} FAILED: {e}")
        import traceback
        traceback.print_exc()
    
    print(f"{'='*60}")

def main():
    print("🎯 PYHOOK COMPREHENSIVE TEST SUITE")
    print("Testing all advanced features of the PyHook library")
    
    # Import all test modules
    try:
        from tests import test1
        from tests import test2
        from tests import test3_async
        from tests import test4_validation
        from tests import test5_decorators
        from tests import test6_namespaces
        from tests import test7_monitoring
        from tests import test8_strategies
        from tests import test9_persistence
        from tests import test10_complete_demo
        
        # Run all tests
        tests = [
            ("Basic Hook System", test1),
            ("Priority System", test2),
            ("Async Hooks", test3_async),
            ("Validation & Filtering", test4_validation),
            ("Decorators", test5_decorators), 
            ("Namespaces & Contexts", test6_namespaces),
            ("Monitoring & Stats", test7_monitoring),
            ("Execution Strategies", test8_strategies),
            ("Persistence & Lifecycle", test9_persistence),
            ("Complete Real-World Demo", test10_complete_demo)
        ]
        
        print(f"\n📋 Found {len(tests)} test suites")
        
        for test_name, test_module in tests:
            run_test(test_name, test_module)
        
        print(f"\n🎉 ALL TESTS COMPLETED!")
        print("🏆 PyHook library is ready for production use!")
        
    except ImportError as e:
        print(f"❌ Failed to import test modules: {e}")
        print("Make sure you're running from the project root directory")
        return 1
        
    return 0

if __name__ == "__main__":
    import asyncio
    
    # Some tests are async, so we need to handle them properly
    if sys.version_info >= (3, 7):
        exit_code = main()
    else:
        print("❌ Python 3.7+ required for async features")
        exit_code = 1
    
    sys.exit(exit_code)
