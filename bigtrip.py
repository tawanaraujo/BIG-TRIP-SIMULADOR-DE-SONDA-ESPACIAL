from pygame.font import get_fonts
import pygame
import random

#caracteristicas importantes - valores fixos e feedback valores
energia = 1200 
sinal_delay = 5
space_color = (6,6,10)
som_ambiente = True
musica_tocando = False
tempo_feedback_botoes = 0.0
tempo_feedback_dir = 0.0
tempo_feedback_esq = 0.0
tempo_feedback_vol = 0.0
tempo_feedback_pause = 0.0
tempo_feedback_send = 0.0
tempo_feedback_reset = 0.0
tempo_feedback_config = 0.0
tempo_feedback_camera = 0.0
tempo_feedback_nave = 0.0
tempo_feedback_sinal = 0.0
pause = True #para que comece pela tela de pause que é meio que um menu principal também kkkkk
menu = False
velocidade = 600000 #km/h
sinal_nave = 23 #watts
sinal_terra = 'menor que 1 watt <Fraco>'
memoria_nave = 68
planeta_detectado = None
camera_ativa = False

#cores
branco = (255,255,255)
preto_texto = (80,80,80)
preto_pause = (10,0,80)
verde = (0,200,0)
verde_escuro = (0,50,0)
vermelho = (200,0,0)
amarelo = (200,200,0)

#looping principal - initial config
pygame.init()
pygame.mixer.init()
relogio = pygame.time.Clock()
rodando = True
tela_main = pygame.display.set_mode((0,0), pygame.FULLSCREEN)

#caixa de texto da tela de comando
pygame.display.set_caption('COMANDOS')
caixa = pygame.Rect(153, 160, 275, 200)
caixa_ativa = False
texto = ''
ultimo_envio = ''

largura_tela, altura_tela = tela_main.get_size()

#posição nave na tela
posicao_nave_x = (largura_tela/2)+250
posicao_nave_y = (altura_tela/2)

#fonte do jogo
fonte = pygame.font.Font('fonte/PressStart2P-Regular.ttf', 12)
fonte_pequena = pygame.font.Font('fonte/PressStart2P-Regular.ttf', 10)
fonte_grande = pygame.font.Font('fonte/PressStart2P-Regular.ttf', 50)

#sons
som_enviar = pygame.mixer.Sound('sons/enviar.wav')
som_botoes_controle = pygame.mixer.Sound('sons/botao.wav')
som_fundo = pygame.mixer.Sound('sons/space_main.wav')

#imagens usadas no jogo - muitas kkkkk
#nave
img_base_nave = pygame.image.load('imagens/nave/base_nave.png')
img_antena_nave = pygame.image.load('imagens/nave/antena_nave.png')
img_waste_nave = pygame.image.load('imagens/nave/waste_nave.png')
waste_seized = pygame.transform.scale(img_waste_nave,(150,150)) #waste
img_carga_nave = pygame.image.load('imagens/nave/carga_nuclear.png')
carga_seized = pygame.transform.scale(img_carga_nave, (110,110)) #carga
#estrelas e planetas
img_estrela = pygame.image.load('imagens/planetas/estrela.png')
estrela_menor_seized = pygame.transform.scale(img_estrela,(50,50)) #estrela pequena
estrela_media_seized = pygame.transform.scale(img_estrela,(100,100)) #estrela média
estrela_grande_seized = pygame.transform.scale(img_estrela,(200,200)) #estrela grande
estrela_seized = pygame.transform.scale(img_estrela,(70,70))
img_terra = pygame.image.load('imagens/planetas/terra.png') #terra
terra_seized = pygame.transform.scale(img_terra, (200,200))
img_saturno = pygame.image.load('imagens/planetas/saturno.png') #saturno
saturno_seized = pygame.transform.scale(img_saturno, (200,200))
img_netuno = pygame.image.load('imagens/planetas/netuno.png') #netuno
netuno_seized = pygame.transform.scale(img_netuno,(200,200))
#telas
img_tela_pc = pygame.image.load('imagens/telas/tela_painel.png')
tela_pc_sized = pygame.transform.scale(img_tela_pc, ((largura_tela/2)-100, (altura_tela/2)+360)) #  pc tela
img_tela2 = pygame.image.load('imagens/telas/tela2.png')
tela2_seized = pygame.transform.scale(img_tela2,(600,250)) #tela2
img_tela = pygame.image.load('imagens/telas/tela.png')
tela_sized = pygame.transform.scale(img_tela, ((largura_tela/2)-300,280)) #tela verde
img_telainfo = pygame.image.load('imagens/telas/tela_info.png') #tela info
tela_info_seized = pygame.transform.scale(img_telainfo, (largura_tela,altura_tela))
img_pointers = pygame.image.load('imagens/telas/pointers.png')
pointers_sized = pygame.transform.scale(img_pointers, (580,560)) #pointers
#botoes
img_botao_send = pygame.image.load('imagens/botoes/send_button.png')
botao_send_sized = pygame.transform.scale(img_botao_send, (70,60)) #botao send
img_botao_reset = pygame.image.load('imagens/botoes/reset_button.png')
botao_reset_sized = pygame.transform.scale(img_botao_reset, (70,60)) #botao reset
img_botao_direita = pygame.image.load('imagens/botoes/girar_direira.png')
botao_direita_sized = pygame.transform.scale(img_botao_direita, (70,70))  #direita
img_botao_esquerda = pygame.image.load('imagens/botoes/girar_esquerda.png')
botao_esquerda_sized = pygame.transform.scale(img_botao_esquerda, (70,70)) #esquerda
img_controle_back = pygame.image.load('imagens/botoes/controle_back.png')
controle_back_sized = pygame.transform.scale(img_controle_back, ((largura_tela/2)-300,200)) #controle back
img_pause_botao = pygame.image.load('imagens/botoes/pause.png')
pause_button_sized = pygame.transform.scale(img_pause_botao, (70,70)) #pause botão
img_volume = pygame.image.load('imagens/botoes/volume_on_off.png')
volume_sized = pygame.transform.scale(img_volume, (70,70)) #volume botão
img_play = pygame.image.load('imagens/botoes/play_button.png')
play_sized = pygame.transform.scale(img_play, (150,125)) #play botão
img_exit_button = pygame.image.load('imagens/botoes/exit_button.png')
exit_button_sized = pygame.transform.scale(img_exit_button, (165,132)) #exit botão
img_cabo = pygame.image.load('imagens/botoes/controle_back.png')
cabo_sized = pygame.transform.scale(img_cabo, (500,80)) #cabo kkkkk
img_botao_nave = pygame.image.load('imagens/botoes/nave_botao.png')
botao_nave_seized = pygame.transform.scale(img_botao_nave, (75,45)) #botão nave
img_botao_camera = pygame.image.load('imagens/botoes/camera_botao.png')
botao_camera_seized = pygame.transform.scale(img_botao_camera, (75,45)) #botão camera
img_botao_config = pygame.image.load('imagens/botoes/config_botao.png')
botao_config_seized = pygame.transform.scale(img_botao_config, (75,45)) #botão configuração
#fundo de pause
img_fundo_pause = pygame.image.load('imagens/pause/fundo_pause.png')
fundo_pause_seized = pygame.transform.scale(img_fundo_pause, (largura_tela, altura_tela)) #pause imagem

#nave BIG TRIP -- CORPO E PEÇAS
nave_completa = pygame.Surface((1000, 600), pygame.SRCALPHA) #superfice
centro_surface = pygame.Vector2(500, 300) #o centro +/-

#rects dos objetos e posição na tela
rect_img_estrela = img_estrela.get_rect()
rect_img_tela_pc = tela_pc_sized.get_rect(topleft=(10,10))
rect_img_tela2 = tela2_seized.get_rect(center=((largura_tela/2)+470, (altura_tela/2)+275))
rect_img_botao_send = botao_send_sized.get_rect(topleft=(310,480))
rect_img_botao_reset = botao_reset_sized.get_rect(topleft=(200,480))
rect_img_botao_direita = botao_direita_sized.get_rect(topleft=(310,550))
rect_img_botao_esquerda = botao_esquerda_sized.get_rect(topleft=(200,550))
rect_tela = tela_sized.get_rect(topleft=(100,120))
rect_controle_banck = img_controle_back.get_rect(topleft=(100, 450))
rect_pause = pause_button_sized.get_rect(topleft=((largura_tela/2)+600,10))
rect_volume = volume_sized.get_rect(topleft=((largura_tela/2)+520,10))
rect_cabo = cabo_sized.get_rect(center=((largura_tela/2)+90, (altura_tela/2)+275))
rect_play = play_sized.get_rect(center=((largura_tela/2)+2, altura_tela/2))
rect_exit = exit_button_sized.get_rect(center=((largura_tela/2)+4, (altura_tela/2)+160))
rect_botao_camera = botao_camera_seized.get_rect(center=((largura_tela/2)+380, (altura_tela/2)+297))
rect_botao_nave = botao_nave_seized.get_rect(center=((largura_tela/2)+470, (altura_tela/2)+297))
rect_botao_config = botao_config_seized.get_rect(center=((largura_tela/2)+559, (altura_tela/2)+297))
rect_tela_info = tela_info_seized.get_rect(center=(largura_tela/2, altura_tela/2))
rect_pointers = pointers_sized.get_rect(center=((largura_tela/2)+255, (altura_tela/2)-100))
rect_terra = img_terra.get_rect(topleft=(20,20))
rect_saturno = img_saturno.get_rect(topleft=(20,20))
rect_netuno = img_netuno.get_rect(topleft=(20,20))

#nave
nave_completa.blit(img_base_nave, img_base_nave.get_rect(center=centro_surface))
nave_completa.blit(img_antena_nave, img_antena_nave.get_rect(center=centro_surface + (0, -140)))
nave_completa.blit(waste_seized, waste_seized.get_rect(center=centro_surface + (150, -25)))
nave_completa.blit(carga_seized, carga_seized.get_rect(center=centro_surface + (240, -12)))

angulo_nave = 0 

#mecanica de estrelas no fundo
def desenhar_estrela(x_min, x_max):
    camada = random.choice(['pequena','media', 'grande'])
    if camada == 'pequena':
        estrela = estrela_menor_seized
        velocidade = random.uniform(50,90)
        ordem = 1
    elif camada == 'media':
        estrela = estrela_media_seized
        velocidade = random.uniform(110,180)
        ordem = 2
    else:
        estrela = estrela_grande_seized
        velocidade = random.uniform(200, 310)
        ordem = 3
    return {
        'x':random.uniform(x_min, x_max),
        'y':random.uniform(0, altura_tela),
        'velocidade': velocidade,
        'estrela': estrela,
        'ordem' : ordem
    }

estrelas = [desenhar_estrela(0,largura_tela) for _ in range(30)]

#logica da temperatura - valores e aleatoridade dos valores
temperatura_boa = random.randint(+10, +20)
temperatura_baixa = random.uniform(10,15)
temperatura_critica = random.uniform(16, 30)
temperatura_desligada = random.randint(16, 30)

#velocidade
variacao_velocidade = random.randint(1,3) #variacao da velocidade com o tempo
#mais configuraçõs da temperatura >:()
tempo_temperatura = 0

#looping jogo
while rodando:

    dt = relogio.tick(30)/1000 #delta time
    tempo_temperatura += dt
    #sair do jogo com esc - escape e controles mouse
    mouse_pos = pygame.mouse.get_pos()
    for event in pygame.event.get():
        if event.type == pygame.QUIT:
            rodando = False

        elif event.type == pygame.KEYDOWN:
            if caixa_ativa:
                if event.key == pygame.K_BACKSPACE:
                    texto = texto[:-1]
                elif event.unicode in "0123456789" and len(texto) < 5:
                    texto += event.unicode
            if event.key == pygame.K_ESCAPE or event.key == pygame.K_p:  #pause com o botão ou tecla P
                pause = not pause
         #mouse actions     
        elif event.type == pygame.MOUSEBUTTONDOWN and event.button == 1:
            if caixa.collidepoint(event.pos):
                caixa_ativa = True
            else:
                caixa_ativa = False
            
            if rect_pause.collidepoint(event.pos):
                tempo_feedback_pause = 0.12
                som_botoes_controle.play()
                pause = not pause

            elif rect_img_botao_send.collidepoint(event.pos):
                if texto.isdigit():
                    tempo_feedback_send = 0.12
                    energia = int(texto)
                    ultimo_envio = texto
                    texto = ''
                    som_enviar.play()
        
            elif rect_img_botao_reset.collidepoint(event.pos):
                tempo_feedback_reset = 0.12
                energia = 1200
                texto = ''
                som_enviar.play()

            elif rect_volume.collidepoint(event.pos):
                som_ambiente = not som_ambiente
                tempo_feedback_vol = 0.12
                som_botoes_controle.play()

            elif rect_botao_config.collidepoint(event.pos):
                som_enviar.play()
                tempo_feedback_config = 0.12
                menu = True 
            
            elif rect_botao_nave.collidepoint(event.pos):
                som_enviar.play()
                tempo_feedback_nave = 0.12
                menu = False

            elif rect_botao_camera.collidepoint(event.pos):
                som_enviar.play()
                tempo_feedback_camera = 0.12
                camera_ativa = not camera_ativa
    
            elif pause:
                if rect_play.collidepoint(event.pos):
                    som_botoes_controle.play()
                    pause = False
                elif rect_exit.collidepoint(event.pos):
                    tempo_feedback_exit = 0.12
                    som_botoes_controle.play()
                    rodando = False

            elif not pause:
                if rect_img_botao_esquerda.collidepoint(event.pos):
                    tempo_feedback_esq = 0.12
                    angulo_nave = (angulo_nave + 15) % 360
                    som_botoes_controle.play()
                elif rect_img_botao_direita.collidepoint(event.pos):
                    tempo_feedback_dir = 0.12
                    angulo_nave = (angulo_nave - 15) % 360
                    som_botoes_controle.play()

    #logica do som alternar
    if som_ambiente and not pause:
        if not musica_tocando:
            som_fundo.play(-1)
            musica_tocando = True
    else:
        if musica_tocando:
            som_fundo.stop()
            musica_tocando = False
    
    if not pause:
        for estrela in estrelas:
            estrela['x'] -= estrela['velocidade'] * dt
            if estrela['x'] < -estrela['estrela'].get_width():
                nova = desenhar_estrela(largura_tela, largura_tela + 100)
                estrela.update(nova)

        botoes_mouse = pygame.mouse.get_pressed()
        if botoes_mouse[0]:  # Botão esquerdo do mouse segurado
            if rect_img_botao_esquerda.collidepoint(mouse_pos):
                angulo_nave = (angulo_nave + 15 * dt) % 360
                tempo_feedback_esq = 0.05
            elif rect_img_botao_direita.collidepoint(mouse_pos):
                angulo_nave = (angulo_nave - 15 * dt) % 360
                tempo_feedback_dir = 0.05

    tela_main.fill(space_color) # cor do espaço - talvez eu mude pra algo mais azul  -talvez-

    for estrela in sorted(estrelas, key=lambda e: e['ordem']):
        tela_main.blit(estrela['estrela'], (estrela['x'], estrela['y']))
    
    # desenho nave tela
    nave_girada = pygame.transform.rotate(nave_completa, angulo_nave)
    rect_nave_girada = nave_girada.get_rect(
        center=(posicao_nave_x, posicao_nave_y - 80))
    
    #mudança de velocidade e textos do menu e outras configurações na mesma tela
    velocidade = velocidade - variacao_velocidade

    if velocidade <= 0:
        velocidade = 600000 #retornar a velocidade original
    
    texto_menu = fonte.render('INFORMAÇÕES DA NAVE', True, branco)
    texto_velocidade = fonte.render(f'VELOCIDADE DA NAVE: {velocidade} Km/h', True, branco)
    texto_sinal_nave = fonte.render(f'INTENSIDADE DO SINAL ENVIADO PELA NAVE: {sinal_nave}', True, verde)
    texto_sinal_terra = fonte.render(f'INTENSIDADE DO SINAL RECEBIDO NA TERRA: {sinal_terra}', True, amarelo)
    texto_memoria_atual = fonte.render(f'MEMORIA TOTAL: {memoria_nave} KB', True, branco)
    texto_angulo_nave = fonte.render(f'ANGULO NAVE: {angulo_nave:.1f} °', True, branco)

    #menu
    if menu == True:
        tela_main.blit(tela_info_seized, rect_tela_info)
        tela_main.blit(texto_menu, (780,10))
        tela_main.blit(texto_velocidade, (600,100))
        tela_main.blit(texto_sinal_nave, (600,120))
        tela_main.blit(texto_sinal_terra, (600,140))
        tela_main.blit(texto_memoria_atual, (600,160))
    else:
        tela_main.blit(nave_girada, rect_nave_girada)
        tela_main.blit(pointers_sized, rect_pointers)

    #desenhos telas computadores controles e 'cabo' kkkkk + pointers
    tela_main.blit(cabo_sized, rect_cabo)
    tela_main.blit(tela_pc_sized, rect_img_tela_pc)
    tela_main.blit(tela_sized, rect_tela)
    tela_main.blit(tela2_seized, rect_img_tela2)
    
    #cor ativa
    if caixa_ativa == True:
        cor_ativa = (0,200,0)
    else:
        cor_ativa = (0,50,0)

    #desenho caixa de texto - sobre tela onde será possivel digitar...
    if planeta_detectado and camera_ativa == True:
        planeta_rect = planeta_detectado.get_rect(center=rect_tela.center)
        tela_main.blit(planeta_detectado, planeta_rect)
    else:
        pygame.draw.rect(tela_main, cor_ativa, caixa, width=0)
        texto_renderizado = fonte_grande.render(texto, True, branco)
        tela_main.blit(texto_renderizado, (caixa.x+10, caixa.y+10))

    #botões
    tela_main.blit(pause_button_sized, rect_pause)
    tela_main.blit(volume_sized, rect_volume)
    tela_main.blit(controle_back_sized, rect_controle_banck)
    tela_main.blit(botao_send_sized, rect_img_botao_send)
    tela_main.blit(botao_reset_sized, rect_img_botao_reset)
    tela_main.blit(botao_direita_sized, rect_img_botao_direita)
    tela_main.blit(botao_esquerda_sized, rect_img_botao_esquerda)
    tela_main.blit(botao_camera_seized, rect_botao_camera)
    tela_main.blit(botao_nave_seized, rect_botao_nave)
    tela_main.blit(botao_config_seized, rect_botao_config)
    
    #textos importantes - na tela ou sobre objetos
    texto_titulo = fonte.render('BIG TRIP SHIP COMMANDER', True, branco)
    tela_main.blit(texto_titulo, ((largura_tela/2)-520,15)) #titulo commander
    texto_controles = fonte.render('CONTROLES GERAIS', True, preto_texto)
    tela_main.blit(texto_controles, (200,451)) #controle

    #fotografias e pointers e textos relacionados
    terra_pointer_texto = fonte_pequena.render('TERRA', True, (0,0,200))
    saturno_pointer_texto = fonte_pequena.render('SATURNO', True, (255,165,0))
    netuno_pointer_texto = fonte_pequena.render('NETUNO', True, (0,0,100))

    #comportamento e logica das fotografias e planetas

    if 40 <= angulo_nave <= 60 and energia > 1000 and not menu:
        pygame.draw.ellipse(tela_main, (0,0,200), ((largura_tela/2)+60,110,20,20), width=2) #terra
        tela_main.blit(terra_pointer_texto, ((largura_tela/2)+90, 110))
        planeta_detectado = terra_seized

    if 100 <= angulo_nave <= 120 and energia > 600 and not menu:
        pygame.draw.ellipse(tela_main, (255,165,0), ((largura_tela/2)-60,360,20,20), width=2) #saturno 
        tela_main.blit(saturno_pointer_texto, ((largura_tela/2)-30,360))
        planeta_detectado = saturno_seized
    
    if 300 <= angulo_nave <= 360 and energia > 600 and not menu:
        pygame.draw.ellipse(tela_main, (0,0,100), ((largura_tela/2)+390,70,20,20), width=2) #netuno
        tela_main.blit(netuno_pointer_texto, ((largura_tela/2)+325,65))
        planeta_detectado = netuno_seized

    def fotografia():
        if 40 <= angulo_nave <= 60 and energia > 1000:
            tela_sized.blit(img_terra)
        else:
            tela_sized.fill((0,0,0))
            
    #tempo de mudança de temperatura
    if tempo_temperatura >= 5:
        temperatura_boa = random.randint(+10,+20)
        temperatura_baixa = random.randint(10,15)
        temperatura_critica = random.randint(16, 30)
        temperatura_desligada = random.randint(16, 30)

        tempo_temperatura = 0

    #energia texto
    energia_texto = fonte_pequena.render(f'ENERGIA TOTAL {energia} WATTS', True, branco)

    enegia_texto_energia= fonte_pequena.render(f'VALOR INADEQUADO', True, amarelo)

    if not pause and energia <= 1200:
        tela_main.blit(energia_texto, ((largura_tela/2)+340, (altura_tela/2)+255))
    
    elif not pause and energia >= 1200:
        tela_main.blit(enegia_texto_energia, ((largura_tela/2)+340, (altura_tela/2)+255))

    #texto angulo
    tela_main.blit(texto_angulo_nave, ((largura_tela/2)+340, (altura_tela/2)+200))

    #texto temperatura e logica
    temperatura_texto_boa = fonte_pequena.render(f'TEMP. ~ {temperatura_boa} °C <BOM>', True, verde)
    temperatura_texto_baixa = fonte_pequena.render(f'TEMP. ~ - {temperatura_baixa} °C <BAIXA>', True, amarelo)
    temperatura_texto_critica = fonte_pequena.render(f'TEMP. ~ - {temperatura_critica} °C <CRITICA>', True, vermelho)
    desligada_texto = fonte_pequena.render(f'DESLIGADA ~ - {temperatura_desligada} °C', True, vermelho)

    if energia >= 1000:
        if not pause:
            tela_main.blit(temperatura_texto_boa, ((largura_tela/2)+340, (altura_tela/2)+225))

    elif energia <= 999 and energia > 500:
        if not pause:
            tela_main.blit(temperatura_texto_baixa, ((largura_tela/2)+340, (altura_tela/2)+225))
    
    elif energia <= 500 and energia >10:
        if not pause:
            tela_main.blit(temperatura_texto_critica, ((largura_tela/2)+340, (altura_tela/2)+225))

    elif energia <= 10:
        if not pause:
            tela_main.blit(desligada_texto, ((largura_tela/2)+340, (altura_tela/2)+225))

    #feedbac dos botões
    if tempo_feedback_vol > 0:
        pygame.draw.rect(tela_main, (120, 255, 180), rect_volume, width=3, border_radius=8)
        tempo_feedback_vol = max(0.0, tempo_feedback_vol - dt)

    if tempo_feedback_esq > 0:
        pygame.draw.rect(tela_main, (120, 255, 180), rect_img_botao_esquerda, width=3, border_radius=8)
        tempo_feedback_esq = max(0.0, tempo_feedback_esq - dt)

    if tempo_feedback_dir > 0:
        pygame.draw.rect(tela_main, (120, 255, 180), rect_img_botao_direita, width=3, border_radius=8)
        tempo_feedback_dir = max(0.0, tempo_feedback_dir - dt)
    
    if tempo_feedback_pause > 0:
        pygame.draw.rect(tela_main, (120, 255, 180), rect_pause, width=3, border_radius=8)
        tempo_feedback_pause = max(0.0, tempo_feedback_pause - dt)

    if tempo_feedback_send > 0:
        pygame.draw.rect(tela_main, (10, 255, 10), rect_img_botao_send, width=3, border_radius=8)
        tempo_feedback_send = max(0.0, tempo_feedback_send - dt)

    if tempo_feedback_reset > 0:
        pygame.draw.rect(tela_main, (10, 255, 10), rect_img_botao_reset, width=3, border_radius=8)
        tempo_feedback_reset = max(0.0, tempo_feedback_reset - dt)

    if tempo_feedback_camera >0:
        pygame.draw.rect(tela_main, (120, 255, 180), rect_botao_camera, width=3, border_radius=0 )
        tempo_feedback_camera = max(0.0, tempo_feedback_camera - dt)
    
    if tempo_feedback_config >0:
        pygame.draw.rect(tela_main, (120, 255, 180), rect_botao_config, width=3, border_radius=0 )
        tempo_feedback_config = max(0.0, tempo_feedback_config - dt)

    if tempo_feedback_nave >0:
        pygame.draw.rect(tela_main, (120, 255, 180), rect_botao_nave, width=3, border_radius=0 )
        tempo_feedback_nave = max(0.0, tempo_feedback_nave - dt)

    #texto pause
    texto_pause = fonte_grande.render('PROJETO BIG TRIP 1.0v', True, branco)

    #pause layoult
    if pause:
        pause_imagem_rect = fundo_pause_seized.get_rect(center=(largura_tela/2,altura_tela/2))
        tela_main.blit(fundo_pause_seized, pause_imagem_rect)
        tela_main.blit(texto_pause, ((largura_tela/2)-500, (altura_tela/2-350)))
        
    # botões de play e exit quando pausado
    if pause:
        tela_main.blit(play_sized, rect_play)
        tela_main.blit(exit_button_sized, rect_exit)

    pygame.display.flip()
pygame.quit()