### i wrote data manager on my own ###
"""
数据管理模块 Data Management Module

负责用户数据的: Responsible for user data:
1. 保存到文件 Save to file
2. 从文件加载 Load from file  
3. 创建示例数据 Create sample data
"""


import json  # This is like a "translator" that can convert Python data to JSON format and vice versa
import os    # This is like a "file manager" that helps us check file existence and create directories
from typing import List, Dict, Any  # Type hints, like adding "comment tags" to the code
from matching_core import User  #  No need to repeatedly define User class in each file



class DataManager:
    """数据管理类 Data Managing Class"""
    
    def __init__(self, data_file: str = "data/users.json"):
        """
        初始化数据管理器 Initialize Data Manager (Constructor)
        
        参数 Parameters:
            data_file: 用户数据文件路径 User Data File Path
        str: 类型提示 Type reminder
        "data/users.json": 默认参数,如果不传参,data_file将是"data/users.json" Default parameter, if nothing is passed in, data_file will be "data/users.json"
        """
        #  Save the passed file path as object attribute
        self.data_file = data_file  # self.data_file是实例属性 self.data_file is instance attribute
        self._ensure_data_directory()  # Call private method
    
        print(f"✅ Data manager initialized successfully, data file: {data_file}")
    
    def _ensure_data_directory(self):
        """ Ensure that the data directory exists"""
        # Extract directory name from file path
        data_dir = os.path.dirname(self.data_file)  # os.path.dirname()提取目录部分
        
        if data_dir:  #If a directory path is specified
            # Create directory (if doesn't exist), exist_ok=True means no error if directory already exists
            os.makedirs(data_dir, exist_ok=True)
            print(f"📁 Ensure data directory exists: {data_dir}")
        # 过程示例：如果self.data_file = "data/users.json" Process example: if self.data_file = "data/users.json"
        # 1. data_dir = os.path.dirname("data/users.json") = "data"
        # 2. if "data": True → 执行os.makedirs("data", exist_ok=True) Execute os.makedirs("data", exist_ok=True)
        #    - 如果"data"文件夹不存在 → 创建它 If "data" folder doesn't exist → Create it
        #    - 如果已存在 → 什么都不做 If already exists → Do nothing
    
    def save_users(self, users: List[User]):
        """
        保存用户数据到JSON文件 Save user data to JSON file
        
        参数 Parameters:
            users: 用户对象列表 User Object List
        List[User]: 类型提示,表示参数应该是User对象的列表 Type hint indicating parameter should be a list of User objects
        """
        try:  # 尝试执行以下代码，如果出错则跳转到except块 Try to execute following code, if error occurs jump to except block
            user_data = [user.to_dict() for user in users] 

            # Parse: For each user in users list, call user.to_dict() method
            # Result: Convert User object list to dictionary list

            with open(self.data_file, 'w', encoding='utf-8') as f:  # f是文件对象 f is file object
                # 参数说明 Parameter explanation:
                # 'w': 写入模式（覆盖原有内容） Write mode (overwrites existing content)
                # encoding='utf-8': 支持中文字符 Supports Chinese characters
                # with语句：自动管理文件关闭，即使出错也会关闭文件 with statement: Automatically manages file closing, even if error occurs
                
                # 将字典列表写入JSON文件 Write dictionary list to JSON file
                json.dump(user_data, f, ensure_ascii=False, indent=2)
                # Parameter explanation:
                # user_data: Data to save (dictionary list)
                # f:File object
                # Allows saving non-ASCII characters (like Chinese)
                # Pretty format, 2-space indentation
            

            print(f"💾 User data saved to: {self.data_file}")
            print(f"   Saved {len(users)} users' data")
            
        except Exception as e:  # 捕获所有类型的异常 Catch all types of exceptions
            # e是异常对象，包含错误信息 e is exception object containing error information
            print(f"❌ Saving data failed: {e}")
    
    def load_users(self) -> List[User]:
        """
        Load user data from JSON File
        
        Returns:
            User Object List
        List[User]: Return type hint indicating method returns list of User objects
        """

        if not os.path.exists(self.data_file):  # os.path.exists()检查文件是否存在
            print(f"⚠️ Data file doesn't exist: {self.data_file}")
            return []  # 返回空列表 Return empty list
        
        try:
            # ==================== 步骤2：读取JSON文件 ====================
            # ==================== Step 2: Read JSON file ====================
            with open(self.data_file, 'r', encoding='utf-8') as f:  # 'r'表示只读模式 'r' means read-only mode
                # 使用json.load()解析JSON内容 Use json.load() to parse JSON content
                user_data = json.load(f)  # 将JSON文件内容转换为Python对象（列表/字典）
                                          # Convert JSON file content to Python objects (list/dictionary)

            # Use list comprehension to convert all data
            users = [User.from_dict(data) for data in user_data]
            # Parse: For each data (dictionary) in user_data list, call User.from_dict(data) method
            # User.from_dict() is a class method for creating User objects from dictionaries

            print(f"📂 Loaded {len(users)} users from {self.data_file}")
            return users  # 返回User对象列表 Return User object list
            
        except Exception as e:  # 捕获异常 Catch exceptions
            print(f"❌ Loading data failed: {e}")
            return []  # 返回空列表 Return empty list
    
    def create_sample_users(self) -> List[User]:
        """
        创建示例用户数据 Create example user data
        
        返回 Returns:
            示例用户对象列表 Example User Object List
        """
        print("🎨 创建示例用户数据...")
        print("🎨 Creating example user data...")
        

        # sample_users is a list containing 4 user dictionaries
        sample_users = [
            {
                'user_id': 'U001',
                'name': '张三_ZhangSan',
                'dimension_values': {
                    # Format: 'ChineseDimensionName_EnglishDimensionName': value
                    '婚姻态度_MarriageAttitude': 4,       # 3年内结婚 Get married within three years
                    '生育意愿_FertilityDesire': 4,       # 2个孩子 Two children
                    '忠诚边界_LoyaltyBoundary': 3,       # 仅身心忠诚 Only loyalty of mind and body
                    '生活节奏_LivingPace': 2,           # 偏早睡 Prefer to sleep early
                    '清洁习惯_CleaningHabit': 3,         # 基本整洁 Basic tidiness
                    '储蓄率_SavingRate': 3,             # 中等储蓄 Medium savings
                    '陪伴需求_CompanionshipNeed': 3,     # 每周2-3次 2-3 times a week
                    '工作强度_WorkIntensity': 2,         # 偶尔加班 Occasionally work overtime
                    '兴趣爱好_HobbiesInterests': [1, 3, 5],  # 运动、旅行、影视 Sports, travel, films/TV
                    '学历_EducationLevel': 3,           # 本科 Undergraduate
                    '沟通频率_CommunicationFrequency': 3, # 半天内回复 Reply within half a day
                    '冲突处理_ConflictResolution': 4     # 当天主动沟通 Communicate proactively on same day
                },
                'priority_settings': {
                    'core': [
                        '婚姻态度_MarriageAttitude', 
                        '生育意愿_FertilityDesire'
                    ],  # 最看重婚姻和生育 Most valued are marriage and fertility
                    'important': [
                        '生活节奏_LivingPace', 
                        '储蓄率_SavingRate', 
                        '陪伴需求_CompanionshipNeed'
                    ]  # 其次看重生活习惯 Secondly value lifestyle habits
                }
            },
            {
                'user_id': 'U002',
                'name': '李四_LiSi', 
                'dimension_values': {
                    '婚姻态度_MarriageAttitude': 2,       # 随缘 Go with the flow
                    '生育意愿_FertilityDesire': 2,       # 随缘 Go with the flow
                    '忠诚边界_LoyaltyBoundary': 3,       # 仅身心忠诚 Only loyalty of mind and body
                    '生活节奏_LivingPace': 2,           # 偏早睡 Prefer to sleep early
                    '清洁习惯_CleaningHabit': 2,         # 随意 Casual
                    '储蓄率_SavingRate': 2,             # 低储蓄 Low savings
                    '陪伴需求_CompanionshipNeed': 2,     # 每周1次 Once a week
                    '工作强度_WorkIntensity': 3,         # 经常加班 Often work overtime
                    '兴趣爱好_HobbiesInterests': [1, 3, 7],  # 运动、旅行、游戏 Sports, travel, gaming
                    '学历_EducationLevel': 3,           # 本科 Undergraduate
                    '沟通频率_CommunicationFrequency': 3, # 半天内回复 Reply within half a day
                    '冲突处理_ConflictResolution': 3     # 冷静后沟通 Communicate after calming down
                },
                'priority_settings': {
                    'core': [
                        '生活节奏_LivingPace', 
                        '忠诚边界_LoyaltyBoundary'
                    ],  # 最看重作息和忠诚 Most value routine and loyalty
                    'important': [
                        '婚姻态度_MarriageAttitude', 
                        '生育意愿_FertilityDesire', 
                        '储蓄率_SavingRate'
                    ]  # 其次看重大事观念 Secondly value major life views
                }
            },
            {
                'user_id': 'U003',
                'name': '王五_WangWu',
                'dimension_values': {
                    '婚姻态度_MarriageAttitude': 3,       # 短期恋爱 Short-term relationship
                    '生育意愿_FertilityDesire': 1,       # 坚决丁克 Firmly childfree/DINK
                    '忠诚边界_LoyaltyBoundary': 4,       # 零容忍 Zero tolerance
                    '生活节奏_LivingPace': 4,           # 偏晚睡 Prefer to sleep late
                    '清洁习惯_CleaningHabit': 4,         # 整洁 Tidy
                    '储蓄率_SavingRate': 4,             # 高储蓄 High savings
                    '陪伴需求_CompanionshipNeed': 2,     # 每周1次 Once a week
                    '工作强度_WorkIntensity': 4,         # 996模式 996 work schedule
                    '兴趣爱好_HobbiesInterests': [2, 6, 8],  # 阅读、音乐、宠物 Reading, music, pets
                    '学历_EducationLevel': 4,           # 硕士 Master's degree
                    '沟通频率_CommunicationFrequency': 2, # 当天回复 Reply within same day
                    '冲突处理_ConflictResolution': 5     # 协商解决 Resolve through negotiation
                },
                'priority_settings': {
                    'core': [
                        '工作强度_WorkIntensity', 
                        '忠诚边界_LoyaltyBoundary'
                    ],  # 最看重工作和忠诚 Most value work and loyalty
                    'important': [
                        '生活节奏_LivingPace', 
                        '储蓄率_SavingRate', 
                        '沟通频率_CommunicationFrequency'
                    ]  # 其次看重生活品质 Secondly value quality of life
                }
            },
            {
                'user_id': 'U004',
                'name': '赵六_ZhaoLiu',
                'dimension_values': {
                    '婚姻态度_MarriageAttitude': 4,       # 3年内结婚 Get married within three years
                    '生育意愿_FertilityDesire': 3,       # 1个孩子 One child
                    '忠诚边界_LoyaltyBoundary': 3,       # 仅身心忠诚 Only loyalty of mind and body
                    '生活节奏_LivingPace': 2,           # 偏早睡 Prefer to sleep early
                    '清洁习惯_CleaningHabit': 3,         # 基本整洁 Basic tidiness
                    '储蓄率_SavingRate': 3,             # 中等储蓄 Medium savings
                    '陪伴需求_CompanionshipNeed': 3,     # 每周2-3次 2-3 times a week
                    '工作强度_WorkIntensity': 2,         # 偶尔加班 Occasionally work overtime
                    '兴趣爱好_HobbiesInterests': [1, 3, 5, 7],  # 运动、旅行、影视、游戏 Sports, travel, films/TV, gaming
                    '学历_EducationLevel': 3,           # 本科 Undergraduate
                    '沟通频率_CommunicationFrequency': 4, # 1小时内回复 Reply within one hour
                    '冲突处理_ConflictResolution': 4     # 当天主动沟通 Communicate proactively on same day
                },
                'priority_settings': {
                    'core': [
                        '婚姻态度_MarriageAttitude', 
                        '生育意愿_FertilityDesire'
                    ],  # 最看重婚姻和生育 Most valued are marriage and fertility
                    'important': [
                        '生活节奏_LivingPace', 
                        '储蓄率_SavingRate', 
                        '陪伴需求_CompanionshipNeed'
                    ]  # 其次看重生活习惯 Secondly value lifestyle habits
                }
            }
        ] 
        # 使用列表推导式转换所有字典数据 Use list comprehension to convert all dictionary data
        users = [User.from_dict(data) for data in sample_users]
        # Result: users is now a list containing 4 User objects
        
        print(f" Created {len(users)} example users")

        print("User Information Summary:")
        for user in users:  
            print(f"   {user.name}: 核心维度 {user.priority_settings['core']}")
            print(f"   {user.name}: Core dimensions {user.priority_settings['core']}")
        
        return users  # Return User object list



def test_data_manager():
    """测试数据管理功能 Test Data Management Function"""
    print("\n🧪 测试数据管理功能...")
    print("\n🧪 Testing data management function...")
    

    data_manager = DataManager("data/test_users.json")  
    # Parameter "data/test_users.json" passed to __init__ method
    
    #Create example users
    users = data_manager.create_sample_users() 
    # users是User对象列表 users is User object list
    
    #Save user data
    data_manager.save_users(users) 
    
    #Reload user data
    loaded_users = data_manager.load_users() 
    
    #Print test result
    print(f"✅ Data management test completed, loaded {len(loaded_users)} users")


if __name__ == "__main__":
    # __name__ is special variable, value is "__main__" when file run directly
    # This distinguishes whether file is imported as module or run directly
    
    test_data_manager()  # Call test function