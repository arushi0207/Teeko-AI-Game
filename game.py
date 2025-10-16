import random

class TeekoPlayer:
    """ An object representation for an AI game player for the game Teeko.
    """
    board = [[' ' for j in range(5)] for i in range(5)]
    pieces = ['b', 'r']

    def __init__(self):
        """ Initializes a TeekoPlayer object by randomly selecting red or black as its
        piece color.
        """
        self.my_piece = random.choice(self.pieces)
        self.opp = self.pieces[0] if self.my_piece == self.pieces[1] else self.pieces[1]

    def run_challenge_test(self):
        """ Set to True if you would like to run gradescope against the challenge AI!
        Leave as False if you would like to run the gradescope tests faster for debugging.
        You can still get full credit with this set to False
        """ 
        return False

    def make_move(self, state):
        """ Selects a (row, col) space for the next move. You may assume that whenever
        this function is called, it is this player's turn to move.

        Args:
            state (list of lists): should be the current state of the game as saved in
                this TeekoPlayer object. Note that this is NOT assumed to be a copy of
                the game state and should NOT be modified within this method (use
                place_piece() instead). Any modifications (e.g. to generate successors)
                should be done on a deep copy of the state.

                In the "drop phase", the state will contain less than 8 elements which
                are not ' ' (a single space character).

        Return:
            move (list): a list of move tuples such that its format is
                    [(row, col), (source_row, source_col)]
                where the (row, col) tuple is the location to place a piece and the
                optional (source_row, source_col) tuple contains the location of the
                piece the AI plans to relocate (for moves after the drop phase). In
                the drop phase, this list should contain ONLY THE FIRST tuple.

        Note that without drop phase behavior, the AI will just keep placing new markers
            and will eventually take over the board. This is not a valid strategy and
            will earn you no points.
        """

        total_pieces = 0
        for row in state:
            for piece in row:
                if piece in ['b', 'r']:
                    total_pieces += 1
        drop_phase = total_pieces < 8 # TODO: detect drop phase

        if not drop_phase:
            # TODO: choose a piece to move and remove it from the board
            # (You may move this condition anywhere, just be sure to handle it)
            #
            # Until this part is implemented and the move list is updated
            # accordingly, the AI will not follow the rules after the drop phase!
            best_succ = self.best_successor(state, 2)

            curr = None
            dest = None
            for i in range(5):
                for j in range(5):
                    if state[i][j] != best_succ[i][j]:
                        if state[i][j] == self.my_piece:
                            curr = (i, j)
                        elif best_succ[i][j] == self.my_piece:
                            dest = (i, j)
            return [dest, curr]
        
        else:
            best_succ = self.best_successor(state, 2)

            dest = None
            for i in range(5):
                for j in range(5):
                    if state[i][j] != best_succ[i][j]:
                        dest = (i, j)
                        break
                if dest:
                    break

            return [dest]
        
    def best_successor(self, state, depth):
        max_score = float('-inf')
        best_succ = None
        alpha = float('-inf')
        beta = float('inf')

        for succ in self.succ(state):
            score = self.min_value(succ, alpha, beta, depth)
            if score > max_score:
                max_score = score
                best_succ = succ

        return best_succ
        

    def opponent_move(self, move):
        """ Validates the opponent's next move against the internal board representation.
        You don't need to touch this code.

        Args:
            move (list): a list of move tuples such that its format is
                    [(row, col), (source_row, source_col)]
                where the (row, col) tuple is the location to place a piece and the
                optional (source_row, source_col) tuple contains the location of the
                piece the AI plans to relocate (for moves after the drop phase). In
                the drop phase, this list should contain ONLY THE FIRST tuple.
        """
        # validate input
        if len(move) > 1:
            source_row = move[1][0]
            source_col = move[1][1]
            if source_row != None and self.board[source_row][source_col] != self.opp:
                self.print_board()
                print(move)
                raise Exception("You don't have a piece there!")
            if abs(source_row - move[0][0]) > 1 or abs(source_col - move[0][1]) > 1:
                self.print_board()
                print(move)
                raise Exception('Illegal move: Can only move to an adjacent space')
        if self.board[move[0][0]][move[0][1]] != ' ':
            raise Exception("Illegal move detected")
        # make move
        self.place_piece(move, self.opp)

    def place_piece(self, move, piece):
        """ Modifies the board representation using the specified move and piece

        Args:
            move (list): a list of move tuples such that its format is
                    [(row, col), (source_row, source_col)]
                where the (row, col) tuple is the location to place a piece and the
                optional (source_row, source_col) tuple contains the location of the
                piece the AI plans to relocate (for moves after the drop phase). In
                the drop phase, this list should contain ONLY THE FIRST tuple.

                This argument is assumed to have been validated before this method
                is called.
            piece (str): the piece ('b' or 'r') to place on the board
        """
        if len(move) > 1:
            self.board[move[1][0]][move[1][1]] = ' '
        self.board[move[0][0]][move[0][1]] = piece

    def print_board(self):
        """ Formatted printing for the board """
        for row in range(len(self.board)):
            line = str(row)+": "
            for cell in self.board[row]:
                line += cell + " "
            print(line)
        print("   A B C D E")

    def game_value(self, state):
        """ Checks the current board status for a win condition

        Args:
        state (list of lists): either the current state of the game as saved in
            this TeekoPlayer object, or a generated successor state.

        Returns:
            int: 1 if this TeekoPlayer wins, -1 if the opponent wins, 0 if no winner

        TODO: complete checks for diagonal and box wins
        """
        # check horizontal wins
        for row in state:
            for i in range(2):
                if row[i] != ' ' and row[i] == row[i+1] == row[i+2] == row[i+3]:
                    return 1 if row[i]==self.my_piece else -1

        # check vertical wins
        for col in range(5):
            for i in range(2):
                if state[i][col] != ' ' and state[i][col] == state[i+1][col] == state[i+2][col] == state[i+3][col]:
                    return 1 if state[i][col]==self.my_piece else -1

        # TODO: check \ diagonal wins
        for row in range(2):
            for col in range(2):
                if (state[row][col] != ' ' and state[row][col] == state[row+1][col+1] == state[row+2][col+2] == state[row+3][col+3]):
                    return 1 if state[row][col] == self.my_piece else -1
                
        # TODO: check / diagonal wins
        for row in range(2):
            for col in range(3, 5):
                if (state[row][col] != ' ' and state[row][col] == state[row+1][col-1] == state[row+2][col-2] == state[row+3][col-3]):
                    return 1 if state[row][col] == self.my_piece else -1

        # TODO: check box wins
        for row in range(4):
            for col in range(4):
                if state[row][col] != ' ' and state[row][col+1] == state[row][col] and state[row+1][col] == state[row][col] and state[row+1][col+1] == state[row][col]:
                    return 1 if state[row][col] == self.my_piece else -1
        

        return 0 # no winner yet
    
    def succ(self, state):
        successors = []

        total_pieces = 0
        for row in state:
            for piece in row:
                if piece in ['b', 'r']:
                    total_pieces += 1

        drop_phase = total_pieces < 8

        if drop_phase:
            for row in range(5):
                for col in range(5):
                    if state[row][col] == ' ':
                        succ = []
                        for r in state:
                            succ.append(r[:])

                        succ[row][col] = self.my_piece
                        successors.append(succ)

        else:
            for row in range(5):
                for col in range(5):
                    if state[row][col] == self.my_piece:
                        for direction_row in [-1, 0, 1]:
                            for direction_col in [-1, 0, 1]:
                                if direction_row == 0 and direction_col == 0:
                                    continue

                                new_row = row + direction_row
                                new_col = col + direction_col

                                if 0 <= new_row < 5 and 0 <= new_col < 5:
                                    if state[new_row][new_col] == ' ':
                                        succ = []
                                        for r in state:
                                            succ.append(r[:])

                                        succ[row][col] = ' '
                                        succ[new_row][new_col] = self.my_piece

                                        successors.append(succ)
        return successors
            

    def heuristic_game_value(self, state):

        terminal = self.game_value(state)
        if terminal != 0:
            return float(terminal)

        score = 0.0

        # check horizontal lines
        for row in range(5):
            for col in range(2):
                line = [state[row][col], state[row][col+1], state[row][col+2], state[row][col+3]]
                score += self.total_score(line)

        # check vertical lines
        for col in range(5):
            for row in range(2):
                line = [state[row][col], state[row+1][col], state[row+2][col], state[row+3][col]]
                score += self.total_score(line)

        # check \ diagonals
        for row in range(2):
            for col in range(2):
                line = [state[row][col], state[row+1][col+1], state[row+2][col+2], state[row+3][col+3]]
                score += self.total_score(line)

        # check / diagonals
        for row in range(2):
            for col in range(3, 5):
                line = [state[row][col], state[row+1][col-1], state[row+2][col-2], state[row+3][col-3]]
                score += self.total_score(line)

        # check 2x2 boxes
        for row in range(4):
            for col in range(4):
                box = [state[row][col], state[row][col+1], state[row+1][col], state[row+1][col+1]]
                score += self.total_score(box)

        return max(min(score, 0.99), -0.99)

    

    def total_score(self, line):
        self_count = line.count(self.my_piece)
        opp_count = line.count(self.opp)

        if self_count > 0 and opp_count > 0:
            return 0

        if self_count == 2:
            return 0.4
        elif self_count == 3:
            return 0.8

        if opp_count == 2:
            return -0.2
        elif opp_count == 3:
            return -0.4

        return 0
    
    def max_value(self, state, alpha, beta, depth):
        
        if depth == 0:
            return self.heuristic_game_value(state)
        
        if self.game_value(state) != 0:
            return self.game_value(state)

        value = float('-inf')
        for succ in self.succ(state):
            value = max(value, self.min_value(succ, alpha, beta, depth - 1))
            alpha = max(alpha, value)
            if alpha >= beta:
                break
        return value
    
    def min_value(self, state, alpha, beta, depth):
        
        if depth == 0:
            return self.heuristic_game_value(state)
        
        if self.game_value(state) != 0:
            return self.game_value(state)

        value = float('inf')
        for succ in self.succ(state):
            value = min(value, self.max_value(succ, alpha, beta, depth - 1))
            beta = min(beta, value)
            if alpha >= beta:
                break
        return value








############################################################################
#
# THE FOLLOWING CODE IS FOR SAMPLE GAMEPLAY ONLY
#
############################################################################
def main():
    print('Hello, this is Samaritan')
    ai = TeekoPlayer()
    piece_count = 0
    turn = 0

    # drop phase
    while piece_count < 8 and ai.game_value(ai.board) == 0:

        # get the player or AI's move
        if ai.my_piece == ai.pieces[turn]:
            ai.print_board()
            move = ai.make_move(ai.board)
            ai.place_piece(move, ai.my_piece)
            print(ai.my_piece+" moved at "+chr(move[0][1]+ord("A"))+str(move[0][0]))
        else:
            move_made = False
            ai.print_board()
            print(ai.opp+"'s turn")
            while not move_made:
                player_move = input("Move (e.g. B3): ")
                while player_move[0] not in "ABCDE" or player_move[1] not in "01234":
                    player_move = input("Move (e.g. B3): ")
                try:
                    ai.opponent_move([(int(player_move[1]), ord(player_move[0])-ord("A"))])
                    move_made = True
                except Exception as e:
                    print(e)

        # update the game variables
        piece_count += 1
        turn += 1
        turn %= 2

    # move phase - can't have a winner until all 8 pieces are on the board
    while ai.game_value(ai.board) == 0:

        # get the player or AI's move
        if ai.my_piece == ai.pieces[turn]:
            ai.print_board()
            move = ai.make_move(ai.board)
            ai.place_piece(move, ai.my_piece)
            print(ai.my_piece+" moved from "+chr(move[1][1]+ord("A"))+str(move[1][0]))
            print("  to "+chr(move[0][1]+ord("A"))+str(move[0][0]))
        else:
            move_made = False
            ai.print_board()
            print(ai.opp+"'s turn")
            while not move_made:
                move_from = input("Move from (e.g. B3): ")
                while move_from[0] not in "ABCDE" or move_from[1] not in "01234":
                    move_from = input("Move from (e.g. B3): ")
                move_to = input("Move to (e.g. B3): ")
                while move_to[0] not in "ABCDE" or move_to[1] not in "01234":
                    move_to = input("Move to (e.g. B3): ")
                try:
                    ai.opponent_move([(int(move_to[1]), ord(move_to[0])-ord("A")),
                                    (int(move_from[1]), ord(move_from[0])-ord("A"))])
                    move_made = True
                except Exception as e:
                    print(e)

        # update the game variables
        turn += 1
        turn %= 2

    ai.print_board()
    if ai.game_value(ai.board) == 1:
        print("AI wins! Game over.")
    else:
        print("You win! Game over.")


if __name__ == "__main__":
    main()
