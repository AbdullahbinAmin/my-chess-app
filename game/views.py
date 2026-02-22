from django.shortcuts import render
import chess

def game_view(request):
    # Game state load ya create karain
    if 'board_state' not in request.session:
        board = chess.Board()
        request.session['board_state'] = board.fen()
    else:
        board = chess.Board(request.session['board_state'])

    error_message = None
    if request.method == 'POST':
        move_text = request.POST.get('move')
        try:
            move = chess.Move.from_uci(move_text)
            if move in board.legal_moves:
                board.push(move)
                request.session['board_state'] = board.fen()
            else:
                error_message = "Illegal Move! Sahi chaal chalein."
        except:
            error_message = "Invalid Format!"

    # Ab hum SVG ki bajaye FEN string bhej rahay hain
    return render(request, 'game/board.html', {
        'board_fen': board.fen(),
        'error_message': error_message
    })