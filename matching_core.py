### algorithm 3 combine some ai parts, i wrote algorithm 1 and 2 on my own ###

"""
核心匹配算法模块
Core Matching Algorithm Module

包含恋爱匹配系统的三个核心算法:
Contains three core algorithms for the love matching system:
1. 硬性过滤器 (Algorithm 1: Hard Filter - one-vote veto)
2. 多维优先级排序算法 (Algorithm 2: Priority-based Sorting)
3. 差异化结果生成器 (Algorithm 3: Differentiated Reporter)
"""

import json
from typing import Dict, List, Tuple, Optional, Any
from dataclasses import dataclass
from config import DIMENSION_OPTIONS, CORE_DIMENSIONS, IMPORTANT_DIMENSIONS, SECONDARY_DIMENSIONS


@dataclass  # 用这个装饰器，省掉写__init__的麻烦
class User:
    """用户数据类 - 存一个人的所有信息"""
    user_id: str  # 像"U001"这样的唯一标识
    name: str  # 真实姓名或昵称
    dimension_values: Dict[str, Any]  # 12个维度的选择值
    priority_settings: Dict[str, List[str]]  # 用户自己选的优先级
    
    def to_dict(self) -> Dict:
        """转成字典，方便存文件"""
        return {
            'user_id': self.user_id,
            'name': self.name,
            'dimension_values': self.dimension_values,
            'priority_settings': self.priority_settings
        }
    
    @classmethod
    def from_dict(cls, data: Dict) -> 'User':
        """从字典还原用户对象，用来读文件"""
        return cls(
            user_id=data['user_id'],
            name=data['name'],
            dimension_values=data['dimension_values'],
            priority_settings=data['priority_settings']
        )


class DimensionPriorityMatcher:
    """匹配系统的大脑，三个算法都在这里"""
    
    def __init__(self):
        """初始化，先建个空列表放用户"""
        self.users: List[User] = []  # 所有用户都放这个列表里
        print("✅ 匹配系统初始化完成")
    
    def add_user(self, user: User):
        """加新用户到系统里"""
        self.users.append(user)  # 简单，往列表后面加就行
        print(f"✅ 用户 {user.name} 已添加到匹配系统")
    
    def _get_dimension_level(self, dimension: str, userA: User, userB: User) -> str:
        """
        算两个人某一个维度的匹配等级
        这是最基础的单元操作
        """
        # 先检查数据全不全，不全就跳过
        if dimension not in userA.dimension_values or dimension not in userB.dimension_values:
            print(f"   ⚠️  维度 [{dimension}] 数据不完整，跳过检查")
            return 'B'  # 缺数据就给个中间分
        
        rule = DIMENSION_OPTIONS[dimension]  # 从config拿这个维度的规则
        valueA = userA.dimension_values[dimension]  # A选的值
        valueB = userB.dimension_values[dimension]  # B选的值
        
        print(f"   🔍 计算维度 [{dimension}]: {userA.name}({valueA}) vs {userB.name}({valueB})")
        
        if rule['type'] == 'single':  # 单选维度（婚姻态度、生活节奏这种）
            diff = abs(valueA - valueB)  # 就算个差值
            print(f"     差异值: {diff}")
            
            # 婚姻和生育这两个维度特殊处理"随缘"
            if dimension in ['婚姻态度_MarriageAttitude', '生育意愿_FertilityDesire']:
                if valueA == 2 or valueB == 2:  # 2是"随缘"的编码
                    print(f"     🎭 检测到随缘选项，特殊处理")
                    if diff <= 2:  # 差2以内还能商量
                        return 'B' if diff > 0 else 'A'
                    else:
                        return 'C'  # 差太多不行
            
            # 正常判断：差值小就是A，中等就是B，太大就是C
            if diff <= rule['A_threshold']:
                print(f"     ✅ 评为A级(完全适配）")
                return 'A'
            elif diff < rule['C_threshold']:
                print(f"     🔄 评为B级(部分适配）") 
                return 'B'
            else:
                print(f"     ❌ 评为C级(不适配）")
                return 'C'
        
        elif rule['type'] == 'multi':  # 多选维度（兴趣爱好这种）
            setA = set(valueA)  # 转成集合，方便算交集
            setB = set(valueB)
            common_count = len(setA & setB)  # 算有几个共同的
            
            print(f"     共同兴趣数量: {common_count}")
            
            # 按共同数量给等级
            if common_count >= rule['A_threshold']:
                print(f"     ✅ 评为A级(共同兴趣≥{rule['A_threshold']}个）")
                return 'A'
            elif common_count > rule['C_threshold']:
                print(f"     🔄 评为B级(共同兴趣={common_count}个）")
                return 'B'
            else:
                print(f"     ❌ 评为C级(无共同兴趣）")
                return 'C'
    
    def calculate_compatibility(self, userA: User, userB: User) -> Optional[Dict[str, Dict[str, str]]]:
        """
        【算法1】硬性过滤器 - 最简单但最狠
        发现核心维度有C级直接淘汰,不给任何机会
        """
        print(f"\n🎯 开始计算 {userA.name} 与 {userB.name} 的兼容性")
        print("=" * 50)
        
        # 结果分三层存：核心、重要、次要
        compatibility_result = {
            'core': {},        # 用户自己选的核心维度
            'important': {},   # 用户自己选的重要维度
            'secondary': {}    # 剩下的次要维度
        }
        
        # 第一阶段：硬性过滤 - 只看核心维度
        print("1. 🚦 硬性过滤阶段 - 检查核心维度")
        for dim in userA.priority_settings['core']:
            level = self._get_dimension_level(dim, userA, userB)
            compatibility_result['core'][dim] = level
            
            # 核心出现C级，直接返回None表示淘汰
            if level == 'C':
                print(f"   💥 核心维度 [{dim}] 出现C级冲突,直接淘汰！")
                return None  # 一票否决，后面的都不看了
        
        print("   ✅ 所有核心维度通过检查")
        
        # 第二阶段：重要维度 - 只是记录，不淘汰
        print("\n2. 📊 检查重要维度")
        for dim in userA.priority_settings['important']:
            level = self._get_dimension_level(dim, userA, userB)
            compatibility_result['important'][dim] = level
        
        # 第三阶段：次要维度 - 锦上添花的部分
        print("\n3. ⭐ 检查次要维度")
        # 从所有次要维度里去掉已经在核心和重要里的
        secondary_dims = [d for d in SECONDARY_DIMENSIONS 
                         if d not in userA.priority_settings['core'] + userA.priority_settings['important']]
        for dim in secondary_dims:
            level = self._get_dimension_level(dim, userA, userB)
            compatibility_result['secondary'][dim] = level
        
        print(f"\n🎉 兼容性计算完成！")
        return compatibility_result  # 返回完整的三层结果
    
    def _calculate_match_score(self, compatibility: Dict) -> Tuple:
        """
        【算法2】计算匹配分数 - 用来排序
        返回元组 (核心A数, 重要A数, 次要A数, -总B数)
        Python会按这个元组顺序比较大小
        """
        # 数各个层有多少个A
        core_A_count = sum(1 for level in compatibility['core'].values() if level == 'A')
        important_A_count = sum(1 for level in compatibility['important'].values() if level == 'A')
        secondary_A_count = sum(1 for level in compatibility['secondary'].values() if level == 'A')
        
        # 数总共有多少个B（取负数，因为B越少越好）
        total_B_count = sum(1 for category in compatibility.values() 
                           for level in category.values() if level == 'B')
        
        # 这个元组就是排序依据
        score_tuple = (core_A_count, important_A_count, secondary_A_count, -total_B_count)
        
        print(f"   📈 匹配分数计算: 核心A{core_A_count} | 重要A{important_A_count} | 次要A{secondary_A_count} | B数{total_B_count}")
        print(f"   🎯 排序元组: {score_tuple}")
        
        return score_tuple
    
    def find_matches(self, target_user: User, top_k: int = 5) -> List[Tuple]:
        """
        给目标用户找匹配
        流程：过滤 → 评分 → 排序 → 取前几名
        """
        print(f"\n🔍 开始为 {target_user.name} 寻找匹配...")
        print(f"   核心维度: {target_user.priority_settings['core']}")
        print(f"   重要维度: {target_user.priority_settings['important']}")
        
        valid_matches = []  # 通过筛选的候选人都放这里
        
        # 遍历所有用户（除了自己）
        for user in self.users:
            if user.user_id == target_user.user_id:
                continue  # 跳过自己
                
            # 先用算法1过滤
            compatibility = self.calculate_compatibility(target_user, user)
            if compatibility is not None:  # 没被淘汰
                # 再用算法2算分数
                score = self._calculate_match_score(compatibility)
                # 存三元组：(用户对象, 匹配详情, 分数)
                valid_matches.append((user, compatibility, score))
        
        # 按分数排序，分数大的在前面
        print(f"\n📊 排序阶段: 找到 {len(valid_matches)} 个有效匹配")
        valid_matches.sort(key=lambda x: x[2], reverse=True)
        
        print(f"🎉 匹配完成！返回前 {min(top_k, len(valid_matches))} 名")
        return valid_matches[:top_k]  # 只返回前几名
    
    def generate_match_report(self, target_user: User, match_user: User, compatibility: Dict) -> str:
        """
        【算法3】生成报告 - 把数据变成人能看懂的文字
        不参与匹配逻辑，只管输出展示
        """
        report = []  # 报告每行都放这个列表里
        report.append(f"🤖 匹配用户: {match_user.name}")
        report.append("=" * 50)
        
        # 核心维度报告 - 用户最关心的部分
        if compatibility['core']:
            report.append("\n🎯 核心维度适配情况（您的底线需求）:")
            for dim, level in compatibility['core'].items():
                icon = "✅" if level == 'A' else "🔄" if level == 'B' else "❌"
                # 只显示中文部分，去掉后面的英文
                chinese_name = dim.split('_')[0] if '_' in dim else dim
                report.append(f"   {icon} {chinese_name}: {level}级")
        
        # 重要维度报告
        if compatibility['important']:
            report.append("\n📊 重要维度适配情况（高优先级）:")
            for dim, level in compatibility['important'].items():
                icon = "✅" if level == 'A' else "🔄" if level == 'B' else "❌"
                chinese_name = dim.split('_')[0] if '_' in dim else dim
                report.append(f"   {icon} {chinese_name}: {level}级")
        
        # 次要维度报告 - 加分项
        if compatibility['secondary']:
            report.append("\n⭐ 次要维度适配情况（加分项）:")
            for dim, level in compatibility['secondary'].items():
                icon = "✅" if level == 'A' else "🔄" if level == 'B' else "❌"
                chinese_name = dim.split('_')[0] if '_' in dim else dim
                report.append(f"   {icon} {chinese_name}: {level}级")
        
        # 最后来个总结
        total_dims = sum(len(category) for category in compatibility.values())
        perfect_matches = sum(1 for category in compatibility.values() 
                             for level in category.values() if level == 'A')
        need_attention = [dim for category in compatibility.values() 
                         for dim, level in category.items() if level == 'B']
        
        report.append("\n" + "=" * 50)
        report.append(f"📈 匹配总结:")
        report.append(f"   • 评估维度总数: {total_dims}")
        report.append(f"   • 完美契合维度: {perfect_matches}")
        report.append(f"   • 需要协商维度: {len(need_attention)}")
        
        if need_attention:
            # 把维度名转成中文显示
            chinese_names = [name.split('_')[0] if '_' in name else name for name in need_attention]
            report.append(f"   • 重点关注: {', '.join(chinese_names)}")
        
        # 用换行符把列表连成一个大字符串
        return "\n".join(report)


def test_basic_function():
    """简单测试，跑一下看看三个算法对不对"""
    print("🧪 测试核心匹配功能...")
    
    matcher = DimensionPriorityMatcher()
    
    # 造两个测试用户
    user1 = User(
        user_id="U001",
        name="测试用户A",
        dimension_values={
            '婚姻态度_MarriageAttitude': 4, 
            '生育意愿_FertilityDesire': 3, 
            '忠诚边界_LoyaltyBoundary': 3,
            '生活节奏_LifestyleRhythm': 2, 
            '清洁习惯_CleanlinessHabits': 3, 
            '储蓄率_SavingsRate': 3, 
            '陪伴需求_CompanionshipNeed': 3, 
            '工作强度_WorkIntensity': 2,
            '兴趣爱好_HobbiesInterests': [1, 3, 5], 
            '学历_EducationLevel': 3, 
            '沟通频率_CommunicationFrequency': 3, 
            '冲突处理_ConflictResolution': 4
        },
        priority_settings={
            'core': ['婚姻态度_MarriageAttitude', '生育意愿_FertilityDesire'],
            'important': ['生活节奏_LifestyleRhythm', '储蓄率_SavingsRate']
        }
    )
    
    user2 = User(
        user_id="U002", 
        name="测试用户B",
        dimension_values={
            '婚姻态度_MarriageAttitude': 4, 
            '生育意愿_FertilityDesire': 3, 
            '忠诚边界_LoyaltyBoundary': 3,
            '生活节奏_LifestyleRhythm': 2, 
            '清洁习惯_CleanlinessHabits': 3, 
            '储蓄率_SavingsRate': 3, 
            '陪伴需求_CompanionshipNeed': 3, 
            '工作强度_WorkIntensity': 2,
            '兴趣爱好_HobbiesInterests': [1, 3, 5], 
            '学历_EducationLevel': 3, 
            '沟通频率_CommunicationFrequency': 3, 
            '冲突处理_ConflictResolution': 4
        },
        priority_settings={
            'core': ['婚姻态度_MarriageAttitude', '生育意愿_FertilityDesire'],
            'important': ['生活节奏_LifestyleRhythm', '储蓄率_SavingsRate']
        }
    )
    
    matcher.add_user(user1)
    matcher.add_user(user2)
    
    # 测算法1
    print("\n🔍 开始兼容性计算测试...")
    result = matcher.calculate_compatibility(user1, user2)
    if result:
        print("✅ 兼容性计算测试通过")
        print(f"  核心维度: {result['core']}")
        print(f"  重要维度: {result['important']}")
        print(f"  次要维度: {result['secondary']}")
    else:
        print("❌ 兼容性计算测试失败")
    
    # 测算法2和3
    print("\n🔍 开始匹配查找测试...")
    matches = matcher.find_matches(user1, top_k=1)
    if matches:
        print("✅ 匹配查找测试通过")
        match_user, compatibility, score = matches[0]
        print(f"  找到匹配: {match_user.name}")
        print(f"  匹配分数: {score}")
        
        # 测算法3
        print("\n🔍 开始报告生成测试...")
        report = matcher.generate_match_report(user1, match_user, compatibility)
        print("✅ 报告生成测试通过")
        print("\n生成的报告:")
        print(report)
    else:
        print("❌ 匹配查找测试失败")
    
    return matcher


if __name__ == "__main__":
    # 直接运行这个文件时执行测试
    test_basic_function()