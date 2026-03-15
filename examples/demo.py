### i use ai to generate this part ###

#!/usr/bin/env python3
"""
恋爱匹配系统 - 演示程序 Love Matching System - Demo Program

这个文件展示了系统的核心功能和使用方法
This file demonstrates the core functions and usage methods of the system

适合快速了解和测试系统
Suitable for quickly understanding and testing the system
"""

# ==================== 导入模块 Import Modules ====================
import sys    # 系统相关功能 System related functions
import os     # 操作系统接口 Operating system interface

# 添加项目根目录到Python路径，这样可以直接导入模块
# Add project root directory to Python path so modules can be imported directly
# 这确保了我们可以从任何位置运行演示程序
# This ensures we can run the demo program from any location
sys.path.append(os.path.dirname(os.path.dirname(__file__)))
# 解析：os.path.dirname(__file__) 获取当前文件所在目录
#       再次dirname获取上一级目录（项目根目录）
#       sys.path.append() 添加到Python搜索路径
# Parse: os.path.dirname(__file__) gets directory of current file
#        dirname again gets parent directory (project root)
#        sys.path.append() adds to Python search path

# 从我们的项目模块导入类 Import classes from our project modules
from matching_core import DimensionPriorityMatcher, User
from data_manager import DataManager


def demo_basic_matching():
    """基础匹配演示 Basic Matching Demonstration"""
    print("🚀 恋爱匹配系统演示 Love Matching System Demonstration")
    print("=" * 60)
    
    # ==================== 步骤1：初始化系统 ====================
    # ==================== Step 1: Initialize System ====================
    print("🔄 初始化系统... Initializing system...")
    
    # 创建数据管理器，指定演示数据文件
    # Create data manager, specify demo data file
    data_manager = DataManager("data/demo_users.json")
    # 创建匹配器 Create matcher
    matcher = DimensionPriorityMatcher()
    
    # ==================== 步骤2：创建示例用户 ====================
    # ==================== Step 2: Create Example Users ====================
    print("🎨 创建示例用户... Creating example users...")
    
    # 从data_manager获取示例用户 Get example users from data_manager
    users = data_manager.create_sample_users()  # 返回User对象列表 Returns list of User objects
    
    # 将每个用户添加到匹配器 Add each user to matcher
    for user in users:  # 遍历users列表 Iterate through users list
        matcher.add_user(user)  # 调用add_user方法 Call add_user method
    
    print(f"✅ 系统准备完成！共有 {len(users)} 个用户")
    print(f"✅ System ready! Total {len(users)} users")
    
    # ==================== 演示1：显示用户信息 ====================
    # ==================== Demo 1: Display User Information ====================
    print("\n" + "=" * 50)
    print("👥 用户信息概览 User Information Overview")
    print("=" * 50)
    
    # 遍历所有用户并显示基本信息
    # Iterate through all users and display basic information
    for user in users:  # user是当前循环的User对象 user is current User object
        print(f"👤 {user.name}:")
        print(f"   🎯 核心维度 Core Dimensions: {user.priority_settings['core']}")
        print(f"   📊 重要维度 Important Dimensions: {user.priority_settings['important']}")
        print(f"   📝 用户ID User ID: {user.user_id}")
        print()  # 空行 Blank line
    
    # ==================== 演示2：为每个用户演示匹配 ====================
    # ==================== Demo 2: Demonstrate Matching for Each User ====================
    print("\n" + "=" * 50)
    print("🎯 开始匹配演示 Starting Matching Demonstration")
    print("=" * 50)
    
    # 为每个用户寻找匹配 Find matches for each user
    for target_user in users:  # target_user是当前要找匹配的用户 target_user is current user looking for match
        print(f"\n🔍 为 {target_user.name} 寻找匹配: Looking for matches for {target_user.name}:")
        print(f"   核心维度 Core Dimensions: {target_user.priority_settings['core']}")
        print(f"   重要维度 Important Dimensions: {target_user.priority_settings['important']}")
        
        # 调用匹配器寻找最佳匹配 Call matcher to find best matches
        matches = matcher.find_matches(target_user, top_k=2)
        # find_matches返回列表，每个元素是(匹配用户, 兼容性结果, 匹配分数)
        # find_matches returns list, each element is (match_user, compatibility, match_score)
        
        if matches:  # 如果找到匹配 If matches found
            # 遍历匹配结果，i从1开始计数
            # Iterate through match results, i starts counting from 1
            for i, (match_user, compatibility, score) in enumerate(matches, 1):
                # enumerate()给列表添加索引 enumerate() adds index to list
                # (match_user, compatibility, score)解包三元组 Unpack triple
                
                # 统计匹配质量 Calculate match quality
                # 计算A级（完美匹配）的数量 Count number of A levels (perfect matches)
                total_A = sum(1 for category in compatibility.values() 
                             for level in category.values() if level == 'A')
                # 计算总维度数 Calculate total number of dimensions
                total_dims = sum(len(category) for category in compatibility.values())
                
                print(f"   🏅 第{i}名 Rank {i}: {match_user.name}")
                print(f"     匹配分数 Match Score: {score}")
                print(f"     完美契合 Perfect Match: {total_A}/{total_dims} 个维度 dimensions")
                
                # 显示核心维度匹配情况 Display core dimension matching
                # 创建格式化的字符串列表 Create formatted string list
                core_matches = [f"{dim}({level})" for dim, level in compatibility['core'].items()]
                # 列表推导式：对每个核心维度的(键,值)对创建字符串
                # List comprehension: create string for each (key,value) pair of core dimensions
                print(f"     核心维度 Core Dimensions: {', '.join(core_matches)}")
                # ', '.join()用逗号连接列表元素 Join list elements with commas
        else:
            print("   😔 无合适匹配 No suitable matches found")
        
        print("-" * 40)  # 分隔线 Separator line


def demo_algorithm_details():
    """算法细节演示 Algorithm Details Demonstration"""
    print("\n" + "=" * 50)
    print("🔧 算法细节演示 Algorithm Details Demonstration")
    print("=" * 50)
    
    # ==================== 创建测试用户 ====================
    # ==================== Create Test Users ====================
    print("创建测试用户... Creating test users...")
    
    # 创建用户1：算法演示用户A
    # Create User 1: Algorithm Demo User A
    user1 = User(  # 调用User构造函数 Call User constructor
        user_id="TEST01",
        name="算法演示用户A_AlgorithmDemoUserA",
        dimension_values={
            # 中英结合维度键名 Bilingual dimension keys
            '婚姻态度_MarriageAttitude': 4,  # 3年内结婚 Get married within 3 years
            '生育意愿_FertilityDesire': 4,   # 2个孩子 2 children
            '忠诚边界_LoyaltyBoundary': 3,   # 仅身心忠诚 Only mind and body loyalty
            '生活节奏_LivingPace': 2,       # 偏早睡 Prefer early sleep
            '清洁习惯_CleaningHabit': 3,     # 基本整洁 Basic tidiness
            '储蓄率_SavingRate': 3,         # 中等储蓄 Medium savings
            '陪伴需求_CompanionshipNeed': 3, # 每周2-3次 2-3 times a week
            '工作强度_WorkIntensity': 2,     # 偶尔加班 Occasionally overtime
            '兴趣爱好_HobbiesInterests': [1, 3, 5],  # 运动、旅行、影视 Sports, travel, films/TV
            '学历_EducationLevel': 3,       # 本科 Undergraduate
            '沟通频率_CommunicationFrequency': 3, # 半天内回复 Reply within half day
            '冲突处理_ConflictResolution': 4  # 当天主动沟通 Proactively communicate same day
        },
        priority_settings={
            'core': ['婚姻态度_MarriageAttitude', '生育意愿_FertilityDesire'],
            'important': ['生活节奏_LivingPace', '储蓄率_SavingRate']
        }
    )
    
    # 创建用户2：算法演示用户B（包含特殊场景）
    # Create User 2: Algorithm Demo User B (contains special scenarios)
    user2 = User(
        user_id="TEST02", 
        name="算法演示用户B_AlgorithmDemoUserB",
        dimension_values={
            '婚姻态度_MarriageAttitude': 2,  # 随缘 - 这会触发特殊处理 Go with flow - triggers special handling
            '生育意愿_FertilityDesire': 4,   # 2个孩子 2 children
            '忠诚边界_LoyaltyBoundary': 3,
            '生活节奏_LivingPace': 2, 
            '清洁习惯_CleaningHabit': 3, 
            '储蓄率_SavingRate': 3, 
            '陪伴需求_CompanionshipNeed': 3, 
            '工作强度_WorkIntensity': 2,
            '兴趣爱好_HobbiesInterests': [1, 3, 7],  # 有2个共同兴趣 Has 2 common interests
            '学历_EducationLevel': 3, 
            '沟通频率_CommunicationFrequency': 3, 
            '冲突处理_ConflictResolution': 4
        },
        priority_settings={
            'core': ['婚姻态度_MarriageAttitude', '生育意愿_FertilityDesire'],
            'important': ['生活节奏_LivingPace', '储蓄率_SavingRate']
        }
    )
    
    # 创建匹配器并添加用户 Create matcher and add users
    matcher = DimensionPriorityMatcher()
    matcher.add_user(user1)
    matcher.add_user(user2)
    
    print("✅ 测试用户创建完成 Test users created successfully")
    print(f"用户A User A: {user1.name}, 核心维度 Core Dimensions: {user1.priority_settings['core']}")
    print(f"用户B User B: {user2.name}, 核心维度 Core Dimensions: {user2.priority_settings['core']}")
    
    # ==================== 演示匹配过程 ====================
    # ==================== Demonstrate Matching Process ====================
    print("\n🎯 开始详细匹配过程演示... Starting detailed matching process demonstration...")
    
    # 计算两个用户的兼容性 Calculate compatibility between two users
    compatibility = matcher.calculate_compatibility(user1, user2)
    
    if compatibility:  # 如果兼容性计算成功（没有核心C级）
        print("\n✅ 匹配成功！生成详细报告... Match successful! Generating detailed report...")
        
        # 生成详细匹配报告 Generate detailed match report
        report = matcher.generate_match_report(user1, user2, compatibility)
        print(report)  # 打印报告 Print report
    else:
        print("\n❌ 匹配失败：核心维度冲突 Match failed: Core dimension conflict")


def demo_conflict_scenario():
    """冲突场景演示 Conflict Scenario Demonstration"""
    print("\n" + "=" * 50)
    print("⚡ 冲突场景演示 Conflict Scenario Demonstration")
    print("=" * 50)
    
    print("创建有冲突的用户... Creating users with conflicts...")
    
    # ==================== 用户A：传统型用户 ====================
    # ==================== User A: Traditional User ====================
    userA = User(
        user_id="CONF01",
        name="传统型用户_TraditionalUser",
        dimension_values={
            '婚姻态度_MarriageAttitude': 5,  # 1年内结婚 Get married within 1 year
            '生育意愿_FertilityDesire': 5,   # 2个以上孩子 More than 2 children
            '忠诚边界_LoyaltyBoundary': 4,   # 零容忍 Zero tolerance
            '生活节奏_LivingPace': 2, 
            '清洁习惯_CleaningHabit': 3, 
            '储蓄率_SavingRate': 3, 
            '陪伴需求_CompanionshipNeed': 3, 
            '工作强度_WorkIntensity': 2,
            '兴趣爱好_HobbiesInterests': [1, 3, 5], 
            '学历_EducationLevel': 3, 
            '沟通频率_CommunicationFrequency': 3, 
            '冲突处理_ConflictResolution': 4
        },
        priority_settings={
            'core': ['婚姻态度_MarriageAttitude', '生育意愿_FertilityDesire'],
            'important': ['忠诚边界_LoyaltyBoundary', '生活节奏_LivingPace']
        }
    )
    
    # ==================== 用户B：前卫型用户 ====================
    # ==================== User B: Progressive User ====================
    userB = User(
        user_id="CONF02",
        name="前卫型用户_ProgressiveUser", 
        dimension_values={
            '婚姻态度_MarriageAttitude': 1,  # 坚决不婚 Firmly no marriage
            '生育意愿_FertilityDesire': 1,   # 坚决丁克 Firmly childfree
            '忠诚边界_LoyaltyBoundary': 1,   # 开放式关系 Open relationship
            '生活节奏_LivingPace': 2, 
            '清洁习惯_CleaningHabit': 3, 
            '储蓄率_SavingRate': 3, 
            '陪伴需求_CompanionshipNeed': 3, 
            '工作强度_WorkIntensity': 2,
            '兴趣爱好_HobbiesInterests': [1, 3, 5], 
            '学历_EducationLevel': 3, 
            '沟通频率_CommunicationFrequency': 3, 
            '冲突处理_ConflictResolution': 4
        },
        priority_settings={
            'core': ['婚姻态度_MarriageAttitude', '生育意愿_FertilityDesire'],
            'important': ['忠诚边界_LoyaltyBoundary', '生活节奏_LivingPace']
        }
    )
    
    # 创建匹配器并添加用户 Create matcher and add users
    matcher = DimensionPriorityMatcher()
    matcher.add_user(userA)
    matcher.add_user(userB)
    
    print("✅ 冲突用户创建完成 Conflict users created successfully")
    print(f"用户A User A: {userA.name}")
    print(f"   婚姻态度 Marriage Attitude: 1年内结婚 Get married within 1 year")
    print(f"   生育意愿 Fertility Desire: 2个以上孩子 More than 2 children")
    print(f"用户B User B: {userB.name}")
    print(f"   婚姻态度 Marriage Attitude: 坚决不婚 Firmly no marriage")
    print(f"   生育意愿 Fertility Desire: 坚决丁克 Firmly childfree")
    
    print("\n🎯 开始冲突匹配测试... Starting conflict matching test...")
    
    # 测试冲突用户的匹配 Test matching for conflict users
    compatibility = matcher.calculate_compatibility(userA, userB)
    
    if compatibility is None:  # 如果返回None（硬性过滤器淘汰）
        print("❌ 匹配失败：核心维度出现C级冲突，直接淘汰")
        print("❌ Match failed: C-level conflict in core dimensions, directly eliminated")
        print("💡 这说明硬性过滤器正常工作，避免了根本性冲突的匹配")
        print("💡 This shows hard filter works correctly, avoiding matches with fundamental conflicts")
    else:
        print("⚠️  意外：冲突用户竟然匹配成功了")
        print("⚠️  Unexpected: Conflict users actually matched successfully")


# ==================== 主程序入口 Main Program Entry ====================
if __name__ == "__main__":
    try:  # 尝试执行主程序，捕获任何异常
        print("💕 恋爱匹配系统演示程序 Love Matching System Demo Program")
        print("本程序展示系统的核心功能和算法 This program demonstrates core functions and algorithms")
        print("=" * 60)
        
        # ==================== 运行各个演示 ====================
        # ==================== Run Each Demonstration ====================
        
        # 1. 基础匹配演示 1. Basic matching demonstration
        demo_basic_matching()
        
        # 2. 算法细节演示 2. Algorithm details demonstration
        demo_algorithm_details()
        
        # 3. 冲突场景演示 3. Conflict scenario demonstration
        demo_conflict_scenario()
        
        print("\n" + "=" * 60)
        print("🎉 所有演示完成！ All demonstrations completed!")
        print("💡 要使用完整功能，请运行 main.py")
        print("💡 For full functionality, please run main.py")
        print("=" * 60)
        
    except Exception as e:  # 捕获所有异常 Catch all exceptions
        print(f"❌ 演示程序出现错误: {e}")
        print(f"❌ Demo program encountered error: {e}")
        print("💡 建议: 检查项目结构是否正确，依赖包是否安装")
        print("💡 Suggestion: Check if project structure is correct, dependencies installed")
        print("💡 常见问题: 确保从项目根目录运行程序")
        print("💡 Common issue: Ensure running program from project root directory")