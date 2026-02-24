from typing import Optional, Dict, Any
from codemind.generator.document_generator import DocumentGenerator
from codemind.config.schemas import GeneratorConfig


class GeneratorManager:
    """生成器管理器"""
    
    def __init__(self, generator_config: Optional[GeneratorConfig] = None):
        """初始化生成器管理器
        
        Args:
            generator_config: 生成器配置
        """
        self.generator_config = generator_config
    
    def generate_docs(self, project_path: str, storage_path: str) -> Dict:
        """
        生成项目文档
        
        Args:
            project_path: 项目根路径
            storage_path: 存储路径
        
        Returns:
            生成统计信息
        """
        from codemind.generator import DocumentGenerator
        
        generator = DocumentGenerator(
            project_path=project_path,
            storage_path=storage_path
        )
        
        return generator.generate_all()
    
    def update_docs(self, project_path: str, storage_path: str, changed_files: list) -> Dict:
        """
        更新文档
        
        Args:
            project_path: 项目根路径
            storage_path: 存储路径
            changed_files: 变更的文件列表
        
        Returns:
            更新统计信息
        """
        from codemind.generator import DocumentGenerator
        
        generator = DocumentGenerator(
            project_path=project_path,
            storage_path=storage_path
        )
        
        generator.incremental_update(changed_files)
        return {"updated_files": len(changed_files)}
