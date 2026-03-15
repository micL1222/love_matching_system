### this part i use ai to generate ###


"""
配置文件：定义所有维度的选项和匹配规则
Configuration file: Define all dimension options and matching rules

这个文件包含了恋爱匹配系统的所有核心配置：
This file contains all core configurations for the love matching system:

1. 每个维度的可选选项及其对应的数字编码
   Optional options for each dimension and their corresponding numeric encoding
2. 每个维度的匹配阈值规则
   Matching threshold rules for each dimension  
3. 维度分类（核心/重要/次要）
   Dimension classification (core/important/secondary)
"""

# ==================== 维度选项映射 ====================
# ==================== Dimension Options Mapping ====================

# DIMENSION_OPTIONS 是一个全局字典常量
# DIMENSION_OPTIONS is a global dictionary constant
DIMENSION_OPTIONS = {
    # ==================== 核心必选维度 Core Required Dimensions ====================
    '婚姻态度_MarriageAttitude': {
        'options': {
            '坚决不婚_NoMarriage': 1,      # 编码为1 Encoded as 1
            '随缘_GoWithFlow': 2,          # 编码为2 - 表示可以妥协 Encoded as 2 - indicates compromise possible
            '短期恋爱_ShortTerm': 3,       # 编码为3 Encoded as 3
            '3年内结婚_3Years': 4,         # 编码为4 Encoded as 4  
            '1年内结婚_1Year': 5           # 编码为5 Encoded as 5
        },
        'type': 'single',       # 单选项维度 Single-option dimension
        'A_threshold': 0,       # 差异值≤0时评为A级（完全一致） Rated A when difference ≤ 0 (完全一致)
        'C_threshold': 2        # 差异值≥2时评为C级（重大冲突） Rated C when difference ≥ 2 (重大冲突)
    },
    
    '生育意愿_FertilityDesire': {
        'options': {
            '坚决丁克_ChildFree': 1,       # 不要孩子 Don't want children
            '随缘_GoWithFlow': 2,           # 可以要也可以不要 Can have or not have
            '1个孩子_1Child': 3,           # 想要1个孩子 Want 1 child
            '2个孩子_2Children': 4,        # 想要2个孩子 Want 2 children
            '2个以上_MoreThan2': 5         # 想要2个以上孩子 Want more than 2 children
        },
        'type': 'single',       # 单选项 Single option
        'A_threshold': 0,       # 数值，差异为0时是A级 Numeric value, A when difference is 0
        'C_threshold': 2        # 数值，差异≥2时是C级 Numeric value, C when difference ≥ 2
    },
    
    '忠诚边界_LoyaltyBoundary': {
        'options': {
            '开放式关系_OpenRelationship': 1,      # 可以接受多段关系 Can accept multiple relationships
            '接受精神暧昧_EmotionalAffair': 2,     # 可以接受精神出轨 Can accept emotional affairs
            '仅身心忠诚_FullLoyalty': 3,          # 要求身心都忠诚 Require both physical and emotional loyalty
            '零容忍_ZeroTolerance': 4             # 极其严格的忠诚要求 Extremely strict loyalty requirements
        },
        'type': 'single',       # 字符串，表示类型 String, indicates type
        'A_threshold': 0,       # 整数，A级阈值 Integer, A-level threshold
        'C_threshold': 2        # 整数，C级阈值 Integer, C-level threshold
    },
    
    # ==================== 重要适配维度 Important Adaptation Dimensions ====================
    '生活节奏_LivingPace': {
        'options': {
            '早睡早起_EarlyBird': 1,               # 很规律的健康作息 Very regular healthy schedule
            '偏早睡_EarlySleep': 2,                # 比较规律 Relatively regular
            '居中_Normal': 3,                       # 正常年轻人作息 Normal young people's schedule
            '偏晚睡_LateSleep': 4,                 # 夜猫子类型 Night owl type
            '晚睡晚起_NightOwl': 5                 # 重度夜猫子 Heavy night owl
        },
        'type': 'single',       # 字符串，单选项 String, single option
        'A_threshold': 1,       # 整数，差异≤1评为A级 Integer, rated A when difference ≤ 1
        'C_threshold': 3        # 整数，差异≥3评为C级 Integer, rated C when difference ≥ 3
    },
    
    '清洁习惯_CleaningHabit': {
        'options': {
            '邋遢_Messy': 1,                       # 几乎不打扫 Almost never clean
            '随意_Casual': 2,                      # 偶尔打扫 Occasionally clean
            '基本整洁_BasicClean': 3,              # 保持基本整洁 Maintain basic tidiness
            '整洁_Tidy': 4,                        # 喜欢整洁环境 Like tidy environment
            '洁癖_NeatFreak': 5                    # 极度爱干净 Extremely clean
        },
        'type': 'single',       # 字符串 String
        'A_threshold': 1,       # 数值 Numeric value
        'C_threshold': 3        # 数值 Numeric value
    },
    
    '储蓄率_SavingRate': {
        'options': {
            '月光_LivingPaycheck': 1,              # 几乎不存钱 Almost no savings
            '低储蓄_LowSaving': 2,                 # 存少量钱 Save small amount
            '中等_MediumSaving': 3,                # 正常储蓄 Normal savings
            '高储蓄_HighSaving': 4,                # 存很多钱 Save a lot
            '重度储蓄_HeavySaving': 5              # 极度节俭 Extremely frugal
        },
        'type': 'single',       # 字符串 String
        'A_threshold': 1,       # 整数 Integer
        'C_threshold': 3        # 整数 Integer
    },
    
    '陪伴需求_CompanionshipNeed': {
        'options': {
            '每月1次_Monthly': 1,                  # 很少见面 Rarely meet
            '每周1次_Weekly': 2,                   # 正常频率 Normal frequency
            '每周2-3次_2-3Weekly': 3,              # 较高频率 Higher frequency
            '每天见面_Daily': 4,                   # 很高频率 Very high frequency
            '随时陪伴_Always': 5                   # 极度依赖 Extremely dependent
        },
        'type': 'single',       # 字符串 String
        'A_threshold': 1,       # 数值 Numeric value
        'C_threshold': 3        # 数值 Numeric value
    },
    
    '工作强度_WorkIntensity': {
        'options': {
            '朝九晚五_9To5': 1,                    # 标准工作时间 Standard working hours
            '偶尔加班_OccasionalOvertime': 2,      # 偶尔加班 Occasionally work overtime
            '经常加班_FrequentOvertime': 3,        # 经常加班 Often work overtime
            '996模式_996Mode': 4,                  # 工作强度很大 High work intensity
            '不定时出差_IrregularTravel': 5        # 工作时间不固定 Irregular working hours
        },
        'type': 'single',       # 字符串 String
        'A_threshold': 1,       # 数值 Numeric value
        'C_threshold': 3        # 数值 Numeric value
    },
    
    # ==================== 次要适配维度 Secondary Adaptation Dimensions ====================
    '兴趣爱好_HobbiesInterests': {
        'options': {
            '运动_Sports': 1,                      # 编码1 Code 1
            '阅读_Reading': 2,                     # 编码2 Code 2
            '旅行_Travel': 3,                      # 编码3 Code 3
            '美食_Food': 4,                        # 编码4 Code 4
            '影视_MoviesTV': 5,                    # 编码5 Code 5
            '音乐_Music': 6,                       # 编码6 Code 6
            '游戏_Gaming': 7,                      # 编码7 Code 7
            '宠物_Pets': 8,                        # 编码8 Code 8
            '手工_Handicraft': 9,                  # 编码9 Code 9
            '露营_Camping': 10                     # 编码10 Code 10
        },
        'type': 'multi',        # 多选项维度，可以选多个 Multi-option dimension, can select multiple
        'A_threshold': 2,       # 共同兴趣≥2个评为A级 Rated A when common interests ≥ 2
        'C_threshold': 0        # 共同兴趣=0个评为C级 Rated C when common interests = 0
    },
    
    '学历_EducationLevel': {
        'options': {
            '高中及以下_HighSchoolOrBelow': 1,     # 编码1 Code 1
            '大专_College': 2,                     # 编码2 Code 2
            '本科_Bachelor': 3,                    # 编码3 Code 3
            '硕士_Master': 4,                      # 编码4 Code 4
            '博士_PhD': 5                          # 编码5 Code 5
        },
        'type': 'single',       # 字符串 String
        'A_threshold': 1,       # 数值 Numeric value
        'C_threshold': 3        # 数值 Numeric value
    },
    
    '沟通频率_CommunicationFrequency': {
        'options': {
            '隔天回复_NextDay': 1,                 # 回复很慢 Reply very slow
            '当天回复_SameDay': 2,                 # 正常回复 Normal reply
            '半天内回复_HalfDay': 3,               # 回复较快 Reply relatively fast
            '1小时内回复_1Hour': 4,                # 回复很快 Reply very fast
            '实时回复_Instant': 5                  # 秒回 Instant reply
        },
        'type': 'single',       # 字符串 String
        'A_threshold': 1,       # 数值 Numeric value
        'C_threshold': 3        # 数值 Numeric value
    },
    
    '冲突处理_ConflictResolution': {
        'options': {
            '冷战回避_ColdWar': 1,                 # 回避冲突 Avoid conflict
            '指责抱怨_Blame': 2,                   # 指责对方 Blame the other
            '冷静后沟通_CoolDown': 3,              # 理性沟通 Rational communication
            '当天主动沟通_SameDayActive': 4,       # 积极解决 Actively resolve
            '协商解决_Negotiation': 5              # 理想方式 Ideal way
        },
        'type': 'single',       # 字符串 String
        'A_threshold': 1,       # 数值 Numeric value
        'C_threshold': 3        # 数值 Numeric value
    }
}

# ==================== 维度分类配置 ====================
# ==================== Dimension Classification Configuration ====================

# CORE_DIMENSIONS 是列表常量，存储核心维度名称
# CORE_DIMENSIONS is a list constant storing core dimension names
CORE_DIMENSIONS = [
    '婚姻态度_MarriageAttitude', 
    '生育意愿_FertilityDesire', 
    '忠诚边界_LoyaltyBoundary'
]
# 列表结构：['元素1', '元素2', '元素3'] List structure: ['element1', 'element2', 'element3']

# IMPORTANT_DIMENSIONS 是列表常量，存储重要维度名称
# IMPORTANT_DIMENSIONS is a list constant storing important dimension names
IMPORTANT_DIMENSIONS = [
    '生活节奏_LivingPace', 
    '清洁习惯_CleaningHabit', 
    '储蓄率_SavingRate', 
    '陪伴需求_CompanionshipNeed', 
    '工作强度_WorkIntensity'
]
# 包含5个字符串元素 Contains 5 string elements

# SECONDARY_DIMENSIONS 是列表常量，存储次要维度名称  
# SECONDARY_DIMENSIONS is a list constant storing secondary dimension names
SECONDARY_DIMENSIONS = [
    '兴趣爱好_HobbiesInterests', 
    '学历_EducationLevel', 
    '沟通频率_CommunicationFrequency', 
    '冲突处理_ConflictResolution'
]
# 包含4个字符串元素 Contains 4 string elements

# 所有维度的完整列表
# Complete list of all dimensions
ALL_DIMENSIONS = list(DIMENSION_OPTIONS.keys())
# 步骤分解 Step breakdown:
# 1. DIMENSION_OPTIONS.keys() → 获取字典的所有键 Gets all keys of dictionary
# 2. list() → 将键转换为列表 Converts keys to list

# 辅助函数：获取纯中文维度名
# Helper function: Get pure Chinese dimension name
def get_chinese_dimension(dimension: str) -> str:
    """
    从"中文_英文"格式中提取中文部分
    Extract Chinese part from "Chinese_English" format
    """
    if '_' in dimension:
        return dimension.split('_')[0]  # 分割并取第一部分 Split and take first part
    return dimension

# 辅助函数：获取纯英文维度名  
# Helper function: Get pure English dimension name
def get_english_dimension(dimension: str) -> str:
    """
    从"中文_英文"格式中提取英文部分
    Extract English part from "Chinese_English" format
    """
    if '_' in dimension:
        return dimension.split('_')[1]  # 分割并取第二部分 Split and take second part
    return dimension

# 打印配置信息（用于调试）
# Print configuration information (for debugging)
if __name__ == "__main__":
    print("✅ 配置文件加载成功！ Configuration file loaded successfully!")
    print(f"核心维度 Core dimensions: {CORE_DIMENSIONS}")  # 打印列表 Print list
    print(f"重要维度 Important dimensions: {IMPORTANT_DIMENSIONS}") 
    print(f"次要维度 Secondary dimensions: {SECONDARY_DIMENSIONS}")
    print(f"总维度数 Total dimensions: {len(ALL_DIMENSIONS)}")  # len()获取列表长度 len() gets list length
    
    # 显示示例维度选项 Show example dimension options
    print("\n📋 示例维度配置示例 Example dimension configuration:")
    example_dim = '婚姻态度_MarriageAttitude'
    print(f"维度 Dimension: {example_dim}")
    print(f"  中文 Chinese: {get_chinese_dimension(example_dim)}")
    print(f"  英文 English: {get_english_dimension(example_dim)}")
    print(f"  选项 Options: {DIMENSION_OPTIONS[example_dim]['options']}")
    print(f"  类型 Type: {DIMENSION_OPTIONS[example_dim]['type']}")