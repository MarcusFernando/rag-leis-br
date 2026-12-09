import asyncio
import sys
import os
import unittest
from mcp import ClientSession, StdioServerParameters
from mcp.client.stdio import stdio_client

class MCPTeste(unittest.IsolatedAsyncioTestCase):
    async def test_citacao_real_por_stdio(self):
        async with stdio_client(StdioServerParameters(command=sys.executable,args=['servidor.py'],env=dict(os.environ))) as (read,write):
            async with ClientSession(read,write) as session:
                await session.initialize()
                tools=await session.list_tools()
                self.assertEqual({t.name for t in tools.tools},{'buscar_lei','citar_artigo'})
                result=await session.call_tool('citar_artigo',{'norma':'Constituição','artigo':5})
                self.assertFalse(result.isError)
                self.assertIn('planalto.gov.br',str(result.content))
                result=await session.call_tool('buscar_lei',{'pergunta':'Qual artigo garante igualdade perante a lei?', 'k':5})
                self.assertFalse(result.isError)
                self.assertIn('planalto.gov.br', str(result.content))

if __name__=='__main__': unittest.main()
