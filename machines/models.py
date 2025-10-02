from django.db import models
from django.utils import timezone


class Machine(models.Model):
    """Modelo que representa uma máquina (VM) disponível para uso"""
    name = models.CharField(max_length=100, unique=True, verbose_name="Nome")
    description = models.CharField(max_length=255, blank=True, verbose_name="Descrição")
    
    class Meta:
        verbose_name = "Máquina"
        verbose_name_plural = "Máquinas"
        ordering = ['name']
    
    def __str__(self):
        return self.name
    
    def get_current_usage(self):
        """Retorna o uso ativo atual da máquina, se houver"""
        return self.usage_set.filter(is_active=True).first()
    
    def is_available(self):
        """Verifica se a máquina está disponível"""
        return not self.usage_set.filter(is_active=True).exists()


class Usage(models.Model):
    """Modelo que registra o uso de uma máquina por um usuário"""
    machine = models.ForeignKey(Machine, on_delete=models.CASCADE, verbose_name="Máquina")
    user_name = models.CharField(max_length=100, verbose_name="Nome do Usuário")
    start_time = models.DateTimeField(default=timezone.now, verbose_name="Início")
    end_time = models.DateTimeField(null=True, blank=True, verbose_name="Término")
    is_active = models.BooleanField(default=True, verbose_name="Ativo")
    
    class Meta:
        verbose_name = "Uso"
        verbose_name_plural = "Usos"
        ordering = ['-start_time']
    
    def __str__(self):
        return f"{self.user_name} - {self.machine.name}"
    
    def finalize(self):
        """Finaliza o uso da máquina"""
        self.end_time = timezone.now()
        self.is_active = False
        self.save()
    
    def get_duration(self):
        """Retorna a duração do uso em formato legível"""
        if not self.end_time:
            return "Em andamento"
        
        duration = self.end_time - self.start_time
        hours = int(duration.total_seconds() // 3600)
        minutes = int((duration.total_seconds() % 3600) // 60)
        
        if hours > 0:
            return f"{hours}h {minutes}min"
        return f"{minutes}min"
