from django.contrib import messages
from django.contrib.auth import login
from django.contrib.auth.decorators import login_required
from django.contrib.auth.forms import UserCreationForm
from django.shortcuts import get_object_or_404, redirect, render
from .forms import EventoForm
from .models import Evento, Inscricao


def lista_eventos(request):
    busca = request.GET.get('q', '').strip()
    eventos = Evento.objects.select_related('categoria').order_by('data_evento')

    if busca:
        eventos = eventos.filter(titulo__icontains=busca)

    return render(
        request,
        'eventos/lista_eventos.html',
        {'eventos': eventos, 'busca': busca},
    )


def detalhe_evento(request, evento_id):
    evento = get_object_or_404(Evento, id=evento_id)
    total_inscritos = Inscricao.objects.filter(
        evento=evento, status='CONFIRMADA'
    ).count()
    vagas_restantes = max(evento.vagas - total_inscritos, 0)
    ja_inscrito = False

    if request.user.is_authenticated:
        ja_inscrito = Inscricao.objects.filter(
            evento=evento, participante=request.user, status='CONFIRMADA'
        ).exists()

    return render(
        request,
        'eventos/detalhe_evento.html',
        {
            'evento': evento,
            'total_inscritos': total_inscritos,
            'vagas_restantes': vagas_restantes,
            'ja_inscrito': ja_inscrito,
        },
    )


@login_required
def criar_evento(request):
    if request.method == 'POST':
        form = EventoForm(request.POST)
        if form.is_valid():
            evento = form.save()
            messages.success(request, 'Evento criado com sucesso!')
            return redirect('detalhe_evento', evento_id=evento.id)
    else:
        form = EventoForm()

    return render(
        request,
        'eventos/form_evento.html',
        {'form': form, 'titulo_pagina': 'Novo Evento'},
    )


@login_required
def editar_evento(request, evento_id):
    evento = get_object_or_404(Evento, id=evento_id)
    if request.method == 'POST':
        form = EventoForm(request.POST, instance=evento)
        if form.is_valid():
            form.save()
            messages.success(request, 'Evento atualizado com sucesso!')
            return redirect('detalhe_evento', evento_id=evento.id)
    else:
        form = EventoForm(instance=evento)

    return render(
        request,
        'eventos/form_evento.html',
        {'form': form, 'titulo_pagina': 'Editar Evento', 'evento': evento},
    )


@login_required
def excluir_evento(request, evento_id):
    evento = get_object_or_404(Evento, id=evento_id)
    if request.method == 'POST':
        evento.delete()
        messages.info(request, 'Evento excluído com sucesso.')
        return redirect('lista_eventos')

    return render(
        request,
        'eventos/confirmar_exclusao.html',
        {'evento': evento},
    )


@login_required
def inscrever_evento(request, evento_id):
    evento = get_object_or_404(Evento, id=evento_id)
    if request.method == 'POST':
        total_inscritos = Inscricao.objects.filter(
            evento=evento, status='CONFIRMADA'
        ).count()
        ja_inscrito = Inscricao.objects.filter(
            evento=evento, participante=request.user, status='CONFIRMADA'
        ).exists()

        if ja_inscrito:
            messages.warning(request, 'Você já está inscrito neste evento.')
        elif total_inscritos >= evento.vagas:
            messages.error(request, 'Não há mais vagas disponíveis para este evento.')
        else:
            inscricao_anterior = Inscricao.objects.filter(
                evento=evento, participante=request.user
            ).first()
            if inscricao_anterior:
                inscricao_anterior.status = 'CONFIRMADA'
                inscricao_anterior.save()
            else:
                Inscricao.objects.create(
                    evento=evento,
                    participante=request.user,
                    status='CONFIRMADA',
                )
            messages.success(request, 'Inscrição realizada com sucesso!')

    return redirect('detalhe_evento', evento_id=evento.id)


@login_required
def cancelar_inscricao(request, evento_id):
    evento = get_object_or_404(Evento, id=evento_id)
    if request.method == 'POST':
        inscricao = Inscricao.objects.filter(
            evento=evento, participante=request.user, status='CONFIRMADA'
        ).first()
        if inscricao:
            inscricao.status = 'CANCELADA'
            inscricao.save()
            messages.info(request, 'Sua inscrição foi cancelada.')

    return redirect('detalhe_evento', evento_id=evento.id)


@login_required
def minhas_inscricoes(request):
    inscricoes = Inscricao.objects.filter(
        participante=request.user
    ).select_related('evento', 'evento__categoria')

    return render(
        request,
        'eventos/minhas_inscricoes.html',
        {'inscricoes': inscricoes},
    )


def cadastro(request):
    if request.method == 'POST':
        form = UserCreationForm(request.POST)
        if form.is_valid():
            usuario = form.save()
            login(request, usuario)
            return redirect('lista_eventos')
    else:
        form = UserCreationForm()
    return render(request, 'registration/cadastro.html', {'form': form})