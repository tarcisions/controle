from django.shortcuts import render, redirect, get_object_or_404
from django.contrib import messages
from django.utils import timezone
from datetime import datetime
from .models import Machine, Usage


def machine_list(request):
    """Página inicial que lista todas as máquinas e seus status"""
    machines = Machine.objects.all()
    context = {
        'machines': machines,
    }
    return render(request, 'machines/machine_list.html', context)


def register_usage(request):
    """Registra início de uso de uma máquina"""
    if request.method == 'POST':
        user_name = request.POST.get('user_name')
        machine_id = request.POST.get('machine')
        
        if not user_name or not machine_id:
            messages.error(request, 'Por favor, preencha todos os campos.')
            return redirect('register_usage')
        
        machine = get_object_or_404(Machine, id=machine_id)
        
        # Verifica se a máquina já está em uso
        if not machine.is_available():
            current_usage = machine.get_current_usage()
            messages.error(
                request, 
                f'Máquina {machine.name} já está em uso por {current_usage.user_name} '
                f'desde {current_usage.start_time.strftime("%d/%m/%Y %H:%M")}.'
            )
            return redirect('register_usage')
        
        # Cria novo registro de uso
        Usage.objects.create(
            machine=machine,
            user_name=user_name
        )
        messages.success(request, f'Uso da máquina {machine.name} registrado com sucesso!')
        return redirect('machine_list')
    
    # GET - exibe formulário
    machines = Machine.objects.all()
    context = {
        'machines': machines,
    }
    return render(request, 'machines/register_usage.html', context)


def finalize_usage(request):
    """Finaliza uso de uma máquina"""
    if request.method == 'POST':
        usage_id = request.POST.get('usage_id')
        usage = get_object_or_404(Usage, id=usage_id)
        
        if usage.is_active:
            usage.finalize()
            messages.success(request, f'Uso da máquina {usage.machine.name} finalizado com sucesso!')
        else:
            messages.error(request, 'Este uso já foi finalizado.')
        
        return redirect('finalize_usage')
    
    # GET - exibe lista de usos ativos
    active_usages = Usage.objects.filter(is_active=True).select_related('machine')
    context = {
        'active_usages': active_usages,
    }
    return render(request, 'machines/finalize_usage.html', context)


def usage_history(request):
    """Exibe histórico de uso das máquinas com filtro por data"""
    # Busca parâmetros de filtro
    filter_date = request.GET.get('date')
    
    # Busca todos os usos finalizados
    usages = Usage.objects.filter(is_active=False).select_related('machine')
    
    # Aplica filtro por data se fornecido
    if filter_date:
        try:
            filter_datetime = datetime.strptime(filter_date, '%Y-%m-%d')
            usages = usages.filter(start_time__date=filter_datetime.date())
        except ValueError:
            messages.error(request, 'Data inválida.')
    
    context = {
        'usages': usages,
        'filter_date': filter_date,
    }
    return render(request, 'machines/usage_history.html', context)
