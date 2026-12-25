import ast, pathlib, unittest
class SyntaxTests(unittest.TestCase):
 def test_main_script_parses(self):
  p=pathlib.Path(__file__).parents[1]/'src'/'main.py'; ast.parse(p.read_text(encoding='utf-8'))
if __name__=='__main__': unittest.main()
