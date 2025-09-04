import streamlit as st

def initialize_session():
    """Initialize session state for the entire app"""
    if 'player1_name' not in st.session_state:
        st.session_state.player1_name = ""
    if 'player2_name' not in st.session_state:
        st.session_state.player2_name = ""
    if 'player1_wins' not in st.session_state:
        st.session_state.player1_wins = 0
    if 'player2_wins' not in st.session_state:
        st.session_state.player2_wins = 0
    if 'draws' not in st.session_state:
        st.session_state.draws = 0
    if 'players_set' not in st.session_state:
        st.session_state.players_set = False

def initialize_game():
    """Initialize or reset the game board state"""
    st.session_state.board = [["" for _ in range(3)] for _ in range(3)]
    st.session_state.current_player = 1  # 1 for player1, 2 for player2
    st.session_state.game_over = False
    st.session_state.winner = None
    st.session_state.winning_positions = []

def check_winner(board):
    """Check if there's a winner and return the winner and winning positions"""
    # Check rows
    for i in range(3):
        if board[i][0] == board[i][1] == board[i][2] != "":
            return board[i][0], [(i, 0), (i, 1), (i, 2)]
    
    # Check columns
    for j in range(3):
        if board[0][j] == board[1][j] == board[2][j] != "":
            return board[0][j], [(0, j), (1, j), (2, j)]
    
    # Check diagonals
    if board[0][0] == board[1][1] == board[2][2] != "":
        return board[0][0], [(0, 0), (1, 1), (2, 2)]
    
    if board[0][2] == board[1][1] == board[2][0] != "":
        return board[0][2], [(0, 2), (1, 1), (2, 0)]
    
    return None, []

def is_board_full(board):
    """Check if the board is full (draw condition)"""
    for row in board:
        for cell in row:
            if cell == "":
                return False
    return True

def make_move(row, col):
    """Make a move at the specified position"""
    if st.session_state.board[row][col] == "" and not st.session_state.game_over:
        player_symbol = "X" if st.session_state.current_player == 1 else "O"
        st.session_state.board[row][col] = player_symbol
        
        # Check for winner
        winner, winning_positions = check_winner(st.session_state.board)
        if winner:
            st.session_state.winner = winner
            st.session_state.winning_positions = winning_positions
            st.session_state.game_over = True
            
            # Update win counts
            if winner == "X":
                st.session_state.player1_wins += 1
            elif winner == "O":
                st.session_state.player2_wins += 1
        elif is_board_full(st.session_state.board):
            st.session_state.game_over = True
            st.session_state.winner = "Draw"
            st.session_state.draws += 1
        else:
            # Switch players
            st.session_state.current_player = 2 if st.session_state.current_player == 1 else 1

def main():
    st.title("🎮 Tic-Tac-Toe Game")
    st.markdown("---")
    
    # Initialize session state
    initialize_session()
    
    # Player setup section
    if not st.session_state.players_set:
        st.markdown("### 👥 Player Setup")
        
        col1, col2 = st.columns(2)
        with col1:
            player1 = st.text_input("Player 1 Name (X)", value=st.session_state.player1_name, placeholder="Enter Player 1 name")
        with col2:
            player2 = st.text_input("Player 2 Name (O)", value=st.session_state.player2_name, placeholder="Enter Player 2 name")
        
        if st.button("🚀 Start Game", use_container_width=True):
            if player1 and player2 and player1.strip() and player2.strip():
                st.session_state.player1_name = player1.strip()
                st.session_state.player2_name = player2.strip()
                st.session_state.players_set = True
                initialize_game()
                st.rerun()
            else:
                st.error("Please input the names for both players!")
        
        return
    
    # Initialize game state if not exists
    if 'board' not in st.session_state:
        initialize_game()
    
    # Game status and win records
    col1, col2, col3 = st.columns([1, 2, 1])
    
    with col1:
        st.markdown(f"**{st.session_state.player1_name} (X)**")
        st.markdown(f"Wins: {st.session_state.player1_wins}")
    
    with col2:
        if st.session_state.game_over:
            if st.session_state.winner == "Draw":
                st.success("🤝 It's a Draw!")
            else:
                winner_name = st.session_state.player1_name if st.session_state.winner == "X" else st.session_state.player2_name
                st.success(f"🎉 {winner_name} Wins!")
        else:
            current_name = st.session_state.player1_name if st.session_state.current_player == 1 else st.session_state.player2_name
            current_symbol = "X" if st.session_state.current_player == 1 else "O"
            st.info(f"🎯 Current Turn: **{current_name} ({current_symbol})**")
    
    with col3:
        st.markdown(f"**{st.session_state.player2_name} (O)**")
        st.markdown(f"Wins: {st.session_state.player2_wins}")
    
    # Display draws count
    if st.session_state.draws > 0:
        st.markdown(f"<div style='text-align: center; margin-top: 10px;'><strong>Draws: {st.session_state.draws}</strong></div>", unsafe_allow_html=True)
    
    st.markdown("---")
    
    # Game board with better grid styling
    st.markdown("### 🎯 Game Board")
    
    # Custom CSS for grid styling
    st.markdown("""
    <style>
    .game-grid {
        display: grid;
        grid-template-columns: repeat(3, 1fr);
        gap: 5px;
        max-width: 300px;
        margin: 0 auto;
        padding: 20px;
        background-color: #2d2d2d;
        border-radius: 10px;
    }
    .grid-cell {
        aspect-ratio: 1;
        display: flex;
        align-items: center;
        justify-content: center;
        background-color: #404040;
        border: 2px solid #555;
        border-radius: 8px;
        font-size: 24px;
        font-weight: bold;
        cursor: pointer;
        transition: all 0.2s ease;
    }
    .grid-cell:hover {
        background-color: #505050;
        border-color: #777;
    }
    .winning-cell {
        background-color: #4CAF50 !important;
        border-color: #45a049 !important;
    }
    </style>
    """, unsafe_allow_html=True)
    
    # Create 3x3 grid using columns with better spacing
    grid_container = st.container()
    with grid_container:
        for i in range(3):
            cols = st.columns([1, 1, 1], gap="small")
            for j in range(3):
                with cols[j]:
                    # Determine button styling based on game state
                    cell_value = st.session_state.board[i][j]
                    button_text = cell_value if cell_value != "" else " "
                    
                    # Check if this position is part of winning combination
                    is_winning_position = (i, j) in st.session_state.winning_positions
                    
                    # Create button with grid styling
                    button_type = "primary" if is_winning_position else "secondary"
                    
                    if st.button(
                        button_text,
                        key=f"cell_{i}_{j}",
                        disabled=st.session_state.game_over or cell_value != "",
                        use_container_width=True,
                        type=button_type
                    ):
                        make_move(i, j)
                        st.rerun()
    
    st.markdown("---")
    
    # Game controls
    col1, col2, col3 = st.columns([1, 1, 1])
    
    with col1:
        if st.button("🔄 New Game", use_container_width=True):
            initialize_game()
            st.rerun()
    
    with col3:
        if st.button("👥 Change Players", use_container_width=True):
            st.session_state.players_set = False
            # Reset win records when changing players
            st.session_state.player1_wins = 0
            st.session_state.player2_wins = 0
            st.session_state.draws = 0
            initialize_game()
            st.rerun()
    
    # Game statistics in sidebar
    with st.sidebar:
        st.markdown("### 📊 Match Statistics")
        
        # Current game info
        if st.session_state.game_over:
            if st.session_state.winner == "Draw":
                st.markdown("**Status:** Draw")
            else:
                winner_name = st.session_state.player1_name if st.session_state.winner == "X" else st.session_state.player2_name
                st.markdown(f"**Winner:** {winner_name}")
        else:
            current_name = st.session_state.player1_name if st.session_state.current_player == 1 else st.session_state.player2_name
            st.markdown(f"**Current Turn:** {current_name}")
        
        st.markdown("---")
        
        # Win records
        st.markdown("### 🏆 Win Records")
        st.markdown(f"**{st.session_state.player1_name}:** {st.session_state.player1_wins} wins")
        st.markdown(f"**{st.session_state.player2_name}:** {st.session_state.player2_wins} wins")
        st.markdown(f"**Draws:** {st.session_state.draws}")
        
        total_games = st.session_state.player1_wins + st.session_state.player2_wins + st.session_state.draws
        if total_games > 0:
            st.markdown(f"**Total Games:** {total_games}")
        

if __name__ == "__main__":
    main()
