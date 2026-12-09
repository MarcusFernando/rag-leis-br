import unittest
from servico import buscar_lei, citar_artigo

class ConsultaTeste(unittest.TestCase):
    def test_citacao_constituicao(self):
        r = citar_artigo('Constituição', 5)
        self.assertTrue(r)
        self.assertEqual(r[0]['artigo'], 5)
        self.assertIn('planalto.gov.br', r[0]['fonte_url'])
        self.assertTrue(r[0]['match'])
        self.assertEqual(r[0]['acervo_commit'], '2dac3a272eed1121f8dc38aab80fe563d713656d')
    def test_busca_semantica(self):
        r = buscar_lei('Qual artigo garante igualdade perante a lei?', 5)
        self.assertTrue(any(x['artigo'] == 5 and 'Constituição' in x['titulo'] for x in r))
    def test_citacao_invalida(self):
        with self.assertRaises(ValueError):
            citar_artigo('', 0)

if __name__ == '__main__': unittest.main()
